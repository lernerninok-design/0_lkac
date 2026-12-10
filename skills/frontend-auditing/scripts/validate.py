"""Validate the auditor skill or an audit report for the exact candidate HTML."""

from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
ROOT = SKILL.parents[1]
REQUIRED = (
    "SKILL.md",
    "scripts/preflight.py",
    "scripts/validate.py",
    "knowledge/README.md",
    "knowledge/knowledge_base.md",
    "memory/README.md",
    "memory/error_log.md",
    "assets/README.md",
    "additional/README.md",
    "additional/audit-checklist.md",
    "additional/report-template.md",
)
SECTIONS = (
    "## Scope and evidence",
    "## Major findings",
    "## Minor notes",
    "## Recommendation",
)


def report_section(text: str, title: str) -> str:
    match = re.search(rf"(?ms)^{re.escape(title)}\s*\n(.*?)(?=^## |\Z)", text)
    return match.group(1).strip() if match else ""


def validate_feature(root: Path, feature: str, page: str) -> list[str]:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}_[a-z0-9-]+", feature):
        return ["invalid feature folder"]
    relative = Path(page)
    if relative.is_absolute() or ".." in relative.parts:
        return ["page path must stay inside the project"]
    candidate = root / relative
    base = root / "features" / "experiments" / feature
    snapshot = base / "prototype" / "index.html"
    report = base / "reviews" / "frontend-audit.md"
    build_report = base / "reviews" / "frontend-build.md"
    missing = [str(p.relative_to(root)) for p in (candidate, snapshot, report, build_report) if not p.is_file()]
    if missing:
        return [f"missing: {p}" for p in missing]
    failures: list[str] = []
    built = candidate.read_bytes()
    if not built or built != snapshot.read_bytes():
        failures.append("candidate and dated snapshot must be nonempty and byte-identical")
    digest = hashlib.sha256(built).hexdigest()
    build_text = build_report.read_text(encoding="utf-8")
    if f"Built SHA-256: {digest}" not in build_text:
        edit_report = base / "reviews" / "ux-edit.md"
        editor_validator = root / "skills/ux-editing/scripts/validate.py"
        if not edit_report.is_file() or not editor_validator.is_file():
            failures.append("builder report does not match the current candidate")
        else:
            checked = subprocess.run(
                [sys.executable, str(editor_validator), "--root", str(root),
                 "--feature", feature, "--page", page],
                capture_output=True, text=True, check=False,
            )
            edit_text = edit_report.read_text(encoding="utf-8")
            source_hash = re.search(r"(?m)^Source SHA-256: ([0-9a-f]{64})\s*$", edit_text)
            if (checked.returncode or not source_hash or
                    f"Built SHA-256: {source_hash.group(1)}" not in build_text):
                failures.append("editorial handoff does not link the builder output to the current candidate")
    text = report.read_text(encoding="utf-8")
    if not re.search(r"(?m)^Auditor: frontend-auditing\s*$", text):
        failures.append("report must identify frontend-auditing")
    verdict = re.search(r"(?m)^Audit: (PASS|ISSUES)\s*$", text)
    if not verdict:
        failures.append("report must state Audit: PASS or Audit: ISSUES")
    if not re.search(rf"(?m)^Reviewed SHA-256: {digest}\s*$", text):
        failures.append("report does not match the current candidate SHA-256")
    for section in SECTIONS:
        if section not in text:
            failures.append(f"missing report section: {section}")
    major = report_section(text, "## Major findings")
    if verdict:
        if verdict.group(1) == "PASS" and major != "None":
            failures.append("PASS requires 'None' in Major findings")
        if verdict.group(1) == "ISSUES" and (not major or major == "None"):
            failures.append("ISSUES requires at least one major finding")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--feature")
    parser.add_argument("--page", help="Exact HTML path relative to the project root.")
    parser.add_argument("--check-skill", action="store_true",
                        help="Check skill files only, never the page.")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    if args.check_skill:
        if args.feature is not None or args.page is not None:
            parser.error("--check-skill cannot be combined with --feature or --page")
        print("Scope: frontend-auditing skill files only; no page checked", flush=True)
    else:
        if not (args.feature and args.feature.strip() and args.page and args.page.strip()):
            parser.error("page validation requires both --feature and --page; use --check-skill for skill files only")
        print(f"Scope: frontend-auditing; feature={args.feature}; page={args.page}", flush=True)
    failures = [f"missing skill file: {p}" for p in REQUIRED if not (SKILL / p).is_file()]
    if not args.check_skill:
        failures.extend(validate_feature(args.root.resolve(), args.feature, args.page))
    if failures:
        print("CHECK-SKILL: FAIL" if args.check_skill else "VALIDATE: FAIL", file=sys.stderr)
        for failure in failures:
            print(f"- {failure}", file=sys.stderr)
        return 1
    print("CHECK-SKILL: OK" if args.check_skill else "VALIDATE: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
