"""Find a skill by folder name and frontmatter, without reading bodies.

Usage:
    python core/tools/find_skill.py "brief"
    python core/tools/find_skill.py --list

Reads only the YAML frontmatter at the top of each SKILL.md and matches the
query against `name`, `description`, and folder name. Prints ranked matches.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "skills"
FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---", re.DOTALL)


def parse_frontmatter(text: str) -> dict[str, str]:
    m = FRONTMATTER_RE.match(text)
    if not m:
        return {}
    data: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        k, _, v = line.partition(":")
        data[k.strip()] = v.strip()
    return data


def score(query: str, folder: str, fm: dict[str, str]) -> int:
    q = query.lower()
    s = 0
    if q in folder.lower():
        s += 5
    if q in fm.get("name", "").lower():
        s += 4
    if q in fm.get("description", "").lower():
        s += 2
    return s


def collect() -> list[tuple[str, dict[str, str]]]:
    if not SKILLS.is_dir():
        return []
    out: list[tuple[str, dict[str, str]]] = []
    for entry in sorted(SKILLS.iterdir()):
        skill_md = entry / "SKILL.md"
        if not (entry.is_dir() and skill_md.is_file()):
            continue
        fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        out.append((entry.name, fm))
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("query", nargs="?")
    parser.add_argument("--list", action="store_true")
    args = parser.parse_args()

    skills = collect()
    if args.list or not args.query:
        for name, fm in skills:
            print(f"{name}\t{fm.get('description', '')}")
        return 0

    ranked = sorted(
        ((score(args.query, n, fm), n, fm) for n, fm in skills),
        key=lambda x: -x[0],
    )
    ranked = [r for r in ranked if r[0] > 0]
    if not ranked:
        print("(no matches)", file=sys.stderr)
        return 1
    for s, name, fm in ranked:
        print(f"{s}\t{name}\t{fm.get('description', '')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
