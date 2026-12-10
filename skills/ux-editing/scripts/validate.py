"""Validate the UX editing skill and its exact-hash review artifact."""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
ROOT = SKILL.parents[1]
REQUIRED = (
    "SKILL.md", "scripts/preflight.py", "scripts/start.py",
    "scripts/validate.py", "scripts/editor_gate.py",
    "knowledge/README.md", "knowledge/knowledge_base.md",
    "memory/README.md", "memory/error_log.md",
    "assets/README.md", "additional/README.md",
    "additional/editorial-checklist.md", "additional/report-template.md",
)
SECTIONS = (
    "## Sources", "## Copy changes", "## Typography check",
    "## Open questions", "## Audit handoff",
)


def validate_feature(root: Path, feature: str, page: str) -> list[str]:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}_[a-z0-9-]+", feature):
        return ["invalid feature folder"]
    relative = Path(page)
    if relative.is_absolute() or ".." in relative.parts:
        return ["page path must stay inside the project"]
    candidate = root / relative
    base = root / "features" / "experiments" / feature
    snapshot = base / "prototype/index.html"
    reviews = base / "reviews"
    report = reviews / "ux-edit.md"
    preaudit = reviews / "frontend-audit-pre-ux.md"
    paths = (candidate, snapshot, report)
    missing = [str(p.relative_to(root)) for p in paths if not p.is_file()]
    if missing:
        return [f"missing: {p}" for p in missing]
    failures: list[str] = []
    built = candidate.read_bytes()
    if not built or built != snapshot.read_bytes():
        failures.append("candidate and dated snapshot must be nonempty and byte-identical")
    final_hash = hashlib.sha256(built).hexdigest()
    record = reviews / "ux-edit-input.sha256"
    original_hash = None
    if record.is_file():
        saved = re.fullmatch(r"([0-9a-f]{64})  (.+)", record.read_text(encoding="utf-8").rstrip("\n"))
        if saved and saved.group(2) == relative.as_posix():
            original_hash = saved.group(1)
        else:
            failures.append("UX input record is invalid or belongs to another HTML page")
    elif preaudit.is_file():
        # Older UX reviews used the preserved audit as their source record.
        source = preaudit.read_text(encoding="utf-8")
        legacy = re.search(r"(?m)^Reviewed SHA-256: ([0-9a-f]{64})\s*$", source)
        if legacy and re.search(r"(?m)^Audit: (PASS|ISSUES)\s*$", source):
            original_hash = legacy.group(1)
        else:
            failures.append("legacy UX input audit is missing its hash or verdict")
    else:
        failures.append("missing UX input record; run the editor start script on request")
    text = report.read_text(encoding="utf-8")
    if not re.search(r"(?m)^Editor: ux-editing\s*$", text):
        failures.append("report must identify ux-editing")
    if original_hash and not re.search(rf"(?m)^Source SHA-256: {original_hash}\s*$", text):
        failures.append("report does not identify the recorded UX input")
    if f"Reviewed SHA-256: {final_hash}" not in text:
        failures.append("report does not identify the final candidate")
    for section in SECTIONS:
        if section not in text:
            failures.append(f"missing report section: {section}")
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
        print("Scope: ux-editing skill files only; no page checked", flush=True)
    else:
        if not (args.feature and args.feature.strip() and args.page and args.page.strip()):
            parser.error("page validation requires both --feature and --page; use --check-skill for skill files only")
        print(f"Scope: ux-editing; feature={args.feature}; page={args.page}", flush=True)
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
