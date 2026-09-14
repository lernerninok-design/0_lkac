"""Read a file, count non-empty lines, decide FULL/RAG mode.

Usage:
    python core/tools/read_file.py <path> [--threshold 50]

Prints a JSON envelope:
    {"path": ..., "non_empty_lines": N, "mode": "FULL"|"RAG", "content": ...}

In RAG mode `content` contains only the first 20 lines as a table of
contents; the rest must be retrieved via rag_search.py.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

RAG_THRESHOLD = 50
HEAD_LINES_IN_RAG_MODE = 20


def count_non_empty_lines(text: str) -> int:
    return sum(1 for line in text.splitlines() if line.strip())


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    parser.add_argument("--threshold", type=int, default=RAG_THRESHOLD)
    args = parser.parse_args()

    if not args.path.is_file():
        print(json.dumps({"error": f"not a file: {args.path}"}), file=sys.stderr)
        return 1

    text = args.path.read_text(encoding="utf-8")
    n = count_non_empty_lines(text)
    if n < args.threshold:
        payload = {
            "path": str(args.path),
            "non_empty_lines": n,
            "mode": "FULL",
            "content": text,
        }
    else:
        head = "\n".join(text.splitlines()[:HEAD_LINES_IN_RAG_MODE])
        payload = {
            "path": str(args.path),
            "non_empty_lines": n,
            "mode": "RAG",
            "content": head,
            "note": "Use rag_search.py to retrieve the rest.",
        }
    print(json.dumps(payload, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
