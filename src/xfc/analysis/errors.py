"""Sample of failures for the manual error analysis, as a set of causes per case.

The causes of a failure are not mutually exclusive (a translation can lose a term
AND BM25 can already fail on the English claim), so each case gets a SET of causes,
not one category. Causes come from two sources:

* **facts**: computed by the code from the claim features and the system outputs
  (e.g. "BM25 fails on the original English claim too"); reproducible, no judgement;
* **answers**: y / n / ? to one or two short reading questions per case, given by a
  human annotator in ``annotations/error_annotation.md`` (questions in Italian, the
  annotator's language). ``?`` means "cannot decide" and is counted, not hidden.

Nothing in the analysis relies on an unchecked automatic judgement: the facts are
deterministic rules, the judgements are human.

Retrieval failures: claims with evidence whose first gold abstract is below rank 3
for translate-then-BM25 or for the multilingual encoder (all of them).
Verification failures: a seeded random sample of the Italian pipeline's
``verifier_error`` and ``spurious_evidence`` claims (phase 3 decomposition).
"""

from __future__ import annotations

import re
import textwrap
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Mapping

import numpy as np
import pandas as pd

from xfc.data.scifact import Claim, Document

ANSWERS = {"y": "y", "s": "y", "si": "y", "sì": "y", "n": "n", "no": "n", "?": "?"}
FAIL_RANK = 3  # "failure" = first gold abstract below rank 3


@dataclass(frozen=True)
class Question:
    """A reading question asked to the annotator for one type of failure."""
    qid: str
    error_type: str
    text_it: str                       # shown to the annotator
    applies: Callable[[pd.Series], bool]
    cause: str                         # cause assigned when the answer is `cause_if`
    cause_if: str                      # "y" or "n"
    definition: str                    # English, for the paper


@dataclass(frozen=True)
class Fact:
    """A cause of failure computed by a rule from the data, without human judgement."""
    cause: str
    error_type: str
    test: Callable[[pd.Series], bool]
    definition: str


def _fails(row: pd.Series, system: str) -> bool:
    return row[f"rank_{system}"] > FAIL_RANK


def _is_nei_case(row: pd.Series) -> bool:
    return row["label"] == "NEI"


QUESTIONS = [
    Question("q_mt_meaning", "retrieval",
             "La ritraduzione inglese (IT->EN) dice la stessa cosa del TUO claim italiano (IT)?",
             lambda r: _fails(r, "bm25_it2en"), "mt_meaning_changed", "n",
             "the back-translation changed the meaning of the (post-edited) Italian claim"),
    Question("q_me5_topic", "retrieval",
             "Il titolo dell'abstract messo primo da mE5 (mE5 top-1) parla dello stesso argomento del claim?",
             lambda r: _fails(r, "me5_it"), "dense_on_topic_wrong_doc", "y",
             "mE5 ranks first an abstract on the claim's topic that is not the evidence (semantic drift)"),
    Question("q_rationale_explicit", "verification",
             "La frase di evidenza (EVIDENZA) dice in modo esplicito ciò che il claim afferma o nega, "
             "senza bisogno di conoscenze mediche in più?",
             lambda r: not _is_nei_case(r), "implicit_evidence", "n",
             "the gold rationale supports/refutes the claim only through domain inference"),
    Question("q_decider_is_evidence", "verification",
             "Il claim è NEI. L'abstract che ha deciso il verdetto (ABSTRACT DECISIVO) contiene davvero "
             "una prova a favore o contro il claim?",
             _is_nei_case, "label_questionable", "y",
             "NEI claim, but the abstract that decided the verdict does seem to contain evidence"),
]

FACTS = [
    Fact("mt_lost_shared_term", "retrieval",
         lambda r: _fails(r, "bm25_it2en") and r["n_lost_gold_terms"] > 0,
         "translate-then-BM25 fails and the back-translation lost a term the claim shares with the gold abstract"),
    Fact("vocabulary_mismatch_in_en", "retrieval", lambda r: _fails(r, "bm25_en"),
         "BM25 fails (rank > 3) on the ORIGINAL English claim too"),
    Fact("acronym_translated", "retrieval", lambda r: bool(r["acronym_translated"]),
         "the Italian claim uses an Italian acronym (CRP -> PCR)"),
    Fact("dense_only_failure", "retrieval",
         lambda r: _fails(r, "me5_it") and not _fails(r, "bm25_it2en"),
         "mE5 fails while translate-then-BM25 succeeds"),
    Fact("polarity_flip", "verification",
         lambda r: {r["label"], r["oracle_pred"]} == {"SUPPORT", "CONTRADICT"},
         "with gold evidence the verifier gives the opposite verdict (SUPPORT <-> CONTRADICT)"),
    Fact("evidence_missed_as_nei", "verification",
         lambda r: r["label"] != "NEI" and r["oracle_pred"] == "NEI",
         "with gold evidence the verifier says NEI (evidence not recognised)"),
    Fact("negation", "verification", lambda r: bool(r["negation"]), "the claim contains a negation"),
    Fact("number", "verification", lambda r: bool(r["has_number"]), "the claim contains a number"),
    Fact("rationale_truncated", "verification", lambda r: bool(r["rationale_truncated"]),
         "the rationale sentence is beyond the verifier's 512-token input"),
    Fact("spurious_evidence", "verification", lambda r: r["decomposition"] == "spurious_evidence",
         "NEI claim decided as SUPPORT/CONTRADICT by a retrieved on-topic abstract"),
]


def rationale_truncated(tokenizer, doc: Document, claim: str, sentence_ids, max_length: int = 512) -> bool:
    """True if the last gold rationale sentence falls beyond the verifier's input limit.

    The verifier truncates the premise (title + abstract), never the claim; the
    budget is max_length minus the claim tokens and the 3 special tokens.
    """
    budget = max_length - len(tokenizer(claim, add_special_tokens=False)["input_ids"]) - 3
    last = max(sentence_ids)
    prefix = " ".join([doc.title, *doc.sentences[: last + 1]])
    return len(tokenizer(prefix, add_special_tokens=False)["input_ids"]) > budget


def build_sample(
    claims: Mapping[str, Claim],
    corpus: Mapping[str, Document],
    texts: Mapping[str, Mapping[str, str]],
    features: pd.DataFrame,
    ranks: Mapping[str, pd.Series],
    decomposition: pd.DataFrame,
    pipeline_deciding: pd.Series,
    oracle: pd.DataFrame,
    top1: Mapping[str, Mapping[str, str]],
    nli_tokenizer,
    acronym_ids: set[str],
    n_verifier: int = 25,
    n_spurious: int = 15,
    seed: int = 0,
) -> pd.DataFrame:
    """Select the failures to annotate: all retrieval failures below rank 3 and a seeded sample of verdict errors."""
    def title(doc_id):
        return corpus[doc_id].title if isinstance(doc_id, str) and doc_id in corpus else ""

    def rationale(c: Claim) -> str:
        return " || ".join(" ".join(corpus[e.doc_id].sentences[i] for i in e.sentence_ids) for e in c.evidence[:2])

    base = {}
    for cid, c in claims.items():
        base[cid] = {
            "claim_id": cid, "label": c.label,
            "claim_en": c.text, "claim_it": texts["it"][cid], "claim_it2en": texts["it2en"][cid],
            "gold_titles": " || ".join(title(d) for d in sorted(c.evidence_doc_ids)),
            "gold_rationale": rationale(c),
            **{f"rank_{s}": float(r.get(cid, np.inf)) for s, r in ranks.items()},
            **{f"top1_{s}": title(t.get(cid)) for s, t in top1.items()},
            **features.loc[cid, ["has_number", "has_acronym", "negation",
                                 "n_lost_gold_terms", "lost_gold_terms"]].to_dict(),
            "acronym_translated": cid in acronym_ids,
        }

    rows = []
    for cid, b in base.items():  # retrieval failures (claims with evidence only)
        if b["label"] != "NEI" and (_fails(pd.Series(b), "bm25_it2en") or _fails(pd.Series(b), "me5_it")):
            failing = "+".join(s for s in ("bm25_it2en", "me5_it") if b[f"rank_{s}"] > FAIL_RANK)
            rows.append(dict(b, error_type="retrieval", failing=failing))

    rng = np.random.default_rng(seed)  # verification failures of translate-then-BM25 + DeBERTa
    for cat, n in (("verifier_error", n_verifier), ("spurious_evidence", n_spurious)):
        ids = sorted(decomposition.index[decomposition["category"] == cat])
        for cid in sorted(rng.choice(ids, size=min(n, len(ids)), replace=False), key=int):
            c = claims[cid]
            trunc = any(rationale_truncated(nli_tokenizer, corpus[e.doc_id], texts["it2en"][cid], e.sentence_ids)
                        for e in c.evidence)
            # the abstract that decided the WRONG verdict: the retrieved one for spurious evidence,
            # the gold/cited one (oracle) otherwise
            decider = pipeline_deciding.get(cid) if cat == "spurious_evidence" else oracle.loc[cid, "deciding_doc"]
            rows.append(dict(base[cid], error_type="verification", failing="deberta_bm25_it2en",
                             decomposition=cat, pred=decomposition.loc[cid, "pred"],
                             oracle_pred=oracle.loc[cid, "pred"], deciding_title=title(decider),
                             deciding_text=corpus[decider].text() if title(decider) else "",
                             rationale_truncated=trunc))

    out = pd.DataFrame(rows)
    for q in QUESTIONS:
        out[q.qid] = [("" if q.error_type == r["error_type"] and q.applies(r) else "-") for _, r in out.iterrows()]
    out["note"] = ""
    return out


# ------------------------------------------------------------------ annotation sheet (markdown)

HEADER = """# Foglio di annotazione degli errori

Per ogni domanda scrivi dopo la freccia `->` una sola risposta: `y` (sì), `n` (no) oppure `?`
(non riesco a decidere: è una risposta valida e viene contata). La riga `nota:` è facoltativa.
Non modificare nient'altro. Guida: `annotations/ERROR_CODEBOOK.md`.
Poi lancia `python main.py analysis`: le risposte vengono lette e conservate.

"""


def _wrap(label: str, text: str, width: int = 110) -> str:
    return textwrap.fill(str(text), width=width, initial_indent=f"- {label}: ", subsequent_indent="  ")


def _rank(x) -> str:
    return "oltre 100" if not np.isfinite(x) else str(int(x))


def write_sheet(sample: pd.DataFrame, path: str | Path) -> None:
    """Write the annotation sheet (Markdown, questions in Italian) with one block per failure."""
    parts = [HEADER]
    for _, r in sample.iterrows():
        parts.append(f"### {r['error_type']} {r['claim_id']}\n")
        parts.append(_wrap("IT     ", r["claim_it"]))
        parts.append(_wrap("IT->EN ", r["claim_it2en"]))
        parts.append(_wrap("EN     ", r["claim_en"]))
        if r["error_type"] == "retrieval":
            parts.append(_wrap("abstract gold", r["gold_titles"]))
            parts.append(_wrap("mE5 top-1    ", r["top1_me5_it"]))
            parts.append(f"- rango dell'abstract gold: BM25 en {_rank(r['rank_bm25_en'])}, "
                         f"BM25 it2en {_rank(r['rank_bm25_it2en'])}, mE5 it {_rank(r['rank_me5_it'])}")
        else:
            parts.append(f"- etichetta vera: {r['label']}; verdetto con evidenza gold: {r['oracle_pred']}; "
                         f"verdetto della pipeline: {r['pred']}")
            if r["label"] != "NEI":
                parts.append(_wrap("EVIDENZA", r["gold_rationale"]))
            else:
                parts.append(_wrap("ABSTRACT DECISIVO", f"{r['deciding_title']}. {r['deciding_text']}"))
        parts.append("")
        for q in QUESTIONS:
            if r[q.qid] != "-":
                parts.append(f"[{q.qid}] {q.text_it} (y/n/?) -> {r[q.qid]}".rstrip())
        parts.append(f"nota: {r['note']}".rstrip())
        parts.append("")
    Path(path).write_text("\n".join(parts) + "\n", encoding="utf-8")


_CASE = re.compile(r"^### (retrieval|verification) (\S+)\s*$")
_ANSWER = re.compile(r"^\[(q_\w+)\].*->\s*(.*?)\s*$")
_NOTE = re.compile(r"^nota:\s*(.*?)\s*$")


def read_sheet(path: str | Path) -> dict[tuple[str, str], dict[str, str]]:
    """Answers in the sheet: {(claim_id, error_type): {qid: answer, 'note': text}}.

    Raises ValueError listing every invalid answer, so that a typo is never read as "no answer".
    """
    path = Path(path)
    if not path.exists():
        return {}
    out, key, bad = {}, None, []
    for line in path.read_text(encoding="utf-8").splitlines():
        if m := _CASE.match(line):
            key = (m.group(2), m.group(1))
            out[key] = {}
        elif key and (m := _ANSWER.match(line)):
            raw = m.group(2).strip().lower()
            if raw and raw not in ANSWERS:
                bad.append(f"{key[1]} {key[0]} {m.group(1)}: '{m.group(2)}'")
            out[key][m.group(1)] = ANSWERS.get(raw, "")
        elif key and (m := _NOTE.match(line)):
            out[key]["note"] = m.group(1)
    if bad:
        raise ValueError("invalid answers (use y, n or ?):\n" + "\n".join(bad))
    return out


def merge_answers(sample: pd.DataFrame, answers: Mapping[tuple[str, str], Mapping[str, str]]) -> pd.DataFrame:
    """Copy the annotator's answers into the sample; questions that do not apply stay '-'."""
    out = sample.copy()
    for i, r in out.iterrows():
        given = answers.get((r["claim_id"], r["error_type"]), {})
        for q in QUESTIONS:
            if r[q.qid] != "-" and given.get(q.qid):
                out.at[i, q.qid] = given[q.qid]
        if given.get("note"):
            out.at[i, "note"] = given["note"]
    return out


# ------------------------------------------------------------------ causes

def causes(row: pd.Series) -> list[str]:
    """Return the set of causes of one failure: facts that hold plus human answers that point to a cause."""
    found = [f.cause for f in FACTS if f.error_type == row["error_type"] and f.test(row)]
    found += [q.cause for q in QUESTIONS if row.get(q.qid) == q.cause_if]
    return found


def cause_table(annotated: pd.DataFrame) -> pd.DataFrame:
    """One row per cause: in how many cases it applies, is present, is uncertain (?) or unanswered."""
    rows = []
    for et, group in annotated.groupby("error_type"):
        for f in (f for f in FACTS if f.error_type == et):
            hit = group.apply(f.test, axis=1)
            rows.append({"error_type": et, "cause": f.cause, "source": "fact", "n_applicable": len(group),
                         "n_with_cause": int(hit.sum()), "share": float(hit.mean()),
                         "n_uncertain": 0, "n_missing": 0, "definition": f.definition})
        for q in (q for q in QUESTIONS if q.error_type == et):
            a = group[q.qid]
            a = a[a != "-"]
            n_with = int((a == q.cause_if).sum())
            answered = int(a.isin(["y", "n"]).sum())
            rows.append({"error_type": et, "cause": q.cause, "source": "answer", "n_applicable": len(a),
                         "n_with_cause": n_with, "share": n_with / answered if answered else float("nan"),
                         "n_uncertain": int((a == "?").sum()), "n_missing": int((a == "").sum()),
                         "definition": f"answer {q.cause_if} to {q.qid}: {q.definition}"})
    return pd.DataFrame(rows)


def annotation_status(annotated: pd.DataFrame) -> dict:
    """Summarise the annotation: cases, answered and uncertain questions, failures with several causes."""
    qs = annotated[[q.qid for q in QUESTIONS]]
    asked = qs != "-"
    n_causes = annotated["causes"].str.split(";").apply(lambda xs: len([x for x in xs if x]))
    return {
        "n_cases": int(len(annotated)),
        "by_error_type": annotated["error_type"].value_counts().to_dict(),
        "questions_asked": int(asked.to_numpy().sum()),
        "questions_answered": int((asked & (qs != "")).to_numpy().sum()),
        "answers_uncertain": int((qs == "?").to_numpy().sum()),
        "n_multiple_causes": annotated[n_causes > 1]["error_type"].value_counts().to_dict(),
        "n_without_cause": annotated[n_causes == 0]["error_type"].value_counts().to_dict(),
    }
