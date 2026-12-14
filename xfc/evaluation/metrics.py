"""Retrieval metrics computed per query, so they can be stratified and bootstrapped.

All metrics use binary relevance (a document is relevant if it contains gold
evidence for the claim).

* ``recall@k``  : fraction of the relevant documents that appear in the top k.
* ``success@k`` : 1 if at least one relevant document is in the top k. For
  fact-checking this is often what matters: one good piece of evidence is
  enough for the verifier.
* ``ndcg@k``    : DCG@k / IDCG@k with gain 1 for relevant docs and
  discount 1 / log2(rank + 1).
* ``mrr@k``     : 1 / rank of the first relevant document (0 if none in top k).
"""

from __future__ import annotations

import math
from typing import Iterable, Mapping

import numpy as np
import pandas as pd

from xfc.retrieval.base import Run

DEFAULT_KS = (1, 3, 5, 10, 20, 100)


def recall_at_k(ranked: list[str], relevant: set[str], k: int) -> float:
    """Share of the relevant documents found in the top k."""
    if not relevant:
        raise ValueError("recall is undefined without relevant documents")
    return len(set(ranked[:k]) & relevant) / len(relevant)


def success_at_k(ranked: list[str], relevant: set[str], k: int) -> float:
    """1 if at least one relevant document is in the top k, else 0."""
    return float(any(d in relevant for d in ranked[:k]))


def ndcg_at_k(ranked: list[str], relevant: set[str], k: int) -> float:
    """Binary-relevance nDCG@k: discounted gain of the ranking divided by that of the ideal ranking."""
    dcg = sum(1.0 / math.log2(i + 2) for i, d in enumerate(ranked[:k]) if d in relevant)
    ideal = sum(1.0 / math.log2(i + 2) for i in range(min(len(relevant), k)))
    return dcg / ideal if ideal > 0 else 0.0


def mrr_at_k(ranked: list[str], relevant: set[str], k: int) -> float:
    """Reciprocal rank of the first relevant document within the top k (0 if none)."""
    for i, d in enumerate(ranked[:k]):
        if d in relevant:
            return 1.0 / (i + 1)
    return 0.0


def first_relevant_rank(ranked: list[str], relevant: set[str]) -> float:
    """1-based rank of the first relevant doc; inf if not retrieved at all."""
    for i, d in enumerate(ranked):
        if d in relevant:
            return float(i + 1)
    return math.inf


def per_query_metrics(
    run: Run,
    qrels: Mapping[str, set[str]],
    ks: Iterable[int] = DEFAULT_KS,
    ndcg_k: int = 10,
    mrr_k: int = 10,
) -> pd.DataFrame:
    """One row per query in ``qrels``. Queries missing from the run count as failures."""
    rows = []
    for qid, relevant in qrels.items():
        ranked = [d for d, _ in run.get(qid, [])]
        row = {"qid": qid, "n_relevant": len(relevant)}
        for k in ks:
            row[f"recall@{k}"] = recall_at_k(ranked, relevant, k)
            row[f"success@{k}"] = success_at_k(ranked, relevant, k)
        row[f"ndcg@{ndcg_k}"] = ndcg_at_k(ranked, relevant, ndcg_k)
        row[f"mrr@{mrr_k}"] = mrr_at_k(ranked, relevant, mrr_k)
        row["first_rel_rank"] = first_relevant_rank(ranked, relevant)
        rows.append(row)
    return pd.DataFrame(rows).set_index("qid")


def aggregate(per_query: pd.DataFrame) -> dict[str, float]:
    """Macro-average over queries (the usual IR convention)."""
    cols = [c for c in per_query.columns if "@" in c]
    return {c: float(per_query[c].mean()) for c in cols}


def bootstrap_ci(
    values: np.ndarray, n_boot: int = 10_000, alpha: float = 0.05, seed: int = 0
) -> tuple[float, float, float]:
    """Mean and percentile bootstrap confidence interval over queries."""
    values = np.asarray(values, dtype=float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(values), size=(n_boot, len(values)))
    means = values[idx].mean(axis=1)
    lo, hi = np.quantile(means, [alpha / 2, 1 - alpha / 2])
    return float(values.mean()), float(lo), float(hi)


def paired_bootstrap_test(
    a: np.ndarray, b: np.ndarray, n_boot: int = 10_000, seed: int = 0
) -> dict[str, float]:
    """Paired bootstrap on per-query differences (system A minus system B).

    Returns the mean difference, its 95% CI and a two-sided p-value estimated as
    twice the fraction of resampled mean differences on the opposite side of 0.
    """
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    if a.shape != b.shape:
        raise ValueError("Paired test needs the same queries in the same order")
    diff = a - b
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(diff), size=(n_boot, len(diff)))
    boot = diff[idx].mean(axis=1)
    lo, hi = np.quantile(boot, [0.025, 0.975])
    if diff.mean() >= 0:
        p = 2 * float((boot <= 0).mean())
    else:
        p = 2 * float((boot >= 0).mean())
    return {"mean_diff": float(diff.mean()), "ci_low": float(lo), "ci_high": float(hi), "p": min(p, 1.0)}


def holm_adjust(pvalues: Iterable[float]) -> list[float]:
    """Holm-Bonferroni adjusted p-values (family-wise error control, no independence assumed).

    Sort the m p-values ascending; the i-th smallest (0-based) is multiplied by
    (m - i), then a running maximum keeps the adjusted values monotone.
    """
    p = list(pvalues)
    m = len(p)
    order = sorted(range(m), key=lambda i: p[i])
    adjusted = [0.0] * m
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * p[i]))
        adjusted[i] = running
    return adjusted
