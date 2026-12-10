"""Record the specific HTML being edited without launching a frontend audit."""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--feature", required=True)
    parser.add_argument("--page", required=True, help="Exact HTML path relative to the project root.")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    root = args.root.resolve()
    page = Path(args.page)
    if (not re.fullmatch(r"\d{4}-\d{2}-\d{2}_[a-z0-9-]+", args.feature)
            or page.is_absolute() or ".." in page.parts
            or not page.is_relative_to("features/main")
            or page.suffix.lower() != ".html"):
        print("EDITOR-START: BLOCKED — invalid feature or product HTML path", file=sys.stderr)
        return 1
    candidate = root / page
    base = root / "features" / "experiments" / args.feature
    snapshot = base / "prototype/index.html"
    reviews = base / "reviews"
    source = reviews / "ux-edit-input.sha256"
    if (candidate.resolve() != candidate or snapshot.resolve() != snapshot
            or source.resolve() != source):
        print("EDITOR-START: BLOCKED — page, snapshot and record must stay in the task", file=sys.stderr)
        return 1
    if not candidate.is_file() or not snapshot.is_file() or not reviews.is_dir():
        print("EDITOR-START: BLOCKED — page, snapshot or reviews folder is missing", file=sys.stderr)
        return 1
    built = candidate.read_bytes()
    if not built or built != snapshot.read_bytes():
        print("EDITOR-START: BLOCKED — the selected page does not match its snapshot", file=sys.stderr)
        return 1
    digest = hashlib.sha256(built).hexdigest()
    source.write_text(f"{digest}  {page.as_posix()}\n", encoding="utf-8")
    print(f"Source SHA-256: {digest}")
    print("EDITOR-START: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
