"""Italian versions of the SciFact claims and their back-translations.

File format (CSV, UTF-8), one row per claim:

* ``claim_id``       SciFact claim id
* ``label``          SUPPORT / CONTRADICT / NEI (copied for convenience)
* ``claim_en``       original English claim
* ``claim_it_draft`` machine translation EN -> IT (never edited by hand)
* ``claim_it``       post-edited Italian claim (starts equal to the draft)
* ``note``           translator notes (source typos, translated acronyms, ...)

Keeping the draft next to the post-edited text lets us measure how much the
human editing changed (and, if needed, run experiments on both versions).
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from difflib import SequenceMatcher
from pathlib import Path

REQUIRED_COLUMNS = ("claim_id", "label", "claim_en", "claim_it_draft", "claim_it", "note")


@dataclass(frozen=True)
class TranslatedClaim:
    """A dev claim in English with its Italian draft (LLM) and post-edited version."""
    claim_id: str
    label: str
    claim_en: str
    claim_it_draft: str
    claim_it: str
    note: str = ""

    @property
    def post_edited(self) -> bool:
        """True if the post-edited Italian claim differs from the draft."""
        return self.claim_it.strip() != self.claim_it_draft.strip()

    @property
    def edit_similarity(self) -> float:
        """Character-level similarity between draft and post-edited text (1 = unchanged)."""
        return SequenceMatcher(None, self.claim_it_draft, self.claim_it).ratio()


def load_translations(path: str | Path) -> dict[str, TranslatedClaim]:
    """Read the Italian claims file and check that the required columns are present."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = set(REQUIRED_COLUMNS) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{path}: missing columns {sorted(missing)}")
        out: dict[str, TranslatedClaim] = {}
        for row in reader:
            tc = TranslatedClaim(**{k: (row[k] or "").strip() for k in REQUIRED_COLUMNS})
            if not tc.claim_it:
                raise ValueError(f"{path}: empty Italian text for claim {tc.claim_id}")
            if tc.claim_id in out:
                raise ValueError(f"{path}: duplicate claim id {tc.claim_id}")
            out[tc.claim_id] = tc
    return out


def check_against_dataset(translations: dict[str, TranslatedClaim], claims) -> None:
    """Fail if ids or English texts do not match the SciFact split they come from."""
    by_id = {c.claim_id: c for c in claims}
    if set(by_id) != set(translations):
        raise ValueError(
            f"Claim ids differ: missing {sorted(set(by_id) - set(translations))[:5]}, "
            f"extra {sorted(set(translations) - set(by_id))[:5]}"
        )
    for cid, tc in translations.items():
        if tc.claim_en != by_id[cid].text:
            raise ValueError(f"English text of claim {cid} differs from the dataset")


def save_column(path: str | Path, rows: dict[str, str], column: str, extra: dict[str, dict] | None = None) -> None:
    """Write a simple claim_id -> text CSV (used for machine back-translations)."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    extra = extra or {}
    extra_cols = sorted({k for v in extra.values() for k in v})
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["claim_id", column, *extra_cols])
        for cid, text in rows.items():
            w.writerow([cid, text, *[extra.get(cid, {}).get(c, "") for c in extra_cols]])


def load_column(path: str | Path, column: str) -> dict[str, str]:
    """Read one column of a translations CSV as a claim_id -> text mapping."""
    with open(path, newline="", encoding="utf-8") as f:
        return {row["claim_id"]: row[column] for row in csv.DictReader(f)}
