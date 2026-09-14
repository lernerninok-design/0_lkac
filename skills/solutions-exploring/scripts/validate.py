"""Closing gate: structural check for this skill's produced artifacts.

This is a minimal generic check. Each skill can extend it as its
Outputs get more specific. Emits VALIDATE: OK (exit 0) or FAIL (exit 1).

Usage:
    python scripts/validate.py [--feature <folder>]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = SKILL_ROOT.parent.parent


def check_self() -> list[str]:
    """Verify the skill folder itself is well-formed."""
    failures: list[str] = []
    required = [
        "SKILL.md",
        "scripts/preflight.py",
        "scripts/validate.py",
        "knowledge/README.md",
        "knowledge/knowledge_base.md",
        "memory/README.md",
        "memory/error_log.md",
        "assets/README.md",
        "additional/README.md",
    ]
    for rel in required:
        if not (SKILL_ROOT / rel).is_file():
            failures.append(f"missing file: {rel}")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--feature", default=None,
                        help="Feature folder produced by this skill.")
    _ = parser.parse_args()

    failures = check_self()
    if failures:
        print("VALIDATE: FAIL", file=sys.stderr)
        for f in failures:
            print(f"  - {f}", file=sys.stderr)
        return 1

    print("VALIDATE: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
