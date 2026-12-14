"""Stratified tables and regressions relating claim properties to failures.

* **Stratification**: for each binary property, the mean of a per-claim score
  (e.g. nDCG@10 of a system) on the claims with and without it, each with a 95%
  bootstrap interval. Descriptive: properties are correlated with each other
  (e.g. numbers and acronyms), so one table at a time can mislead.
* **Logistic regression**: P(success) = sigmoid(b0 + sum_j b_j x_j), the
  classifier of L0.3 used for inference instead of prediction. Each coefficient
  is the effect of one property *holding the others fixed*; exp(b_j) is an odds
  ratio. Continuous properties are standardised (1 unit = 1 standard deviation)
  so their coefficients are comparable. With ~190 claims and ~60 failures the
  model must stay small (about 10 events per predictor), and it is read for the
  direction and rough size of the effects, not as a predictive model.
* **Linear regression (OLS)** of a per-claim difference between two systems:
  which properties make one system better than the other on the same claim.
"""

from __future__ import annotations

from typing import Mapping, Sequence

import numpy as np
import pandas as pd

from xfc.evaluation.metrics import bootstrap_ci


def stratify(scores: Mapping[str, pd.Series], features: pd.DataFrame, binary_cols: Sequence[str]) -> pd.DataFrame:
    """Rows: (property, value); columns: n and mean [CI] of each system's per-claim score."""
    rows = []
    for col in binary_cols:
        for value in (True, False):
            ids = features.index[features[col] == value]
            row = {"property": col, "value": value}
            for name, s in scores.items():
                ids_s = ids.intersection(s.index)
                row["n"] = len(ids_s)
                if len(ids_s) == 0:
                    row[name] = np.nan
                    row[f"{name}_ci"] = ""
                    continue
                mean, lo, hi = bootstrap_ci(s.loc[ids_s].to_numpy())
                row[name] = mean
                row[f"{name}_ci"] = f"[{lo:.2f}, {hi:.2f}]"
            rows.append(row)
    return pd.DataFrame(rows)


def _design(features: pd.DataFrame, binary: Sequence[str], continuous: Sequence[str]) -> pd.DataFrame:
    X = pd.DataFrame(index=features.index)
    for col in binary:
        X[col] = features[col].astype(float)
    for col in continuous:
        x = features[col].astype(float)
        X[f"{col}_z"] = (x - x.mean()) / x.std()
    return X


def logistic(y: pd.Series, features: pd.DataFrame, binary: Sequence[str], continuous: Sequence[str]) -> pd.DataFrame:
    """Logit of a 0/1 outcome; returns coefficient, 95% CI, odds ratio and p-value per predictor."""
    import statsmodels.api as sm

    X = _design(features.loc[y.index], binary, continuous)
    model = sm.Logit(y.astype(float), sm.add_constant(X)).fit(disp=False)
    ci = model.conf_int()
    out = pd.DataFrame({"coef": model.params, "ci_low": ci[0], "ci_high": ci[1],
                        "odds_ratio": np.exp(model.params), "p": model.pvalues})
    out.attrs.update({"n": int(model.nobs), "events": int(y.sum()), "non_events": int(len(y) - y.sum()),
                      "pseudo_r2": float(model.prsquared)})
    return out


def ols(y: pd.Series, features: pd.DataFrame, binary: Sequence[str], continuous: Sequence[str]) -> pd.DataFrame:
    """OLS with heteroskedasticity-robust (HC3) standard errors."""
    import statsmodels.api as sm

    X = _design(features.loc[y.index], binary, continuous)
    model = sm.OLS(y.astype(float), sm.add_constant(X)).fit(cov_type="HC3")
    ci = model.conf_int()
    out = pd.DataFrame({"coef": model.params, "ci_low": ci[0], "ci_high": ci[1], "p": model.pvalues})
    out.attrs.update({"n": int(model.nobs), "r2": float(model.rsquared)})
    return out
