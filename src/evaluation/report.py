"""Helpers that turn per-query metrics into the tables of the paper."""

from __future__ import annotations

from typing import Mapping, Sequence

import numpy as np
import pandas as pd
from scipy.stats import binomtest

from xfc.evaluation.metrics import bootstrap_ci, holm_adjust, paired_bootstrap_test

REPORT_METRICS = ["ndcg@10", "mrr@10", "recall@1", "recall@3", "recall@10", "recall@100", "success@3", "success@10"]


def summary_row(per_query: pd.DataFrame, metrics: Sequence[str] = REPORT_METRICS, **fields) -> dict:
    """Mean and 95% bootstrap CI (over queries) of each metric."""
    row = {**fields, "n_queries": len(per_query)}
    for m in metrics:
        mean, lo, hi = bootstrap_ci(per_query[m].to_numpy())
        row[m] = mean
        row[f"{m}_ci"] = f"[{lo:.3f}, {hi:.3f}]"
    return row


def discordant(a: np.ndarray, b: np.ndarray) -> dict:
    """Queries on which A is better, B is better, and the exact two-sided test on them.

    Ties are ignored. For a 0/1 metric (e.g. success@10) this is exactly the exact
    McNemar test of the course (L0.3): ``binomtest(only_A, only_A + only_B, 0.5)``,
    since the claims on which both systems succeed or both fail say nothing about
    which one is better. For a graded metric (nDCG) the same formula is the sign test.
    """
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    n_a, n_b = int((a > b).sum()), int((b > a).sum())
    p = binomtest(n_a, n_a + n_b, 0.5).pvalue if n_a + n_b > 0 else 1.0
    return {"n_A_better": n_a, "n_B_better": n_b, "p_exact": float(p)}


def paired_comparisons(
    per_query: Mapping[str, pd.DataFrame],
    pairs: Sequence[tuple[str, str]],
    metrics: Sequence[str],
) -> pd.DataFrame:
    """Paired comparison A - B on the same queries, for each pair and metric.

    Main quantity (as in the course, L0.3/L1.8): the mean difference and its 95%
    paired-bootstrap interval; if the interval excludes 0, the difference is not
    explained by the choice of the claims. Next to it: how many claims each
    system wins, the exact McNemar/sign test, and the bootstrap p-value with
    Holm correction within each metric (we run several comparisons on one test set).
    """
    rows = []
    for a, b in pairs:
        pa = per_query[a]
        pb = per_query[b].loc[pa.index]  # same queries, same order
        for m in metrics:
            t = paired_bootstrap_test(pa[m].to_numpy(), pb[m].to_numpy())
            rows.append({
                "A": a, "B": b, "metric": m,
                "A_mean": pa[m].mean(), "B_mean": pb[m].mean(),
                "diff": t["mean_diff"], "ci_low": t["ci_low"], "ci_high": t["ci_high"],
                "ci_excludes_0": bool(t["ci_low"] > 0 or t["ci_high"] < 0),
                **discordant(pa[m].to_numpy(), pb[m].to_numpy()),
                "p_boot": t["p"],
            })
    df = pd.DataFrame(rows)
    df["p_boot_holm"] = 0.0
    for m in metrics:
        sel = df["metric"] == m
        df.loc[sel, "p_boot_holm"] = holm_adjust(df.loc[sel, "p_boot"])
    return df
