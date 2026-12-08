"""Artifact gate for the reference-page route; never claims pixel fidelity."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parents[3]


def validate(root: Path, feature: str, phase: str) -> list[str]:
    failures: list[str] = []
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}_[a-z0-9-]+", feature):
        return ["feature must be a dated folder name: YYYY-MM-DD_slug"]
    folder = root / "features" / "experiments" / feature
    candidate = root / "features" / "main" / "index.html"
    snapshot = folder / "prototype" / "index.html"
    brief = folder / "brief.md"
    visual = folder / "reviews" / "reference-visual.md"
    inventory = folder / "reviews" / "reference-inventory.md"
    integrated = folder / "reviews" / "reference-integrated.md"
    required = [brief, candidate, snapshot, visual]
    if phase in {"integrated", "handoff"}:
        required += [inventory, integrated, root / "design-system" / "components.json"]
    if phase == "handoff":
        required += [folder / "handoff.md"]
        required += [folder / "reviews" / f for f in (
            "01_taskfit.md", "02_ds-check.md", "03_states.md", "04_visual-test.md"
        )]
    for path in required:
        if not path.is_file():
            failures.append(f"missing: {path.relative_to(root)}")
    if not candidate.is_file() or not snapshot.is_file():
        return failures
    html = candidate.read_bytes()
    if html != snapshot.read_bytes():
        failures.append("candidate and dated snapshot differ")
    if phase == "visual":
        text = html.decode("utf-8")
        if re.search(r"<script\b|\bon[a-z]+\s*=", text, re.I):
            failures.append("visual phase contains script or inline event handler")
    if phase in {"integrated", "handoff"}:
        index = root / "design-system" / "components.json"
        if index.is_file():
            try:
                data = json.loads(index.read_text(encoding="utf-8"))
                for component in data["components"]:
                    for key in ("markup", "styles"):
                        if not (index.parent / component[key]).is_file():
                            failures.append(f"missing DS source: {component[key]}")
            except (ValueError, KeyError, TypeError) as exc:
                failures.append(f"invalid DS index: {exc}")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("visual", "integrated", "handoff"), required=True)
    parser.add_argument("--feature", required=True)
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT,
                        help="Project root; intended for isolated validator fixtures.")
    args = parser.parse_args()
    failures = validate(args.root.resolve(), args.feature, args.phase)
    if failures:
        print("VALIDATE: FAIL")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print(f"VALIDATE: OK ({args.phase}; artifact checks only)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
