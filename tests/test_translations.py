import csv

import pytest

from xfc.data.scifact import Claim
from xfc.data.translations import (
    REQUIRED_COLUMNS,
    check_against_dataset,
    load_column,
    load_translations,
    save_column,
)
from xfc.translation import Translator


def _write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=REQUIRED_COLUMNS)
        w.writeheader()
        w.writerows(rows)


ROWS = [
    {"claim_id": "1", "label": "SUPPORT", "claim_en": "Statins decrease blood cholesterol.",
     "claim_it_draft": "Le statine riducono il colesterolo nel sangue.",
     "claim_it": "Le statine abbassano il colesterolo nel sangue.", "note": ""},
    {"claim_id": "2", "label": "NEI", "claim_en": "Obesity decreases life quality.",
     "claim_it_draft": "L'obesità peggiora la qualità della vita.",
     "claim_it": "L'obesità peggiora la qualità della vita.", "note": ""},
]


def test_load_and_post_edit_flags(tmp_path):
    p = tmp_path / "t.csv"
    _write(p, ROWS)
    tr = load_translations(p)
    assert tr["1"].post_edited and not tr["2"].post_edited
    assert 0 < tr["1"].edit_similarity < 1
    assert tr["2"].edit_similarity == 1


def test_check_against_dataset(tmp_path):
    p = tmp_path / "t.csv"
    _write(p, ROWS)
    tr = load_translations(p)
    claims = [Claim("1", "Statins decrease blood cholesterol."), Claim("2", "Obesity decreases life quality.")]
    check_against_dataset(tr, claims)
    with pytest.raises(ValueError):
        check_against_dataset(tr, [Claim("1", "Statins decrease blood cholesterol.")])
    with pytest.raises(ValueError):
        check_against_dataset(tr, [Claim("1", "changed"), Claim("2", "Obesity decreases life quality.")])


def test_empty_italian_is_rejected(tmp_path):
    p = tmp_path / "t.csv"
    _write(p, [{**ROWS[0], "claim_it": " "}])
    with pytest.raises(ValueError):
        load_translations(p)


class Upper(Translator):
    name = "upper"

    def translate(self, texts):
        return [t.upper() for t in texts]


def test_translator_interface_and_column_roundtrip(tmp_path):
    out = Upper().translate(["a", "b"])
    assert out == ["A", "B"]
    p = tmp_path / "mt.csv"
    save_column(p, {"1": "X", "2": "Y"}, "claim_en_mt", extra={"1": {"claim_it": "x"}})
    assert load_column(p, "claim_en_mt") == {"1": "X", "2": "Y"}
    assert load_column(p, "claim_it") == {"1": "x", "2": ""}
