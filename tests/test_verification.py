import numpy as np
import pandas as pd
import pytest

from xfc.data.scifact import Claim, Document, EvidenceSet
from xfc.evaluation.classification import classification_summary, confusion, paired_classification, per_class
from xfc.verification import (
    CachedScorer,
    Verifier,
    aggregate,
    decompose,
    gold_evidence,
    retrieved_evidence,
)

S, N, C = [0.8, 0.1, 0.1], [0.1, 0.8, 0.1], [0.05, 0.15, 0.8]  # SUPPORT / NEI / CONTRADICT-like


def test_aggregate_rules():
    assert aggregate(np.zeros((0, 3))) == ("NEI", None)
    assert aggregate(np.array([N, N])) == ("NEI", None)
    # One settling abstract is enough, neutral ones do not outvote it.
    assert aggregate(np.array([N, S, N])) == ("SUPPORT", 1)
    # Conflicting abstracts: the most confident non-neutral one wins.
    assert aggregate(np.array([[0.6, 0.3, 0.1], C])) == ("CONTRADICT", 1)


def test_gold_and_retrieved_evidence():
    claims = [
        Claim("1", "x", [EvidenceSet("10", (0,), "SUPPORT"), EvidenceSet("11", (1,), "SUPPORT")], ("10", "11", "12")),
        Claim("2", "y", [], ("20",)),
    ]
    assert gold_evidence(claims) == {"1": ["10", "11"], "2": ["20"]}  # NEI -> cited docs
    run = {"1": [("10", 3.0), ("12", 2.0), ("13", 1.0)]}
    assert retrieved_evidence(run, 2, ["1", "2"]) == {"1": ["10", "12"], "2": []}


class KeywordScorer:
    """Fake NLI: SUPPORT if the premise contains 'yes', CONTRADICT if 'no', else NEI."""

    name = "fake/nli"

    def __init__(self):
        self.calls = 0

    def score(self, premises, hypotheses):
        self.calls += len(premises)
        return np.array([S if "yes" in p else C if " no " in f" {p} " else N for p in premises], dtype=np.float32)


CORPUS = {
    "a": Document("a", "A", ("this says yes",)),
    "b": Document("b", "B", ("this says no",)),
    "c": Document("c", "C", ("unrelated text",)),
}


def test_verifier_end_to_end(tmp_path):
    scorer = CachedScorer(KeywordScorer(), cache_dir=tmp_path)
    v = Verifier(scorer, CORPUS)
    out = v.verify({"q1": "claim", "q2": "claim", "q3": "claim"}, {"q1": ["c", "a"], "q2": ["c"], "q3": []})
    assert out.loc["q1", "pred"] == "SUPPORT" and out.loc["q1", "deciding_doc"] == "a"
    assert out.loc["q2", "pred"] == "NEI" and pd.isna(out.loc["q2", "deciding_doc"])
    assert out.loc["q3", "pred"] == "NEI" and out.loc["q3", "n_docs"] == 0  # empty premise
    # Second scorer on the same cache directory: everything comes from disk.
    fresh = KeywordScorer()
    again = Verifier(CachedScorer(fresh, cache_dir=tmp_path), CORPUS).verify({"q1": "claim"}, {"q1": ["c", "a"]})
    assert fresh.calls == 0 and again.loc["q1", "pred"] == "SUPPORT"


def test_classification_metrics_by_hand():
    gold = ["SUPPORT", "SUPPORT", "NEI", "NEI", "CONTRADICT", "CONTRADICT"]
    pred = ["SUPPORT", "NEI", "NEI", "NEI", "SUPPORT", "CONTRADICT"]
    m = confusion(gold, pred)
    assert m.loc["SUPPORT", "NEI"] == 1 and m.loc["CONTRADICT", "SUPPORT"] == 1 and m.to_numpy().sum() == 6
    pc = per_class(gold, pred)
    # SUPPORT: P = 1/2, R = 1/2 -> F1 0.5; NEI: P = 2/3, R = 1 -> 0.8; CONTRADICT: P = 1, R = 1/2 -> 2/3
    assert pc["f1"].tolist() == pytest.approx([0.5, 0.8, 2 / 3])
    s = classification_summary(gold, pred, n_boot=200)
    assert s["macro_f1"] == pytest.approx((0.5 + 0.8 + 2 / 3) / 3)
    assert s["accuracy"] == pytest.approx(4 / 6)


def test_paired_classification_mcnemar():
    gold = ["SUPPORT"] * 10
    a = ["SUPPORT"] * 9 + ["NEI"]
    b = ["NEI"] * 5 + ["SUPPORT"] * 5
    r = paired_classification(gold, a, b, n_boot=200)
    assert (r["only_A_right"], r["only_B_right"]) == (5, 1)
    assert r["accuracy_diff"] == pytest.approx(0.4)
    assert r["p_mcnemar"] == pytest.approx(2 * 7 / 64)  # exact binomial, 6 discordant pairs


def test_decompose_categories():
    labels = {"c1": "SUPPORT", "c2": "SUPPORT", "c3": "SUPPORT", "c4": "NEI", "c5": "CONTRADICT"}
    pipe = {"c1": "SUPPORT", "c2": "NEI", "c3": "NEI", "c4": "SUPPORT", "c5": "NEI"}
    oracle = {"c1": "SUPPORT", "c2": "SUPPORT", "c3": "SUPPORT", "c4": "NEI", "c5": "NEI"}
    retrieved = {"c1": ["g1"], "c2": ["x"], "c3": ["g3", "x"], "c4": ["x"], "c5": ["g5"]}
    gold = {"c1": {"g1"}, "c2": {"g2"}, "c3": {"g3"}, "c4": set(), "c5": {"g5"}}
    d = decompose(labels, pipe, oracle, retrieved, gold)["category"].to_dict()
    assert d == {"c1": "correct", "c2": "retrieval_miss", "c3": "distraction",
                 "c4": "spurious_evidence", "c5": "verifier_error"}
