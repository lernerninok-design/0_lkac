"""Append an incident record to memory/error_log.md.

Usage:
    python core/tools/log_error.py \
        --skill drafting-briefs --step "Step 3" \
        --error "..." --fix "..." --status open

The record is validated against core/schemas/error_entry.schema.json before
being written. On validation failure nothing is written and exit code is 1.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOG = ROOT / "memory" / "error_log.md"
SCHEMA = ROOT / "core" / "schemas" / "error_entry.schema.json"


def validate(entry: dict) -> list[str]:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    errors: list[str] = []
    for key in schema.get("required", []):
        if key not in entry or entry[key] in (None, ""):
            errors.append(f"missing required field: {key}")
    status_enum = schema["properties"]["status"].get("enum", [])
    if "status" in entry and entry["status"] not in status_enum:
        errors.append(f"status must be one of {status_enum}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skill", required=True)
    parser.add_argument("--step", default="")
    parser.add_argument("--error", required=True)
    parser.add_argument("--fix", default="")
    parser.add_argument("--status", default="open",
                        choices=["open", "resolved"])
    parser.add_argument("--date", default=str(date.today()))
    parser.add_argument("--local", action="store_true",
                        help="Write to skills/<skill>/memory/error_log.md")
    args = parser.parse_args()

    entry = {
        "date": args.date,
        "skill": args.skill,
        "step": args.step,
        "error": args.error,
        "fix": args.fix,
        "status": args.status,
    }
    errs = validate(entry)
    if errs:
        for e in errs:
            print(e, file=sys.stderr)
        return 1

    target = LOG
    if args.local:
        target = ROOT / "skills" / args.skill / "memory" / "error_log.md"
    target.parent.mkdir(parents=True, exist_ok=True)

    block = (
        f"\n### {entry['date']} — {entry['skill']} — {entry['step']}\n"
        f"**What happened:** {entry['error']}\n"
        f"**How to fix:** {entry['fix']}\n"
        f"**Status:** {entry['status']}\n"
    )

    header_marker = "# Error Log"
    existing = target.read_text(encoding="utf-8") if target.is_file() else ""
    if header_marker in existing:
        parts = existing.split(header_marker, 1)
        target.write_text(parts[0] + header_marker + parts[1].rstrip() + block,
                          encoding="utf-8")
    else:
        target.write_text(f"# Error Log\n{block}", encoding="utf-8")
    print(f"OK {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
