"""BM25 baseline on the original English claims.

1. Grid search (k1, b, preprocessing, title) on the TRAIN split.
2. Evaluate the tuned configuration and the Anserini/BEIR default on DEV,
   under both relevance protocols, with bootstrap confidence intervals.
3. Save runs (TREC format), per-query metrics and summary tables.

Usage:
    python main.py bm25 --config configs/bm25_en.toml
"""

from __future__ import annotations

import argparse
import json
import tomllib
from dataclasses import asdict
from pathlib import Path

import pandas as pd

from xfc.data import SciFactDataset
from xfc.evaluation import bootstrap_ci, paired_bootstrap_test, per_query_metrics
from xfc.retrieval import BM25Config, BM25Retriever, TokenizerConfig, save_run
from xfc.retrieval.tuning import best_config, grid_search_bm25

REPORT_METRICS = ["ndcg@10", "mrr@10", "recall@1", "recall@3", "recall@10", "recall@100", "success@3", "success@10"]


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="main.py bm25")
    parser.add_argument("--config", type=Path, default=Path("configs/bm25_en.toml"))
    args = parser.parse_args(argv)
    cfg = tomllib.loads(args.config.read_text())
    out = Path(cfg["output"]["dir"])
    out.mkdir(parents=True, exist_ok=True)

    ds = SciFactDataset.from_dir(cfg["data"]["dir"])
    docs = list(ds.iter_documents())

    # ---------------------------------------------------------------- tuning
    t = cfg["tuning"]
    tok_variants = {name: TokenizerConfig(**kw) for name, kw in t["tokenizers"].items()}
    train_qrels = ds.qrels(t["split"], t["protocol"])
    train_queries = {c.claim_id: c.text for c in ds.get_claims(t["split"]) if c.claim_id in train_qrels}
    print(f"Tuning on {len(train_queries)} {t['split']} claims ({t['protocol']} protocol)...")
    grid = grid_search_bm25(
        docs, train_queries, train_qrels,
        k1_values=t["k1"], b_values=t["b"],
        tokenizer_variants=tok_variants, include_title_values=t["include_title"],
    )
    grid.to_csv(out / "tuning_grid.csv", index=False)
    tuned_cfg, best_row = best_config(grid, tok_variants, metric=t["metric"])
    print("Best on train:", best_row[["tokenizer", "include_title", "k1", "b", t["metric"]]].to_dict())

    # Best score per preprocessing variant (ablation table for the paper).
    ablation = (
        grid.sort_values(t["metric"], ascending=False)
        .groupby(["tokenizer", "include_title"], as_index=False)
        .first()[["tokenizer", "include_title", "k1", "b", t["metric"], "recall@10"]]
        .sort_values(t["metric"], ascending=False)
    )
    ablation.to_csv(out / "tuning_ablation.csv", index=False)

    # ---------------------------------------------------------------- evaluation
    e = cfg["evaluation"]
    systems = {
        "bm25_default": BM25Config(k1=e["default_k1"], b=e["default_b"]),
        "bm25_course": BM25Config(k1=e["course_k1"], b=e["course_b"]),
        "bm25_tuned": tuned_cfg,
    }
    queries = {c.claim_id: c.text for c in ds.get_claims(e["split"])}

    summary_rows, per_query = [], {}
    for name, sys_cfg in systems.items():
        retriever = BM25Retriever(sys_cfg)
        retriever.index(docs)
        run = retriever.search(queries, k=e["retrieve_k"])
        save_run(run, out / f"run_{name}_{e['split']}.trec", tag=name)
        for proto in e["protocols"]:
            qrels = ds.qrels(e["split"], proto)
            pq = per_query_metrics(run, qrels)
            pq.to_csv(out / f"per_query_{name}_{proto}.csv")
            per_query[(name, proto)] = pq
            row = {"system": name, "protocol": proto, "n_queries": len(qrels)}
            for m in REPORT_METRICS:
                mean, lo, hi = bootstrap_ci(pq[m].to_numpy())
                row[m] = mean
                row[f"{m}_ci"] = f"[{lo:.3f}, {hi:.3f}]"
            summary_rows.append(row)

    summary = pd.DataFrame(summary_rows)
    summary.to_csv(out / "summary.csv", index=False)

    # Is tuning worth it? Paired test on the main protocol.
    tests = {}
    for proto in e["protocols"]:
        a = per_query[("bm25_tuned", proto)]
        tests[proto] = {}
        for ref in ("bm25_default", "bm25_course"):
            b = per_query[(ref, proto)].loc[a.index]
            tests[proto][f"tuned_vs_{ref.removeprefix('bm25_')}"] = {
                m: paired_bootstrap_test(a[m].to_numpy(), b[m].to_numpy()) for m in ["ndcg@10", "recall@10"]
            }

    (out / "config_tuned.json").write_text(json.dumps(asdict(tuned_cfg), indent=2))
    (out / "tuned_vs_default.json").write_text(json.dumps(tests, indent=2))

    pd.set_option("display.width", 200)
    print("\nAblation (best per preprocessing variant, train):")
    print(ablation.to_string(index=False, float_format="%.3f"))
    print(f"\nResults on {e['split']}:")
    print(summary[["system", "protocol", "n_queries", *REPORT_METRICS]].to_string(index=False, float_format="%.3f"))
    print("\nTuned vs default and course defaults (paired bootstrap):")
    print(json.dumps(tests, indent=2))


if __name__ == "__main__":
    main()
