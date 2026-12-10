"""Require a current UX edit report and a current final frontend audit."""

from __future__ import annotations

import argparse
import subprocess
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
    common = ["--root", str(root), "--feature", args.feature, "--page", args.page]
    for label, script in (
        ("editor", root / "skills/ux-editing/scripts/validate.py"),
        ("frontend audit", root / "skills/frontend-building/scripts/audit_gate.py"),
    ):
        if not script.is_file():
            print(f"EDITOR-GATE: BLOCKED — {label} gate is missing", file=sys.stderr)
            return 1
        checked = subprocess.run(
            [sys.executable, str(script), *common], capture_output=True,
            text=True, check=False,
        )
        if checked.returncode:
            print(f"EDITOR-GATE: BLOCKED — {label} validation failed", file=sys.stderr)
            print(checked.stderr.strip(), file=sys.stderr)
            return 1
        if label == "frontend audit":
            outcome = "ACCEPTED" if "AUDIT-GATE: ACCEPTED" in checked.stdout else "PASS"
    print(f"EDITOR-GATE: {outcome}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
