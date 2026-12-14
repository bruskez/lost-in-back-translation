"""Verdict metrics (3 classes: SUPPORT / NEI / CONTRADICT), as in the course (L0.3).

* Per class: precision = TP / (TP + FP), recall = TP / (TP + FN), F1 their
  harmonic mean.
* **Macro-F1**: the mean of the three F1 values, so every class counts the same.
  It is the main metric because the classes are unbalanced (in dev 124 SUPPORT,
  112 NEI, 64 CONTRADICT) and accuracy is dominated by the large classes.
* Confidence intervals by bootstrap over claims: draw the claims with
  replacement and *recompute* the metric (macro-F1 is not a mean of per-claim
  values, so it cannot be averaged like nDCG).
* Paired comparison of two systems on the same claims: the difference of the
  metric on the same resampled claims, plus the exact McNemar test on the claims
  where only one of the two is right (L0.3).
"""

from __future__ import annotations

from typing import Sequence

import numpy as np
import pandas as pd
from scipy.stats import binomtest

LABELS = ("SUPPORT", "NEI", "CONTRADICT")


def _encode(y: Sequence[str], labels: Sequence[str] = LABELS) -> np.ndarray:
    index = {l: i for i, l in enumerate(labels)}
    return np.array([index[v] for v in y])


def confusion(y_true: Sequence[str], y_pred: Sequence[str], labels: Sequence[str] = LABELS) -> pd.DataFrame:
    """Rows = gold label, columns = predicted label."""
    t, p = _encode(y_true, labels), _encode(y_pred, labels)
    m = np.zeros((len(labels), len(labels)), dtype=int)
    np.add.at(m, (t, p), 1)
    return pd.DataFrame(m, index=pd.Index(labels, name="gold"), columns=pd.Index(labels, name="predicted"))


def _prf(m: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    tp = np.diag(m).astype(float)
    pred, gold = m.sum(axis=0), m.sum(axis=1)
    precision = np.divide(tp, pred, out=np.zeros_like(tp), where=pred > 0)
    recall = np.divide(tp, gold, out=np.zeros_like(tp), where=gold > 0)
    denom = precision + recall
    f1 = np.divide(2 * precision * recall, denom, out=np.zeros_like(tp), where=denom > 0)
    return precision, recall, f1


def _fast_scores(t: np.ndarray, p: np.ndarray, k: int) -> tuple[float, float]:
    m = np.zeros((k, k), dtype=int)
    np.add.at(m, (t, p), 1)
    return float(_prf(m)[2].mean()), float((t == p).mean())


def per_class(y_true: Sequence[str], y_pred: Sequence[str], labels: Sequence[str] = LABELS) -> pd.DataFrame:
    """Precision, recall, F1 and support for each verdict label."""
    m = confusion(y_true, y_pred, labels).to_numpy()
    p, r, f = _prf(m)
    return pd.DataFrame({"precision": p, "recall": r, "f1": f, "support": m.sum(axis=1)}, index=list(labels))


def classification_summary(y_true: Sequence[str], y_pred: Sequence[str], n_boot: int = 10_000,
                           seed: int = 0, labels: Sequence[str] = LABELS) -> dict:
    """Macro-F1 and accuracy with 95% bootstrap intervals, plus F1 of each class."""
    t, p = _encode(y_true, labels), _encode(y_pred, labels)
    k = len(labels)
    macro, acc = _fast_scores(t, p, k)
    rng = np.random.default_rng(seed)
    boot = np.array([_fast_scores(t[s], p[s], k) for s in rng.integers(0, len(t), (n_boot, len(t)))])
    lo, hi = np.percentile(boot, [2.5, 97.5], axis=0)
    out = {"n": len(t), "macro_f1": macro, "macro_f1_ci": f"[{lo[0]:.3f}, {hi[0]:.3f}]",
           "accuracy": acc, "accuracy_ci": f"[{lo[1]:.3f}, {hi[1]:.3f}]"}
    pc = per_class(y_true, y_pred, labels)
    for lab in labels:
        out[f"f1_{lab.lower()}"] = float(pc.loc[lab, "f1"])
        out[f"recall_{lab.lower()}"] = float(pc.loc[lab, "recall"])
    return out


def paired_classification(y_true: Sequence[str], pred_a: Sequence[str], pred_b: Sequence[str],
                          n_boot: int = 10_000, seed: int = 0, labels: Sequence[str] = LABELS) -> dict:
    """A - B on the same claims: macro-F1 and accuracy differences with 95% CI, McNemar on correctness."""
    t, a, b = _encode(y_true, labels), _encode(pred_a, labels), _encode(pred_b, labels)
    k = len(labels)
    fa, aa = _fast_scores(t, a, k)
    fb, ab = _fast_scores(t, b, k)
    rng = np.random.default_rng(seed)
    diffs = []
    for s in rng.integers(0, len(t), (n_boot, len(t))):
        x, y = _fast_scores(t[s], a[s], k), _fast_scores(t[s], b[s], k)
        diffs.append((x[0] - y[0], x[1] - y[1]))
    lo, hi = np.percentile(np.array(diffs), [2.5, 97.5], axis=0)
    only_a = int(((a == t) & (b != t)).sum())
    only_b = int(((a != t) & (b == t)).sum())
    p = binomtest(only_a, only_a + only_b, 0.5).pvalue if only_a + only_b else 1.0
    return {
        "macro_f1_diff": fa - fb, "macro_f1_ci_low": lo[0], "macro_f1_ci_high": hi[0],
        "accuracy_diff": aa - ab, "accuracy_ci_low": lo[1], "accuracy_ci_high": hi[1],
        "only_A_right": only_a, "only_B_right": only_b, "p_mcnemar": float(p),
    }
