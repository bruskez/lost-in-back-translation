"""Summary of the Italian claims: how much post-editing changed the draft, and
how many claims contain the properties we will stratify on later
(numbers, acronyms, negation).

Usage:
    python main.py translation-report
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from xfc.data import SciFactDataset
from xfc.data.translations import check_against_dataset, load_translations

NEGATION_IT = re.compile(r"\b(non|nessun[oa]?|né|senza|mai|alcun[oa]?)\b", re.IGNORECASE)
NUMBER = re.compile(r"\d")
ACRONYM = re.compile(r"\b[A-Za-z]*[A-Z][A-Z0-9]+[A-Za-z0-9]*\b")


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="main.py translation-report")
    p.add_argument("--data", type=Path, default=Path("data/scifact"))
    p.add_argument("--translations", type=Path, default=Path("translations/claims_dev_it.csv"))
    args = p.parse_args(argv)

    ds = SciFactDataset.from_dir(args.data)
    tr = load_translations(args.translations)
    check_against_dataset(tr, ds.get_claims("dev"))

    rows = list(tr.values())
    edited = [t for t in rows if t.post_edited]
    print(f"Claims: {len(rows)}")
    print(f"Post-edited: {len(edited)} ({len(edited) / len(rows):.0%})")
    if edited:
        sims = sorted(t.edit_similarity for t in edited)
        print(f"  median similarity draft vs final (edited only): {sims[len(sims) // 2]:.2f}")
    print(f"With notes: {sum(bool(t.note) for t in rows)}")
    print(f"Containing digits:   {sum(bool(NUMBER.search(t.claim_it)) for t in rows)}")
    print(f"Containing acronyms: {sum(bool(ACRONYM.search(t.claim_it)) for t in rows)}")
    print(f"Containing negation: {sum(bool(NEGATION_IT.search(t.claim_it)) for t in rows)}")


if __name__ == "__main__":
    main()
