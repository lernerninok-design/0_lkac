"""Append a trace record to memory/trace.log per trace_entry.schema.json.

Usage:
    python core/tools/trace_log.py --step "Step 4" --skill drafting-briefs \
        --action "wrote draft" --status ok --note "..."
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TRACE = ROOT / "memory" / "trace.log"
SCHEMA = ROOT / "core" / "schemas" / "trace_entry.schema.json"


def validate(entry: dict) -> list[str]:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    errors: list[str] = []
    for key in schema.get("required", []):
        if key not in entry:
            errors.append(f"missing required field: {key}")
    enum = schema["properties"]["status"].get("enum", [])
    if "status" in entry and entry["status"] not in enum:
        errors.append(f"status must be one of {enum}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--step", required=True)
    parser.add_argument("--skill", default="")
    parser.add_argument("--action", default="")
    parser.add_argument("--status", required=True,
                        choices=["ok", "fail", "skipped"])
    parser.add_argument("--note", default="")
    args = parser.parse_args()

    entry = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "step": args.step,
        "skill": args.skill,
        "action": args.action,
        "status": args.status,
        "note": args.note,
    }
    errs = validate(entry)
    if errs:
        for e in errs:
            print(e, file=sys.stderr)
        return 1

    TRACE.parent.mkdir(parents=True, exist_ok=True)
    with TRACE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
