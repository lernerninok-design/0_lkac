"""Validate a JSON document against a schema in core/schemas/.

Usage:
    python core/tools/validate_schema.py skill_frontmatter --input file.json
    echo '{...}' | python core/tools/validate_schema.py error_entry --stdin

The validator is intentionally light-weight — it checks `required`,
primitive `type`, `enum`, and simple `pattern`. No external deps.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCHEMAS = ROOT / "core" / "schemas"


TYPE_MAP = {
    "string": str,
    "number": (int, float),
    "integer": int,
    "boolean": bool,
    "array": list,
    "object": dict,
}


def check(value, schema: dict, path: str) -> list[str]:
    errors: list[str] = []
    t = schema.get("type")
    if t and t in TYPE_MAP and not isinstance(value, TYPE_MAP[t]):
        errors.append(f"{path}: expected {t}, got {type(value).__name__}")
        return errors
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: value not in enum {schema['enum']}")
    if "pattern" in schema and isinstance(value, str):
        if not re.search(schema["pattern"], value):
            errors.append(f"{path}: does not match /{schema['pattern']}/")
    if t == "object":
        for req in schema.get("required", []):
            if req not in value:
                errors.append(f"{path}: missing required '{req}'")
        for k, sub in schema.get("properties", {}).items():
            if k in value:
                errors.extend(check(value[k], sub, f"{path}.{k}"))
    if t == "array":
        item_schema = schema.get("items")
        if item_schema:
            for i, item in enumerate(value):
                errors.extend(check(item, item_schema, f"{path}[{i}]"))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("schema", help="schema base name in core/schemas/")
    parser.add_argument("--input", type=Path)
    parser.add_argument("--stdin", action="store_true")
    args = parser.parse_args()

    schema_path = SCHEMAS / f"{args.schema}.schema.json"
    if not schema_path.is_file():
        print(f"schema not found: {schema_path}", file=sys.stderr)
        return 2
    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    if args.stdin:
        raw = sys.stdin.read()
    elif args.input:
        raw = args.input.read_text(encoding="utf-8")
    else:
        print("either --input or --stdin is required", file=sys.stderr)
        return 2

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        print(f"invalid JSON: {e}", file=sys.stderr)
        return 1

    errs = check(data, schema, "$")
    if errs:
        for e in errs:
            print(e, file=sys.stderr)
        return 1
    print("SCHEMA: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
