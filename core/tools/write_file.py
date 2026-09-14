"""Write text to a file. Creates parent directories.

Usage:
    python core/tools/write_file.py <path> --content "..."
    python core/tools/write_file.py <path> --stdin
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    parser.add_argument("--content", type=str, default=None)
    parser.add_argument("--stdin", action="store_true")
    parser.add_argument("--append", action="store_true")
    args = parser.parse_args()

    if args.content is None and not args.stdin:
        print("either --content or --stdin is required", file=sys.stderr)
        return 2

    text = args.content if args.content is not None else sys.stdin.read()
    args.path.parent.mkdir(parents=True, exist_ok=True)
    mode = "a" if args.append else "w"
    with args.path.open(mode, encoding="utf-8") as f:
        f.write(text)
    print(f"OK {args.path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
