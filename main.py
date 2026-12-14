"""Command-line entry point: one sub-command per step of the study.

Usage::

    python main.py <command> [options]      # python main.py <command> -h for the options

Steps, in order:

    download            SciFact official release, checked with SHA-256         -> data/scifact/
    stats               dataset statistics                                       -> results/dataset_stats.json
    bm25                BM25 on the English claims, tuned on train (upper bound) -> results/bm25_en/
    translation-report  checks the post-edited Italian claims                    (translations/claims_dev_it.csv)
    translate           Italian -> English back-translation with OPUS-MT         -> translations/
    retrieval           all retrievers on en / it / it2en claims (RQ1)           -> results/retrieval/
    verification        NLI verdicts with gold / retrieved / no evidence (RQ2)   -> results/verification/
    analysis            claim properties, regressions, manual causes (RQ3)       -> results/analysis/
    figures             figures of the report                                    -> paper/figures/
"""

from __future__ import annotations

import importlib
import sys

COMMANDS = {
    "download": "download",
    "stats": "dataset_stats",
    "bm25": "bm25_en",
    "translation-report": "translation_report",
    "translate": "translate",
    "retrieval": "retrieval",
    "verification": "verification",
    "analysis": "analysis",
    "figures": "figures",
}


def main(argv: list[str] | None = None) -> None:
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] in ("-h", "--help") or argv[0] not in COMMANDS:
        print(__doc__)
        if argv and argv[0] not in ("-h", "--help"):
            sys.exit(f"unknown command: {argv[0]}")
        return
    # Imported only when needed: retrieval and verification load torch, the other steps do not.
    module = importlib.import_module(f"xfc.experiments.{COMMANDS[argv[0]]}")
    module.main(argv[1:])


if __name__ == "__main__":
    main()
