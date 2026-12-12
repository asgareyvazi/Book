#!/usr/bin/env python3
"""Build or verify the document-library CSV catalog using only the stdlib."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "CATALOG.csv"
EXCLUDED_FILES = {"README.md", "CLEANUP_LOG.csv", "FORMAT-PAIRS.csv", "RENAMING_LOG.csv", "CONTENT-DUPLICATE-REVIEW.csv", "CATALOG.csv"}
FORMATS = {
    ".pdf": "PDF",
    ".doc": "Word (legacy .doc)",
    ".docx": "Word (.docx)",
    ".ppt": "PowerPoint (legacy .ppt)",
    ".pptx": "PowerPoint (.pptx)",
    ".xls": "Excel (legacy .xls)",
    ".xlsx": "Excel (.xlsx)",
    ".lnk": "Windows shortcut",
    ".txt": "Plain text",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def catalog_bytes() -> tuple[bytes, int]:
    def is_document(path: Path) -> bool:
        relative = path.relative_to(ROOT)
        return (
            path.is_file()
            and ".git" not in relative.parts
            and relative.parts[0] != "tools"
            and not (len(relative.parts) == 1 and path.name in EXCLUDED_FILES)
        )

    files = sorted(
        (path for path in ROOT.rglob("*") if is_document(path)),
        key=lambda path: path.relative_to(ROOT).as_posix().casefold(),
    )
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["relative_path", "format", "subject_area", "size_bytes", "sha256"])
    for path in files:
        relative = path.relative_to(ROOT)
        parts = relative.parts
        subject = f"{parts[0]} / {parts[1]}" if parts[0] == "Drilling" and len(parts) > 2 else parts[0]
        extension = path.suffix.lower()
        writer.writerow(
            [
                relative.as_posix(),
                FORMATS.get(extension, extension or "No extension"),
                subject,
                path.stat().st_size,
                sha256(path),
            ]
        )
    return output.getvalue().encode("utf-8-sig"), len(files)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check whether CATALOG.csv matches the current library without changing it.",
    )
    args = parser.parse_args()
    generated, count = catalog_bytes()

    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_bytes() != generated:
            print("CATALOG.csv is out of date; run: python3 tools/build_catalog.py", file=sys.stderr)
            return 1
        print(f"CATALOG.csv is current ({count} documents).")
        return 0

    OUTPUT.write_bytes(generated)
    print(f"Updated CATALOG.csv ({count} documents).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
