---
name: <name-ending-in-ing>
description: <one sentence: what it does, where it applies, followed by comma-separated trigger phrases>
version: 0.1.0
tags: []
---

### Role
<Short paragraph: who the agent is inside this skill, what the goal is.>

### Workflow

Progress:
- [ ] Step 0: `python scripts/preflight.py` → PREFLIGHT: OK
- [ ] Step 1: <first substantive step>
- [ ] ... 
- [ ] Step N: `python scripts/validate.py --artifact <path>` → VALIDATE: OK

**Step 0.** Run `python scripts/preflight.py` and wait for `PREFLIGHT: OK`.

**Step 1…N-1.** <Skill-specific steps.>

**Step N.** Run `python scripts/validate.py` and wait for `VALIDATE: OK`.

### Rules
- Self-check via the closing gate is mandatory.
- If a step is a strict repetitive procedure — propose to wrap it into a
  new script rather than execute by reasoning.
- <Other skill-specific static rules. Accumulated rules live in
  `knowledge/`.>

### Outputs
- Final artifact format: <e.g. Markdown>. Template — `assets/<template>.md`.
- Save path: `output/YYYY-MM-DD_short-name/`.
- File name pattern: `<project>_<YYYY-MM-DD>.md`.
- Do not claim validation passed without current evidence; see [check policy](../../../knowledge/check-results.md).

### Examples
- Template — `assets/<template>.md`.
- Canonical filled examples accumulate in `assets/` as work progresses;
  when the first one exists, link it here.
