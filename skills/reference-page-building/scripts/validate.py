"""Artifact gate for the reference-page route; never claims pixel fidelity."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parents[3]


def validate(root: Path, feature: str, phase: str, page: Path) -> list[str]:
    failures: list[str] = []
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}_[a-z0-9-]+", feature):
        return ["feature must be a dated folder name: YYYY-MM-DD_slug"]
    folder = root / "features" / "experiments" / feature
    product = Path("features/main")
    if (page.is_absolute() or ".." in page.parts or
            not page.is_relative_to(product) or page.suffix.lower() != ".html"):
        return ["--page must be a project-relative HTML path under features/main/"]
    candidate = root / page
    binding = folder / "page-target.json"
    snapshot = folder / "prototype" / "index.html"
    for path in (candidate, binding, snapshot):
        try:
            if path.resolve() != path:
                return [f"symlinks are not allowed in page/snapshot paths: {path.relative_to(root)}"]
        except (OSError, RuntimeError) as exc:
            return [f"cannot resolve {path.relative_to(root)}: {exc}"]
    try:
        target = json.loads(binding.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [f"missing page binding: {binding.relative_to(root)}"]
    except (OSError, ValueError) as exc:
        return [f"invalid page binding {binding.relative_to(root)}: {exc}"]
    if not isinstance(target, dict) or not isinstance(target.get("page"), str):
        return [f"page binding must contain a page path: {binding.relative_to(root)}"]
    if target["page"] != page.as_posix():
        return [f"{feature} is bound to {target['page']}, not {page.as_posix()}"]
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
        failures.append(
            f"candidate and dated snapshot differ: {candidate.relative_to(root)}"
            f" != {snapshot.relative_to(root)}"
        )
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
    parser.add_argument("--page", type=Path, required=True,
                        help="Actual product HTML path relative to the project root.")
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT,
                        help="Project root; intended for isolated validator fixtures.")
    args = parser.parse_args()
    root = args.root.resolve()
    failures = validate(root, args.feature, args.phase, args.page)
    print(f"Scope: reference-page-building/{args.phase}; feature={args.feature}; page={args.page}")
    if not failures and args.phase == "handoff":
        gate = root / "skills/handoff-writing/scripts/validate.py"
        if not gate.is_file():
            failures.append("mandatory handoff validator is missing")
        else:
            checked = subprocess.run(
                [sys.executable, str(gate), "--feature", args.feature,
                 "--page", args.page.as_posix(), "--root", str(root)],
                capture_output=True, text=True, check=False,
            )
            if checked.returncode or "VALIDATE: OK" not in checked.stdout.splitlines():
                failures.append(checked.stderr.strip() or "mandatory handoff validation failed")
            else:
                print(checked.stdout, end="")
    if failures:
        print("VALIDATE: FAIL")
        for failure in failures:
            print(f"- {failure}")
        return 1
    scope = "artifacts and final UX/frontend gate" if args.phase == "handoff" else "artifact checks only"
    print(f"VALIDATE: OK ({args.phase}; {scope})")
    print(f"Page: {args.page.as_posix()}")
    print(f"Snapshot: features/experiments/{args.feature}/prototype/index.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
