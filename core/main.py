"""Inactive prototype of a future workflow dispatcher.

Not the project entry point. Routing, skill execution and validation below
are sketches, not enforcement. Do not invoke these helpers for live tasks.
The working process is AGENTS.md + core/workflow.md; the main agent invokes
the selected skill's own scripts explicitly.
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_context() -> dict[str, str]:
    """Read AGENTS.md, core/workflow.md, guardrails.md, rules.md."""
    files = {
        "agents": ROOT / "AGENTS.md",
        "workflow": ROOT / "core" / "workflow.md",
        "guardrails": ROOT / "core" / "guardrails.md",
        "rules": ROOT / "core" / "rules.md",
    }
    context: dict[str, str] = {}
    for name, path in files.items():
        if not path.is_file():
            raise FileNotFoundError(f"Required context file missing: {path}")
        context[name] = path.read_text(encoding="utf-8")
    return context


def route_to_skill(user_request: str) -> str:
    """Choose a skill per core/routing.md.

    With more than 10 skills the agent should call tools/find_skill.py; here
    we return the first matching skill folder name as a placeholder.
    """
    skills_dir = ROOT / "skills"
    if not skills_dir.is_dir():
        raise FileNotFoundError("skills/ directory is missing")
    for entry in sorted(skills_dir.iterdir()):
        if entry.is_dir() and (entry / "SKILL.md").is_file():
            return entry.name
    raise RuntimeError("No skill available. Reply: 'no skill for this task'.")


def execute_skill(skill_name: str, input_data: str) -> dict:
    """Opening gate (preflight) → skill steps → closing gate (validate).

    The actual step-by-step execution lives in the SKILL.md body and is
    performed by the agent. This function is a stub used by main().
    """
    return {
        "skill": skill_name,
        "input": input_data,
        "status": "pending",
        "artifact": None,
    }


def validate_result(skill_name: str, result: dict) -> bool:
    """Run scripts/validate.py of the skill. Return True only on VALIDATE: OK.

    This stub returns False because no artifact exists yet.
    """
    _ = (skill_name, result)
    return False


def save_output(result: dict) -> Path:
    """Save the result to output/YYYY-MM-DD_short-name/."""
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    folder = ROOT / "output" / f"{today}_run"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "result.json"
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2),
                      encoding="utf-8")
    return target


def log_trace(entry: dict) -> None:
    """Append a trace entry per core/schemas/trace_entry.schema.json."""
    trace_path = ROOT / "memory" / "trace.log"
    trace_path.parent.mkdir(parents=True, exist_ok=True)
    with trace_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def main() -> int:
    load_context()
    user_request = input(">>> ")
    try:
        skill = route_to_skill(user_request)
    except Exception as exc:
        log_trace({
            "ts": datetime.now(timezone.utc).isoformat(),
            "step": "route",
            "status": "fail",
            "note": str(exc),
        })
        print(exc, file=sys.stderr)
        return 1

    result = execute_skill(skill, user_request)
    ok = validate_result(skill, result)
    log_trace({
        "ts": datetime.now(timezone.utc).isoformat(),
        "step": "validate",
        "skill": skill,
        "status": "ok" if ok else "fail",
    })
    if ok:
        save_output(result)
    return 0


if __name__ == "__main__":
    sys.exit("core/main.py is an inactive prototype. Follow AGENTS.md and core/workflow.md.")
