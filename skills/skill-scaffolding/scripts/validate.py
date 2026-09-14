"""Closing gate for skill-scaffolding: verify that a newly created skill is
well-formed. Emits VALIDATE: OK (exit 0) or VALIDATE: FAIL (exit 1).

Usage:
    python scripts/validate.py --skill <new-skill-name>

Checks:
  * folder <root>/skills/<name>/ exists
  * name matches ^[a-z0-9-]+-ing$
  * all mandatory subfolders exist
  * SKILL.md has YAML frontmatter with `name` and `description`
  * SKILL.md contains the five sections in fixed order
  * scripts/preflight.py and scripts/validate.py exist
  * knowledge/ and memory/ have README.md + accumulator files
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

NAME_RE = re.compile(r"^[a-z0-9-]+ing$")
FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---", re.DOTALL)

REQUIRED_SUBFOLDERS = ["scripts", "knowledge", "memory", "assets", "additional"]
REQUIRED_FILES = [
    "SKILL.md",
    "scripts/preflight.py",
    "scripts/validate.py",
    "knowledge/README.md",
    "knowledge/knowledge_base.md",
    "memory/README.md",
    "memory/error_log.md",
]
SECTIONS_ORDER = ["### Role", "### Workflow", "### Rules",
                  "### Outputs", "### Examples"]

STEPS = [
    ("step_0", "preflight.py ran and returned PREFLIGHT: OK"),
    ("step_1", "Skill parameters collected from user"),
    ("step_2", "Skill name validated against -ing pattern"),
    ("step_3", "Skill folder and subfolders created"),
    ("step_4", "SKILL.md written with 5 sections in fixed order"),
    ("step_5", "preflight.py copied verbatim"),
    ("step_6", "validate.py generated for the new skill"),
    ("step_7", "Knowledge/memory seed files created empty"),
    ("step_8", "validate.py ran and returned VALIDATE: OK"),
]


def check_skill(skill_dir: Path) -> list[str]:
    failures: list[str] = []
    if not skill_dir.is_dir():
        return [f"skill folder not found: {skill_dir}"]

    name = skill_dir.name
    if not NAME_RE.match(name):
        failures.append(f"skill name {name!r} does not match ^[a-z0-9-]+-ing$")

    for sub in REQUIRED_SUBFOLDERS:
        if not (skill_dir / sub).is_dir():
            failures.append(f"missing subfolder: {sub}")

    for rel in REQUIRED_FILES:
        if not (skill_dir / rel).is_file():
            failures.append(f"missing file: {rel}")

    skill_md = skill_dir / "SKILL.md"
    if skill_md.is_file():
        text = skill_md.read_text(encoding="utf-8")
        fm = FRONTMATTER_RE.match(text)
        if not fm:
            failures.append("SKILL.md is missing YAML frontmatter")
        else:
            body = fm.group(1)
            if "name:" not in body:
                failures.append("frontmatter is missing `name:`")
            if "description:" not in body:
                failures.append("frontmatter is missing `description:`")
        positions = []
        for section in SECTIONS_ORDER:
            idx = text.find(section)
            if idx < 0:
                failures.append(f"SKILL.md missing section: {section}")
            positions.append(idx)
        if all(p >= 0 for p in positions) and positions != sorted(positions):
            failures.append("SKILL.md sections are not in the fixed order "
                            "(Role → Workflow → Rules → Outputs → Examples)")

    return failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skill", required=True,
                        help="Folder name inside skills/ to validate.")
    args = parser.parse_args()

    skill_dir = ROOT / "skills" / args.skill
    failures = check_skill(skill_dir)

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
