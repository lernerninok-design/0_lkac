"""Search a substring in knowledge/ (and optionally in a skill's local knowledge/).

Usage:
    python core/tools/search_knowledge.py "query"
    python core/tools/search_knowledge.py "query" --skill skill-scaffolding

Returns matching lines with file paths and line numbers.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def search_dir(base: Path, query: str) -> list[tuple[Path, int, str]]:
    hits: list[tuple[Path, int, str]] = []
    if not base.is_dir():
        return hits
    for path in base.rglob("*.md"):
        try:
            for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if query.lower() in line.lower():
                    hits.append((path, i, line.strip()))
        except OSError:
            continue
    return hits


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("query")
    parser.add_argument("--skill", type=str, default=None)
    args = parser.parse_args()

    bases = [ROOT / "knowledge"]
    if args.skill:
        bases.append(ROOT / "skills" / args.skill / "knowledge")

    total = 0
    for base in bases:
        for path, line_no, line in search_dir(base, args.query):
            rel = path.relative_to(ROOT)
            print(f"{rel}:{line_no}: {line}")
            total += 1
    if total == 0:
        print("(no matches)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
