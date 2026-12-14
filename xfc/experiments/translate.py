"""Back-translate the Italian claims into English with OPUS-MT (IT -> EN).

This produces the input of the "translate-then-retrieve" systems.
Run it AFTER post-editing (it reads the ``claim_it`` column by default).

Usage:
    pip install -e ".[mt]"
    python main.py translate
    python main.py translate --column claim_it_draft --out translations/claims_dev_draft_it2en_opus.csv

First run downloads the model (~300 MB) into the Hugging Face cache.
Takes a few minutes on a laptop CPU for 300 claims.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from xfc.data import SciFactDataset
from xfc.data.translations import check_against_dataset, load_translations, save_column
from xfc.translation import MarianTranslator


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="main.py translate")
    p.add_argument("--data", type=Path, default=Path("data/scifact"))
    p.add_argument("--split", default="dev")
    p.add_argument("--translations", type=Path, default=Path("translations/claims_dev_it.csv"))
    p.add_argument("--column", default="claim_it", choices=["claim_it", "claim_it_draft"])
    p.add_argument("--model", default="Helsinki-NLP/opus-mt-it-en")
    p.add_argument("--out", type=Path, default=Path("translations/claims_dev_it2en_opus.csv"))
    args = p.parse_args(argv)

    ds = SciFactDataset.from_dir(args.data)
    tr = load_translations(args.translations)
    check_against_dataset(tr, ds.get_claims(args.split))

    ids = list(tr)
    sources = [getattr(tr[i], args.column) for i in ids]
    n_edited = sum(t.post_edited for t in tr.values())
    print(f"{len(ids)} claims, {n_edited} post-edited; translating column '{args.column}' with {args.model}")

    translator = MarianTranslator(args.model)
    t0 = time.time()
    outputs = translator.translate(sources)
    elapsed = time.time() - t0

    save_column(args.out, dict(zip(ids, outputs)), "claim_en_mt",
                extra={i: {"claim_it": s} for i, s in zip(ids, sources)})
    meta = {
        **translator.info(),
        "source_file": str(args.translations),
        "source_column": args.column,
        "n_claims": len(ids),
        "n_post_edited": n_edited,
        "seconds": round(elapsed, 1),
    }
    args.out.with_suffix(".meta.json").write_text(json.dumps(meta, indent=2))
    print(f"Saved {args.out} ({elapsed:.0f}s)")
    for i in ids[:5]:
        print(f"  [{i}] EN  : {tr[i].claim_en}\n       IT  : {tr[i].claim_it}\n       MT  : {outputs[ids.index(i)]}")


if __name__ == "__main__":
    main()
