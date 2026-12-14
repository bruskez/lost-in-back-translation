"""Phase 2: lexical, dense and hybrid retrieval for Italian claims vs English evidence.

1. Load the query conditions (en / it / it2en / it2en_draft) for the dev split.
2. Run every (retriever, query condition) system; corpus embeddings are cached.
3. Fuse lexical + dense runs (RRF; weighted fusion with alpha tuned on train).
4. Evaluate all runs with the same code, both relevance protocols, bootstrap CIs.
5. Paired bootstrap tests between systems (Holm-corrected).

Usage:
    python main.py retrieval --config configs/retrieval.toml
"""

from __future__ import annotations

import argparse
import json
import time
import tomllib
from pathlib import Path

import pandas as pd

from xfc.data import SciFactDataset
from xfc.data.translations import load_column, load_translations
from xfc.evaluation import aggregate, per_query_metrics
from xfc.evaluation.report import REPORT_METRICS, paired_comparisons, summary_row
from xfc.retrieval import (
    BM25Config,
    BM25Retriever,
    DenseConfig,
    DenseRetriever,
    TokenizerConfig,
    rrf,
    save_run,
    weighted_fusion,
)


def build_retriever(spec: dict, docs):
    t0 = time.time()
    if spec["type"] == "bm25":
        raw = json.loads(Path(spec["config"]).read_text())
        cfg = BM25Config(**{**raw, "tokenizer": TokenizerConfig(**raw["tokenizer"])})
        r = BM25Retriever(cfg)
        r.index(docs)
    elif spec["type"] == "dense":
        r = DenseRetriever(DenseConfig(**{k: v for k, v in spec.items() if k != "type"}))
        r.index(docs, show_progress=True)
    else:
        raise ValueError(spec["type"])
    print(f"  indexed {r.name} in {time.time() - t0:.0f}s")
    return r


def load_query_conditions(cfg: dict, ds: SciFactDataset, split: str) -> dict[str, dict[str, str]]:
    conditions = {"en": {c.claim_id: c.text for c in ds.get_claims(split)}}
    for name, q in cfg["queries"].items():
        if q["column"] in ("claim_it", "claim_it_draft"):
            tr = load_translations(q["file"])
            conditions[name] = {cid: getattr(t, q["column"]) for cid, t in tr.items()}
        else:
            conditions[name] = load_column(q["file"], q["column"])
        if set(conditions[name]) != set(conditions["en"]):
            raise ValueError(f"Query condition {name} does not cover the {split} claims")
    return conditions


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="main.py retrieval")
    parser.add_argument("--config", type=Path, default=Path("configs/retrieval.toml"))
    args = parser.parse_args(argv)
    cfg = tomllib.loads(args.config.read_text(encoding="utf-8"))
    d = cfg["data"]
    out = Path(cfg["output"]["dir"])
    (out / "runs").mkdir(parents=True, exist_ok=True)
    (out / "per_query").mkdir(parents=True, exist_ok=True)

    ds = SciFactDataset.from_dir(d["dir"])
    docs = list(ds.iter_documents())
    queries = load_query_conditions(cfg, ds, d["split"])
    k = d["retrieve_k"]

    # ------------------------------------------------------------ retrievers
    print("Indexing...")
    retrievers = {name: build_retriever(spec, docs) for name, spec in cfg["retrievers"].items()}
    model_info = {n: r.encoder.info() for n, r in retrievers.items() if isinstance(r, DenseRetriever)}
    (out / "models.json").write_text(json.dumps(model_info, indent=2))

    # ------------------------------------------------------------ single systems
    runs = {}
    for name, (ret, cond) in cfg["systems"].items():
        t0 = time.time()
        runs[name] = retrievers[ret].search(queries[cond], k=k)
        print(f"  {name:<18} {time.time() - t0:5.1f}s")

    # ------------------------------------------------------------ fusion: tune alpha on train
    f = cfg["fusion"]
    tune_qrels = ds.qrels(f["tune_split"], "evidence")
    tune_q = {c.claim_id: c.text for c in ds.get_claims(f["tune_split"]) if c.claim_id in tune_qrels}
    lex_r, dense_r = (retrievers[n] for n in f["tune_retrievers"])
    tr_lex, tr_dense = lex_r.search(tune_q, k=k), dense_r.search(tune_q, k=k)
    alpha_rows = []
    for alpha in f["alpha_grid"]:
        m = aggregate(per_query_metrics(weighted_fusion(tr_lex, tr_dense, alpha, k=k), tune_qrels))
        alpha_rows.append({"alpha": alpha, **m})
    rrf_train = aggregate(per_query_metrics(rrf([tr_lex, tr_dense], f["rrf_k"], k=k), tune_qrels))
    alpha_df = pd.DataFrame(alpha_rows)
    alpha_df.to_csv(out / "fusion_alpha_train.csv", index=False)
    best_alpha = float(alpha_df.loc[alpha_df["ndcg@10"].idxmax(), "alpha"])
    print(f"Fusion on train ({len(tune_q)} claims): best alpha={best_alpha} "
          f"(nDCG@10={alpha_df['ndcg@10'].max():.3f}); RRF nDCG@10={rrf_train['ndcg@10']:.3f}")

    for name, h in cfg["hybrids"].items():
        parts = [runs[s] for s in h["systems"]]
        if h["method"] == "rrf":
            runs[name] = rrf(parts, f["rrf_k"], k=k)
        else:
            runs[name] = weighted_fusion(*parts, alpha=best_alpha, k=k)

    # Post-hoc sensitivity of weighted fusion on DEV (analysis only, NOT used for selection).
    dev_qrels = ds.qrels(d["split"], "evidence")
    sens = []
    for name, h in cfg["hybrids"].items():
        if h["method"] != "weighted":
            continue
        for alpha in f["alpha_grid"]:
            fused = weighted_fusion(*(runs[s] for s in h["systems"]), alpha=alpha, k=k)
            sens.append({"hybrid": name, "alpha": alpha, **aggregate(per_query_metrics(fused, dev_qrels))})
    pd.DataFrame(sens).to_csv(out / "fusion_alpha_dev_posthoc.csv", index=False)

    # ------------------------------------------------------------ evaluation
    rows, per_query = [], {}
    for name, run in runs.items():
        save_run(run, out / "runs" / f"{name}_{d['split']}.trec", tag=name)
        for proto in d["protocols"]:
            pq = per_query_metrics(run, ds.qrels(d["split"], proto))
            pq.to_csv(out / "per_query" / f"{name}_{proto}.csv")
            per_query[(name, proto)] = pq
            rows.append(summary_row(pq, system=name, protocol=proto))
    summary = pd.DataFrame(rows)
    summary.to_csv(out / "summary.csv", index=False)

    c = cfg["comparisons"]
    main_pq = {name: per_query[(name, "evidence")] for name in runs}
    tests = paired_comparisons(main_pq, [tuple(p) for p in c["pairs"]], c["metrics"])
    tests.to_csv(out / "paired_tests.csv", index=False)
    (out / "fusion.json").write_text(json.dumps(
        {"best_alpha_train": best_alpha, "rrf_k": f["rrf_k"], "rrf_train": rrf_train}, indent=2))

    pd.set_option("display.width", 220)
    for proto in d["protocols"]:
        print(f"\nResults on {d['split']} ({proto} protocol):")
        s = summary[summary["protocol"] == proto].sort_values("ndcg@10", ascending=False)
        print(s[["system", "n_queries", *REPORT_METRICS]].to_string(index=False, float_format="%.3f"))
    print("\nPaired bootstrap (evidence protocol), A - B:")
    print(tests.to_string(index=False, float_format="%.3f"))


if __name__ == "__main__":
    main()
