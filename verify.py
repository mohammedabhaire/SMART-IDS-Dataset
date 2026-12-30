#!/usr/bin/env python3
"""Check this dataset: the content of every data file, its rows and its classes. Needs Python 3.9 or newer, nothing else.

    python3 verify.py
"""
import csv
import gzip
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> int:
    expected = json.loads((ROOT / "metadata/checksums.json").read_text(encoding="utf-8"))["files"]
    manifest = json.loads((ROOT / "metadata/dataset_manifest.json").read_text(encoding="utf-8"))
    problems, total, classes = [], 0, Counter()
    for name, want in expected.items():
        path = ROOT / name
        if not path.is_file():
            problems.append(f"{name} is missing")
            continue
        opened = gzip.open if name.endswith(".gz") else open
        digest = hashlib.sha256()
        with opened(path, "rb") as f:
            for block in iter(lambda: f.read(1 << 20), b""):
                digest.update(block)
        if digest.hexdigest() != want["sha256"]:                     # of the CSV itself, not of the .gz
            problems.append(f"{name}: the content is not the published one")
            continue
        rows, found = 0, Counter()
        with opened(path, "rt", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                rows += 1
                if "BinaryLabel" in row and "Split" in row and name.split("/")[-1].split(".")[0] in ("train", "val", "test"):
                    found[row["Label"]] += 1
        if rows != want["rows"]:
            problems.append(f"{name}: {rows:,} rows, expected {want['rows']:,}")
        if found:
            total += rows
            classes += found
        print(f"  OK  {name:<28} {rows:>9,} rows")
    real = {k: v for k, v in manifest["labels"].items() if k not in ("EXCLUDED_ARTIFACT", "UNCERTAIN")}
    if not problems and (total != manifest["included_rows"] or dict(classes) != real):
        problems.append("the classes of train, val and test do not add up to the manifest")
    for p in problems:
        print(f"  PROBLEM  {p}")
    if not problems:
        print(f"  {total:,} flows in train, val and test, {len(classes)} classes")
    print(f"  VERDICT: {'DATASET OK' if not problems else 'PROBLEMS FOUND'}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
