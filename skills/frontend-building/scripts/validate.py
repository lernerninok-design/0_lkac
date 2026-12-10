"""Validate the frontend-building skill and one built feature, if supplied.

Usage:
  python3 scripts/validate.py --check-skill
  python3 scripts/validate.py --feature YYYY-MM-DD_slug --page features/main/page.html
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
DEFAULT_ROOT = SKILL.parents[1]
REQUIRED = (
    "SKILL.md",
    "scripts/preflight.py",
    "scripts/validate.py",
    "scripts/audit_gate.py",
    "knowledge/README.md",
    "knowledge/knowledge_base.md",
    "memory/README.md",
    "memory/error_log.md",
    "assets/README.md",
    "additional/README.md",
    "additional/component-architecture.md",
)
REPORT_SECTIONS = (
    "## Source",
    "## Component hierarchy",
    "## Design-system mapping",
    "## Layout decisions",
    "## Verification",
    "## Audit handoff",
)


class MarkupCheck(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.duplicate_ids: set[str] = set()
        self.images_without_alt = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = dict(attrs)
        identifier = data.get("id")
        if identifier:
            if identifier in self.ids:
                self.duplicate_ids.add(identifier)
            self.ids.add(identifier)
        if tag == "img" and "alt" not in data:
            self.images_without_alt += 1


def relative_path(root: Path, value: str) -> Path:
    path = Path(value)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(f"path must stay inside the project: {value}")
    return root / path


def validate_feature(root: Path, feature: str, page: str) -> list[str]:
    failures: list[str] = []
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}_[a-z0-9-]+", feature):
        return [f"invalid feature folder: {feature}"]
    candidate = relative_path(root, page)
    base = root / "features" / "experiments" / feature
    snapshot = base / "prototype" / "index.html"
    report = base / "reviews" / "frontend-build.md"
    for path in (candidate, snapshot, report):
        if not path.is_file():
            failures.append(f"missing: {path.relative_to(root)}")
    if failures:
        return failures

    built = candidate.read_bytes()
    if not built or built != snapshot.read_bytes():
        failures.append("candidate and dated snapshot must be nonempty and byte-identical")
    report_text = report.read_text(encoding="utf-8")
    for section in REPORT_SECTIONS:
        if section not in report_text:
            failures.append(f"missing report section: {section}")
    digest = hashlib.sha256(built).hexdigest()
    if f"Built SHA-256: {digest}" not in report_text:
        failures.append("frontend-build.md does not identify the current candidate SHA-256")

    parser = MarkupCheck()
    parser.feed(built.decode("utf-8"))
    if parser.duplicate_ids:
        failures.append("duplicate HTML ids: " + ", ".join(sorted(parser.duplicate_ids)))
    if parser.images_without_alt:
        failures.append(f"images without alt attribute: {parser.images_without_alt}")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--feature")
    parser.add_argument("--page", help="Exact HTML path relative to the project root.")
    parser.add_argument("--check-skill", action="store_true",
                        help="Check skill files only, never the page.")
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    args = parser.parse_args()
    if args.check_skill:
        if args.feature is not None or args.page is not None:
            parser.error("--check-skill cannot be combined with --feature or --page")
        print("Scope: frontend-building skill files only; no page checked", flush=True)
    else:
        if not (args.feature and args.feature.strip() and args.page and args.page.strip()):
            parser.error("page validation requires both --feature and --page; use --check-skill for skill files only")
        print(f"Scope: frontend-building; feature={args.feature}; page={args.page}", flush=True)
    failures = [f"missing skill file: {p}" for p in REQUIRED if not (SKILL / p).is_file()]
    if not args.check_skill:
        try:
            failures.extend(validate_feature(args.root.resolve(), args.feature, args.page))
        except (ValueError, UnicodeError) as exc:
            failures.append(str(exc))
    if failures:
        print("CHECK-SKILL: FAIL" if args.check_skill else "VALIDATE: FAIL", file=sys.stderr)
        for failure in failures:
            print(f"- {failure}", file=sys.stderr)
        return 1
    print("CHECK-SKILL: OK" if args.check_skill else "VALIDATE: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
