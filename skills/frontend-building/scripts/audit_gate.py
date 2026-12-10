"""Require an audit of the exact HTML and resolve major findings by user choice."""

from __future__ import annotations

import argparse
import hashlib
import re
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
    page = Path(args.page)
    if page.is_absolute() or ".." in page.parts:
        print("AUDIT-GATE: BLOCKED — page path must stay inside the project", file=sys.stderr)
        return 1
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}_[a-z0-9-]+", args.feature):
        print("AUDIT-GATE: BLOCKED — invalid feature folder", file=sys.stderr)
        return 1

    candidate = root / page
    auditor = root / "skills" / "frontend-auditing" / "SKILL.md"
    report = root / "features" / "experiments" / args.feature / "reviews" / "frontend-audit.md"
    decision = report.with_name("frontend-audit-decision.md")
    reasons: list[str] = []
    if not auditor.is_file():
        reasons.append("frontend-auditing skill is missing")
    if not candidate.is_file():
        reasons.append("candidate HTML is missing")
    if not report.is_file():
        reasons.append("frontend-audit.md is missing")
    if not reasons:
        validator = root / "skills" / "frontend-auditing" / "scripts" / "validate.py"
        if not validator.is_file():
            reasons.append("frontend-auditing validator is missing")
        else:
            checked = subprocess.run(
                [sys.executable, str(validator), "--root", str(root),
                 "--feature", args.feature, "--page", args.page],
                capture_output=True, text=True, check=False,
            )
            if checked.returncode:
                reasons.append("auditor validation failed: " + checked.stderr.strip().replace("\n", " | "))
    if not reasons:
        text = report.read_text(encoding="utf-8")
        digest = hashlib.sha256(candidate.read_bytes()).hexdigest()
        if re.search(r"(?m)^Audit: PASS\s*$", text):
            outcome = "PASS"
        elif re.search(r"(?m)^Audit: ISSUES\s*$", text):
            outcome = "ACCEPTED"
            if not decision.is_file():
                reasons.append("major findings need an explicit user decision")
            else:
                choice = decision.read_text(encoding="utf-8")
                if not re.search(r"(?m)^Decision: accept-as-is\s*$", choice):
                    reasons.append("major findings have not been accepted by the user")
                if not re.search(rf"(?m)^Reviewed SHA-256: {digest}\s*$", choice):
                    reasons.append("user decision does not match the current candidate")
                if not re.search(r"(?m)^User instruction: \S.+$", choice):
                    reasons.append("user decision must cite their explicit instruction")
        else:
            reasons.append("audit verdict is missing")

    if reasons:
        print("AUDIT-GATE: BLOCKED", file=sys.stderr)
        for reason in reasons:
            print(f"- {reason}", file=sys.stderr)
        return 1
    print(f"AUDIT-GATE: {outcome}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
