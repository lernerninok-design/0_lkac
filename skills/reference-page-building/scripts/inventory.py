"""Extract a raw, reviewable inventory from a single-file HTML prototype.

This is source-level evidence, not computed browser styles or Figma matching.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path


def inventory(path: Path) -> dict[str, object]:
    source = path.read_text(encoding="utf-8")
    styles = "\n".join(re.findall(r"<style\b[^>]*>(.*?)</style>", source, re.I | re.S))
    # Embedded font/image data can be megabytes long and are not CSS values.
    styles = re.sub(r"url\([^)]*\)", "url(<asset>)", styles, flags=re.I)
    classes: Counter[str] = Counter()
    for match in re.finditer(r"\bclass\s*=\s*(['\"])([^'\"<>]*)\1", source, re.I):
        classes.update(match.group(2).split())
    colors = sorted(set(re.findall(r"(?<![\w-])#[0-9a-fA-F]{3,8}\b", styles)))
    sizes = sorted(set(re.findall(r"(?<![\w-])\d+(?:\.\d+)?px\b", styles)),
                   key=lambda x: float(x[:-2]))
    variables = sorted(set(re.findall(r"var\(\s*(--[\w-]+)", styles)))
    fonts = sorted(set(re.findall(r"font-family\s*:\s*([^;}]+)", styles)))
    declarations = re.findall(r"([\w-]+)\s*:\s*([^;{}]+)", styles)
    spacing_props = {"margin", "padding", "gap", "row-gap", "column-gap"}
    radii: set[str] = set()
    spacing: set[str] = set()
    for prop, value in declarations:
        if prop == "border-radius" or prop.endswith("-radius"):
            radii.add(value.strip())
        if (prop in spacing_props or prop.startswith("margin-") or
                prop.startswith("padding-")):
            spacing.add(value.strip())
    return {
        "source": str(path),
        "note": "Raw source values. Confirm computed styles and visual usage in browser.",
        "colors": colors,
        "pixel_values": sizes,
        "spacing_declarations": sorted(spacing),
        "radius_declarations": sorted(radii),
        "token_references": variables,
        "font_families": fonts,
        "component_classes": sorted(name for name in classes if name.startswith("ds-")),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--html", type=Path, required=True)
    args = parser.parse_args()
    if not args.html.is_file():
        parser.error(f"HTML not found: {args.html}")
    print(json.dumps(inventory(args.html), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
