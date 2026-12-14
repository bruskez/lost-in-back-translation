"""Download the official SciFact release and check file integrity.

Usage:
    python main.py download --out data/scifact

The SHA-256 hashes below are those of the official release files
(release/latest/data.tar.gz, verified on 2026-12-09: 5,183 abstracts,
809 / 300 / 300 claims). They are also the files used for every result in this
repository; a mismatch must be investigated before comparing results.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import shutil
import tarfile
import urllib.request
from pathlib import Path

URL = "https://scifact.s3-us-west-2.amazonaws.com/release/latest/data.tar.gz"

EXPECTED_SHA256 = {
    "corpus.jsonl": "b8d6c89624cb2ed74dee8938effc4f5d8bd2086887880af8110d64be4ceade62",
    "claims_train.jsonl": "f4c8fa82d8bd0653a9cc8d61a6ea48c25eacea64e90af5dbf390ebb1b74372f0",
    "claims_dev.jsonl": "86f0435d08fdb65d1aa41d1472684f57e6e71930626497bdf4d7a9ec1a632217",
    "claims_test.jsonl": "558930d75215c73f84a28fe538307d6d397c9de1ec7239514cf45f80d75d2ca3",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify(out: Path) -> bool:
    ok = True
    for name, expected in EXPECTED_SHA256.items():
        path = out / name
        if not path.exists():
            print(f"[missing]  {name}")
            ok = False
            continue
        actual = sha256(path)
        status = "ok" if actual == expected else "MISMATCH"
        ok &= actual == expected
        print(f"[{status:8}] {name}")
    return ok


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="main.py download", description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("data/scifact"))
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args(argv)
    args.out.mkdir(parents=True, exist_ok=True)

    if not args.verify_only:
        print(f"Downloading {URL}")
        with urllib.request.urlopen(URL) as resp:
            buf = io.BytesIO(resp.read())
        with tarfile.open(fileobj=buf, mode="r:gz") as tar:
            for member in tar.getmembers():
                name = Path(member.name).name
                if name in EXPECTED_SHA256 and member.isfile():
                    with tar.extractfile(member) as src, open(args.out / name, "wb") as dst:
                        shutil.copyfileobj(src, dst)

    if not verify(args.out):
        raise SystemExit("Integrity check failed.")
    print("All files verified.")


if __name__ == "__main__":
    main()
