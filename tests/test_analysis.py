import numpy as np
import pandas as pd
import pytest

from xfc.analysis import (
    FeatureExtractor,
    acronym_translated,
    annotation_status,
    cause_table,
    causes,
    logistic,
    merge_answers,
    rationale_truncated,
    read_sheet,
    stratify,
    write_sheet,
)
from xfc.data.scifact import Claim, Document, EvidenceSet
from xfc.retrieval.bm25 import Tokenizer

CORPUS = {
    "d1": Document("d1", "Homocysteine", ("Vitamin B12 deficiency raises plasma homocysteine.",)),
    "d2": Document("d2", "Statins", ("Statins lower cholesterol.",)),
    "d3": Document("d3", "Other", ("Unrelated text about mice.",)),
}


def test_features_mt_loss_and_overlap():
    fx = FeatureExtractor(Tokenizer(), CORPUS)
    claim = Claim("36", "A deficiency of vitamin B12 increases blood levels of homocysteine.",
                  [EvidenceSet("d1", (0,), "SUPPORT")])
    f = fx.extract([claim], it={"36": "x"},
                   it2en={"36": "Vitamin B12 deficiency increases blood levels of homoamylase."}).loc["36"]
    # The claim shares deficiency / vitamin / b12 / homocystein with the abstract; MT lost only homocystein.
    assert f["lost_gold_terms"] == "homocystein"
    assert f["n_lost_gold_terms"] == 1
    assert f["has_number"] and not f["has_acronym"] and not f["negation"]  # "B12" has one capital: not an acronym
    assert 0 < f["mt_retention"] < 1
    assert f["overlap_gold"] == pytest.approx(4 / 7)  # deficiency vitamin b12 homocystein of 7 terms


def test_negation_and_acronym_notes():
    fx = FeatureExtractor(Tokenizer(), CORPUS)
    c = Claim("1", "Statins do not lower cholesterol.", [])
    f = fx.extract([c], it={"1": "x"}, it2en={"1": "Statins do not lower cholesterol."}).loc["1"]
    assert f["negation"] and np.isnan(f["overlap_gold"])
    assert acronym_translated({"213": "acronimo tradotto CRP -> PCR", "5": "UK -> Regno Unito"}) == {"213"}


def test_stratify_counts_and_means():
    feats = pd.DataFrame({"neg": [True, True, False, False]}, index=["a", "b", "c", "d"])
    scores = {"sys": pd.Series([1.0, 0.0, 1.0, 1.0], index=["a", "b", "c", "d"])}
    t = stratify(scores, feats, ["neg"]).set_index("value")
    assert t.loc[True, "sys"] == pytest.approx(0.5) and t.loc[False, "sys"] == 1.0
    assert t.loc[True, "n"] == 2


def test_logistic_recovers_effect_direction():
    rng = np.random.default_rng(0)
    n = 400
    x = rng.normal(size=n)
    b = rng.random(n) < 0.5
    p = 1 / (1 + np.exp(-(0.5 + 1.5 * x - 1.0 * b)))
    y = pd.Series((rng.random(n) < p).astype(int), index=[str(i) for i in range(n)])
    feats = pd.DataFrame({"x": x, "b": b}, index=y.index)
    res = logistic(y, feats, binary=["b"], continuous=["x"])
    assert res.loc["x_z", "coef"] > 0 and res.loc["b", "coef"] < 0
    assert res.loc["x_z", "p"] < 0.001


def test_rationale_truncation():
    class WordTok:  # one token per word
        def __call__(self, text, add_special_tokens=False):
            return {"input_ids": text.split()}

    doc = Document("d", "t", ("a " * 5, "b " * 5, "c " * 5))
    assert not rationale_truncated(WordTok(), doc, "claim", [1], max_length=16)  # 1 + 10 words <= 16 - 1 - 3
    assert rationale_truncated(WordTok(), doc, "claim", [2], max_length=16)      # 1 + 15 words > 12


def _case(**kw):
    row = {"claim_id": "1", "error_type": "retrieval", "label": "SUPPORT", "claim_en": "Statins lower LDL.",
           "claim_it": "Le statine riducono le LDL.", "claim_it2en": "Statins reduce LDL.",
           "gold_titles": "Statins", "gold_rationale": "", "top1_me5_it": "Other", "top1_bm25_it2en": "",
           "rank_bm25_en": 1.0, "rank_bm25_it2en": 8.0, "rank_me5_it": 1.0, "rank_me5_en": 1.0,
           "has_number": False, "has_acronym": True, "negation": False, "n_lost_gold_terms": 1,
           "lost_gold_terms": "lower", "acronym_translated": False, "q_mt_meaning": "", "q_me5_topic": "-",
           "q_rationale_explicit": "-", "q_decider_is_evidence": "-", "note": ""}
    row.update(kw)
    return row


def test_causes_are_not_exclusive():
    # BM25 fails on the translation AND on the English claim, and the MT lost a shared term: two facts.
    r = pd.Series(_case(rank_bm25_en=9.0))
    assert causes(r) == ["mt_lost_shared_term", "vocabulary_mismatch_in_en"]
    # an answer adds a cause; "?" adds none
    assert "mt_meaning_changed" in causes(pd.Series(_case(q_mt_meaning="n")))
    assert "mt_meaning_changed" not in causes(pd.Series(_case(q_mt_meaning="?")))


def test_sheet_roundtrip_keeps_answers(tmp_path):
    sample = pd.DataFrame([_case(), _case(claim_id="2", rank_bm25_it2en=np.inf, q_me5_topic="")])
    path = tmp_path / "sheet.md"
    write_sheet(sample, path)
    text = path.read_text(encoding="utf-8")
    assert "oltre 100" in text and "[q_me5_topic]" in text
    # the annotator answers in Italian ("si") and adds a note
    lines = text.splitlines()
    first = next(k for k, ln in enumerate(lines) if ln.startswith("[q_mt_meaning]"))
    lines[first] += " si"
    note = next(k for k, ln in enumerate(lines) if ln.startswith("nota:"))
    lines[note] = "nota: tradotta bene"
    path.write_text("\n".join(lines), encoding="utf-8")
    merged = merge_answers(sample, read_sheet(path))
    assert merged.loc[0, "q_mt_meaning"] == "y" and merged.loc[0, "note"] == "tradotta bene"
    assert merged.loc[1, "q_mt_meaning"] == "" and merged.loc[0, "q_me5_topic"] == "-"
    # rewriting the sheet from the merged table keeps the answers
    write_sheet(merged, path)
    assert read_sheet(path)[("1", "retrieval")]["q_mt_meaning"] == "y"


def test_invalid_answer_is_rejected(tmp_path):
    path = tmp_path / "sheet.md"
    write_sheet(pd.DataFrame([_case()]), path)
    path.write_text(path.read_text(encoding="utf-8").replace("(y/n/?) ->", "(y/n/?) -> forse"), encoding="utf-8")
    with pytest.raises(ValueError, match="forse"):
        read_sheet(path)


def test_cause_table_and_status():
    df = pd.DataFrame([_case(q_mt_meaning="n", rank_bm25_en=9.0), _case(claim_id="2", q_mt_meaning="?"),
                       _case(claim_id="3", rank_bm25_it2en=1.0, rank_me5_it=5.0, q_mt_meaning="-", q_me5_topic="")])
    df["causes"] = [";".join(causes(r)) for _, r in df.iterrows()]
    t = cause_table(df).set_index("cause")
    assert t.loc["mt_meaning_changed", "n_applicable"] == 2 and t.loc["mt_meaning_changed", "n_uncertain"] == 1
    assert t.loc["mt_meaning_changed", "share"] == 1.0  # 1 "n" out of 1 decided answer
    assert t.loc["dense_only_failure", "n_with_cause"] == 1
    st = annotation_status(df)
    assert st["questions_asked"] == 3 and st["questions_answered"] == 2 and st["answers_uncertain"] == 1
    assert st["n_multiple_causes"] == {"retrieval": 1}  # case 1: lost term + mismatch in EN + meaning changed
