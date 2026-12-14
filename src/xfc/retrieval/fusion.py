"""Hybrid retrieval by fusing the rankings of several retrievers.

Fusion works on *runs* (each system's top-k list), not on retrievers, so the
fused systems may receive different queries: e.g. BM25 on the machine-translated
claim and a multilingual encoder on the original Italian claim.

Two methods:

* **Reciprocal Rank Fusion** (Cormack, Clarke & Buettcher, SIGIR 2009)::

      rrf(d) = sum_s 1 / (k + rank_s(d))

  Uses only ranks, so the very different score scales of BM25 (unbounded) and
  cosine similarity (in [-1, 1]) do not matter. k = 60 is the value proposed in
  the original paper; it has no parameter tuned on our data.

* **Weighted score fusion** (convex combination)::

      score(d) = alpha * norm(s_lex(d)) + (1 - alpha) * norm(s_dense(d))

  with per-query min-max normalisation over each run's top-k. A document absent
  from one run gets 0 for that system (it scored at most as low as the k-th one).
  ``alpha`` must be chosen on training data, never on the test set.
"""

from __future__ import annotations

from typing import Mapping, Sequence

from xfc.retrieval.base import Run


def _sorted(scores: dict[str, float], k: int) -> list[tuple[str, float]]:
    # Ties broken by doc id so the output is deterministic.
    return sorted(scores.items(), key=lambda x: (-x[1], x[0]))[:k]


def rrf(runs: Sequence[Run], k_rrf: int = 60, k: int = 100) -> Run:
    """Reciprocal Rank Fusion of any number of runs."""
    qids = set().union(*runs) if runs else set()
    out: Run = {}
    for qid in qids:
        scores: dict[str, float] = {}
        for run in runs:
            for rank, (doc_id, _) in enumerate(run.get(qid, []), start=1):
                scores[doc_id] = scores.get(doc_id, 0.0) + 1.0 / (k_rrf + rank)
        out[qid] = _sorted(scores, k)
    return out


def minmax(ranking: list[tuple[str, float]]) -> dict[str, float]:
    """Min-max normalise one query's scores to [0, 1] (all equal -> all 1)."""
    if not ranking:
        return {}
    vals = [s for _, s in ranking]
    lo, hi = min(vals), max(vals)
    if hi == lo:
        return {d: 1.0 for d, _ in ranking}
    return {d: (s - lo) / (hi - lo) for d, s in ranking}


def weighted_fusion(run_a: Run, run_b: Run, alpha: float, k: int = 100) -> Run:
    """alpha * norm(run_a) + (1 - alpha) * norm(run_b); alpha=1 -> only run_a."""
    if not 0.0 <= alpha <= 1.0:
        raise ValueError("alpha must be in [0, 1]")
    out: Run = {}
    for qid in set(run_a) | set(run_b):
        na, nb = minmax(run_a.get(qid, [])), minmax(run_b.get(qid, []))
        scores = {d: alpha * na.get(d, 0.0) + (1 - alpha) * nb.get(d, 0.0) for d in set(na) | set(nb)}
        out[qid] = _sorted(scores, k)
    return out


def restrict(run: Run, qids: Mapping | Sequence) -> Run:
    """Keep only the given query ids (helper for evaluation subsets)."""
    return {q: run[q] for q in qids if q in run}
