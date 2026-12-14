"""Figures of the paper, drawn from the result files (no model is run).

Usage:
    python main.py figures            # -> paper/figures/*.pdf

If a local slides/ folder exists (the presentation is not in the repository), the same figures are
also written there as SVG.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

RES = Path("results")
OUT = Path("paper/figures")
SLIDES = Path("slides/assets/figs")  # same figures as SVG, only if the local slides/ folder exists
COLUMN = 3.3  # figure width in inches (small fonts, scaled to 62% of the text width in the paper)

plt.rcParams.update({"font.size": 8, "axes.titlesize": 8, "legend.fontsize": 7, "pdf.fonttype": 42,
                     "font.family": "serif"})


def _save(fig, name: str, **kw) -> None:
    fig.savefig(OUT / f"{name}.pdf", **kw)
    if SLIDES.parent.parent.exists():
            fig.savefig(SLIDES / f"{name}.svg", transparent=True, **kw)
    plt.close(fig)


def _ci(s: str) -> tuple[float, float]:
    lo, hi = s.strip("[]").split(",")
    return float(lo), float(hi)


def retrieval() -> None:
    names = {"bm25_it": "BM25 (it, raw)", "me5_it": "mE5 (it)", "bm25_it2en": "BM25 (it2en)",
             "me5_it2en": "mE5 (it2en)", "hyb_rrf_it": "Hybrid RRF (it)",
             "e5_it2en": "E5 (it2en)", "bm25_en": "BM25 (en)", "e5_en": "E5 (en)",
             "hyb_w_it": "Hybrid weighted (it)"}
    s = pd.read_csv(RES / "retrieval" / "summary.csv")
    s = s[(s["protocol"] == "evidence") & s["system"].isin(names)].set_index("system").loc[list(names)]
    lo = s["ndcg@10_ci"].map(lambda v: _ci(v)[0])
    hi = s["ndcg@10_ci"].map(lambda v: _ci(v)[1])
    colour = ["tab:grey" if k.endswith("_en") else "tab:blue" if "it2en" in k or k == "bm25_it"
              else "tab:orange" if k == "me5_it" else "tab:green" for k in s.index]
    fig, ax = plt.subplots(figsize=(COLUMN, 2.3))
    y = range(len(s))
    ax.errorbar(s["ndcg@10"], y, xerr=[s["ndcg@10"] - lo, hi - s["ndcg@10"]],
                fmt="none", ecolor="black", elinewidth=0.8, capsize=2)
    ax.scatter(s["ndcg@10"], y, c=colour, zorder=3, s=18)
    ax.set_yticks(list(y), [names[k] for k in s.index])
    ax.set_xlabel("nDCG@10, 95% bootstrap CI")
    ax.grid(axis="x", alpha=0.3)
    fig.tight_layout()
    _save(fig, "retrieval_ndcg")


def logit() -> None:
    t = pd.read_csv(RES / "analysis" / "logit_success_at_1.csv")
    labels = {"has_number": "has number", "has_acronym": "has acronym", "negation": "negation",
              "mt_lost_gold_term": "MT lost shared term", "idf_max_z": "max IDF (SD)",
              "overlap_gold_z": "overlap with gold (SD)", "fertility_it_z": "IT fertility (SD)"}
    fig, ax = plt.subplots(figsize=(COLUMN, 2.9))
    for j, (system, colour, name) in enumerate([("bm25_en", "tab:grey", "BM25 en (placebo)"),
                                                ("bm25_it2en", "tab:blue", "BM25 it2en"),
                                                ("me5_it", "tab:orange", "mE5 it")]):
        r = t[t["system"] == system].set_index("predictor").loc[list(labels)]
        y = [i + (j - 1) * 0.25 for i in range(len(labels))]
        ax.errorbar(r["coef"], y, xerr=[r["coef"] - r["ci_low"], r["ci_high"] - r["coef"]], fmt="o", ms=3,
                    capsize=2, elinewidth=0.8, color=colour, label=name)
    ax.axvline(0, color="black", lw=0.7)
    ax.set_yticks(range(len(labels)), list(labels.values()))
    ax.invert_yaxis()
    ax.set_xlabel("coefficient (log-odds), 95% CI")
    ax.legend(ncol=3, loc="lower center", bbox_to_anchor=(0.2, 1.0), frameon=False, columnspacing=0.8,
              handletextpad=0.2)
    ax.grid(axis="x", alpha=0.3)
    fig.tight_layout()
    _save(fig, "logit_success1")


def decomposition() -> None:
    d = pd.read_csv(RES / "verification" / "error_decomposition.csv", index_col=0)
    rows = {"deberta_bm25_en": "BM25 (en)", "deberta_bm25_it2en": "BM25 (it2en)", "deberta_me5_it": "mE5 (it)",
            "deberta_hybw_it": "Hybrid weighted (it)", "mdeberta_me5_it": "mE5 (it) + mDeBERTa"}
    d = d.loc[list(rows)]
    cats = [("correct", "tab:green"), ("verifier_error", "tab:red"), ("retrieval_miss", "tab:blue"),
            ("distraction", "tab:purple"), ("spurious_evidence", "tab:orange")]
    fig, ax = plt.subplots(figsize=(COLUMN, 1.9))
    left = pd.Series(0, index=d.index)
    for cat, colour in cats:
        ax.barh(range(len(d)), d[cat], left=left, color=colour, label=cat.replace("_", " "))
        left += d[cat]
    ax.set_yticks(range(len(d)), list(rows.values()))
    ax.invert_yaxis()
    ax.set_xlabel("claims (300 dev claims, top-3 evidence)")
    ax.legend(ncol=3, loc="lower center", bbox_to_anchor=(0.35, 1.0), frameon=False, columnspacing=0.8)
    fig.tight_layout()
    _save(fig, "verification_decomposition", bbox_inches="tight")


def main(argv: list[str] | None = None) -> None:
    argparse.ArgumentParser(prog="main.py figures", description="Figures of the paper from the result files.").parse_args(argv)
    OUT.mkdir(parents=True, exist_ok=True)
    retrieval()
    logit()
    decomposition()
    print("figures ->", OUT)


if __name__ == "__main__":
    main()
