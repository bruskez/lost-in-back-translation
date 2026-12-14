"""Where does a wrong verdict come from: retrieval or verification?

For every claim we compare the real pipeline (verifier on the top-k retrieved
abstracts) with the oracle (the SAME verifier on the gold abstracts). Since the
verifier is identical, a claim that the oracle gets right and the pipeline gets
wrong was lost because of the evidence it was given.

Categories (mutually exclusive, one per claim):

* ``correct``            pipeline right.
* ``verifier_error``     pipeline wrong AND oracle wrong: even with the gold
                         evidence the verifier fails, so better retrieval would
                         not fix it.
* ``retrieval_miss``     SUPPORT/CONTRADICT claim, oracle right, pipeline wrong,
                         and no gold abstract in the top k: the evidence was not found.
* ``distraction``        SUPPORT/CONTRADICT claim, oracle right, pipeline wrong,
                         although a gold abstract IS in the top k: another
                         retrieved abstract (or the aggregation) led to the wrong verdict.
* ``spurious_evidence``  NEI claim, oracle right (NEI), pipeline wrong: a retrieved
                         abstract was taken as support or contradiction.

``correct`` claims are also split into ``correct_with_gold`` (a gold abstract in
the top k) and ``correct_without_gold`` (right for another reason, e.g. a
non-gold abstract that also settles the claim, or a lucky NEI).
"""

from __future__ import annotations

from typing import Mapping, Sequence

import pandas as pd

CATEGORIES = ("correct", "verifier_error", "retrieval_miss", "distraction", "spurious_evidence")


def decompose(
    gold_labels: Mapping[str, str],
    pipeline_pred: Mapping[str, str],
    oracle_pred: Mapping[str, str],
    retrieved: Mapping[str, Sequence[str]],
    gold_docs: Mapping[str, set[str]],
) -> pd.DataFrame:
    """One row per claim with its error category; ``gold_docs`` = rationale abstracts (empty for NEI)."""
    rows = []
    for cid, label in gold_labels.items():
        hit = bool(set(retrieved.get(cid, [])) & gold_docs.get(cid, set()))
        ok, oracle_ok = pipeline_pred[cid] == label, oracle_pred[cid] == label
        if ok:
            cat = "correct"
        elif not oracle_ok:
            cat = "verifier_error"
        elif label == "NEI":
            cat = "spurious_evidence"
        else:
            cat = "distraction" if hit else "retrieval_miss"
        rows.append({"claim_id": cid, "label": label, "pred": pipeline_pred[cid],
                     "oracle_pred": oracle_pred[cid], "gold_in_topk": hit, "category": cat,
                     "correct_with_gold": ok and hit})
    return pd.DataFrame(rows).set_index("claim_id")


def decomposition_table(per_claim: Mapping[str, pd.DataFrame]) -> pd.DataFrame:
    """Counts of each category per pipeline (columns: categories, rows: pipelines)."""
    table = {name: df["category"].value_counts().reindex(CATEGORIES, fill_value=0) for name, df in per_claim.items()}
    out = pd.DataFrame(table).T
    out["n"] = out.sum(axis=1)
    return out
