"""Print and save descriptive statistics of SciFact.

Usage:
    python main.py stats --data data/scifact --out results/dataset_stats.json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from xfc.data import SciFactDataset


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="main.py stats")
    parser.add_argument("--data", type=Path, default=Path("data/scifact"))
    parser.add_argument("--out", type=Path, default=Path("results/dataset_stats.json"))
    args = parser.parse_args(argv)

    ds = SciFactDataset.from_dir(args.data)
    stats = ds.stats()
    for proto in ("evidence", "beir"):
        stats[f"dev_qrels_{proto}"] = {
            "n_queries": len(ds.qrels("dev", proto)),
            "n_pairs": sum(len(v) for v in ds.qrels("dev", proto).values()),
        }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(stats, indent=2))
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
