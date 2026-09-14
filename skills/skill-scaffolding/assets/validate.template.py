"""Closing gate template for a domain skill. Copy and adapt.

Usage: python scripts/validate.py --artifact output/<folder>/<file>.md
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Workflow steps checklist: (id, human-readable label)
STEPS = [
    ("step_0", "preflight.py ran and returned PREFLIGHT: OK"),
    ("step_1", "<...>"),
    # ... rest of the skill's steps
]

# Mandatory artifact sections
REQUIRED_SECTIONS = [
    # "## Goal",
    # "## Users",
]

# Markers that must not appear in a completed artifact
FORBIDDEN_MARKERS = ("Partial", "Missing", "TODO", "<...>")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact", type=Path, required=True)
    args = parser.parse_args()

    failures: list[str] = []
    if not args.artifact.is_file():
        failures.append(f"artifact not found: {args.artifact}")
    else:
        text = args.artifact.read_text(encoding="utf-8")
        for section in REQUIRED_SECTIONS:
            if section not in text:
                failures.append(f"missing section: {section}")
        for marker in FORBIDDEN_MARKERS:
            if marker in text:
                failures.append(f"artifact contains unclosed marker: {marker}")

    if failures:
        print("VALIDATE: FAIL", file=sys.stderr)
        for f in failures:
            print(f"  - {f}", file=sys.stderr)
        print("\nResult is not shown to the user. Fix and rerun.",
              file=sys.stderr)
        return 1

    print("VALIDATE: OK")
    print("Checklist passed:")
    for _, label in STEPS:
        print(f"  [x] {label}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
