"""Phase 3: verify the dev claims with an NLI model given gold, retrieved or no evidence.

1. Build the evidence of every condition (gold abstracts, top-k of a phase-2 run, none).
2. Score all claim-abstract pairs with the NLI model (cached in .cache/nli/).
3. Aggregate to one verdict per claim; macro-F1 / accuracy with bootstrap CIs.
4. Paired comparisons between conditions (CI of the difference + exact McNemar).
5. Error decomposition of each pipeline against its oracle (retrieval vs verification).

Usage:
    python main.py verification --config configs/verification.toml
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
from xfc.evaluation.classification import classification_summary, confusion, paired_classification
from xfc.retrieval import load_run
from xfc.verification import (
    CachedScorer,
    NLIConfig,
    NLIModel,
    Verifier,
    decompose,
    decomposition_table,
    gold_evidence,
    no_evidence,
    retrieved_evidence,
)


def claim_texts(cfg: dict, ds: SciFactDataset, split: str) -> dict[str, dict[str, str]]:
    texts = {"en": {c.claim_id: c.text for c in ds.get_claims(split)}}
    for name, q in cfg["queries"].items():
        if q["column"] in ("claim_it", "claim_it_draft"):
            texts[name] = {cid: getattr(t, q["column"]) for cid, t in load_translations(q["file"]).items()}
        else:
            texts[name] = load_column(q["file"], q["column"])
    return texts


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="main.py verification")
    parser.add_argument("--config", type=Path, default=Path("configs/verification.toml"))
    args = parser.parse_args(argv)
    cfg = tomllib.loads(args.config.read_text(encoding="utf-8"))
    d, ev = cfg["data"], cfg["evidence"]
    out = Path(cfg["output"]["dir"])
    (out / "per_claim").mkdir(parents=True, exist_ok=True)

    ds = SciFactDataset.from_dir(d["dir"])
    claims = ds.get_claims(d["split"])
    ids = [c.claim_id for c in claims]
    labels = {c.claim_id: c.label for c in claims}
    gold_docs = {c.claim_id: c.evidence_doc_ids for c in claims}
    texts = claim_texts(cfg, ds, d["split"])
    gold = gold_evidence(claims)

    scorers, info = {}, {}
    preds: dict[str, pd.DataFrame] = {}
    retrieved: dict[str, dict[str, list[str]]] = {}
    rows = []
    for name, (ver, cond, source) in cfg["conditions"].items():
        if ver not in scorers:
            model = NLIModel(NLIConfig(**cfg["verifiers"][ver]))
            scorers[ver] = CachedScorer(model)
            info[ver] = model.info()
        verifier = Verifier(scorers[ver], ds.corpus)
        ks = [None] if source in ("gold", "none") else ev["k"]
        for k in ks:
            if source == "gold":
                evidence = gold
            elif source == "none":
                evidence = no_evidence(ids)
            else:
                evidence = retrieved_evidence(load_run(Path(d["runs_dir"]) / f"{source}_{d['split']}.trec"), k, ids)
            key = name if k in (None, ev["main_k"]) else f"{name}@k{k}"
            t0 = time.time()
            print(f"{key}: {sum(len(v) or 1 for v in evidence.values())} pairs")
            pred = verifier.verify({cid: texts[cond][cid] for cid in ids}, evidence, show_progress=True)
            pred.insert(0, "label", [labels[c] for c in pred.index])
            pred.to_csv(out / "per_claim" / f"{key}.csv")
            preds[key] = pred
            retrieved[key] = evidence
            s = classification_summary(pred["label"], pred["pred"])
            rows.append({"condition": key, "verifier": ver, "claim": cond, "evidence": source,
                         "k": k if k is not None else "", **s})
            print(f"  macro-F1 {s['macro_f1']:.3f} {s['macro_f1_ci']}  acc {s['accuracy']:.3f}  ({time.time() - t0:.0f}s)")

    summary = pd.DataFrame(rows)
    summary.to_csv(out / "summary.csv", index=False)
    (out / "models.json").write_text(json.dumps(info, indent=2))

    # Confusion matrices of the main conditions (main k).
    with open(out / "confusion.txt", "w", encoding="utf-8") as f:
        for name in cfg["conditions"]:
            f.write(f"== {name}\n{confusion(preds[name]['label'], preds[name]['pred']).to_string()}\n\n")

    # Paired comparisons.
    comp = []
    for a, b in cfg["comparisons"]["pairs"]:
        pa, pb = preds[a], preds[b].loc[preds[a].index]
        comp.append({"A": a, "B": b, "A_macro_f1": summary.set_index("condition").loc[a, "macro_f1"],
                     "B_macro_f1": summary.set_index("condition").loc[b, "macro_f1"],
                     **paired_classification(pa["label"], pa["pred"], pb["pred"])})
    comp = pd.DataFrame(comp)
    comp.to_csv(out / "paired_tests.csv", index=False)

    # Error decomposition: each pipeline against its oracle (same verifier and claim text).
    per_claim = {}
    for pipe, oracle in cfg["oracles"].items():
        for key in [k for k in preds if k == pipe or k.startswith(pipe + "@")]:
            dec = decompose(labels, preds[key]["pred"].to_dict(), preds[oracle]["pred"].to_dict(),
                            retrieved[key], gold_docs)
            dec.to_csv(out / "per_claim" / f"decomposition_{key}.csv")
            per_claim[key] = dec
    table = decomposition_table(per_claim)
    table.to_csv(out / "error_decomposition.csv")

    pd.set_option("display.width", 220)
    cols = ["condition", "macro_f1", "macro_f1_ci", "accuracy", "f1_support", "f1_nei", "f1_contradict"]
    print("\nVerdicts on dev (300 claims):")
    print(summary[cols].to_string(index=False, float_format="%.3f"))
    print("\nPaired comparisons (A - B):")
    print(comp.to_string(index=False, float_format="%.3f"))
    print("\nError decomposition (claims):")
    print(table.to_string())


if __name__ == "__main__":
    main()
