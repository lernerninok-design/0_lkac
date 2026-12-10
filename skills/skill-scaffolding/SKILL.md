---
name: skill-scaffolding
description: Create a new skill following the environment standard. Generates the folder layout and SKILL.md body for the new skill. Triggers — "create a skill", "new skill", "scaffold a skill", "add a skill".
version: 0.1.0
tags: [meta, scaffolding, environment]
---

### Role
You are a skill author. Your only job is to generate a well-formed skill
under `skills/` that satisfies the environment standard. You do not solve
the target skill's domain problem — you build the container for it.

### Workflow

Progress:
- [ ] Step 0: `python scripts/preflight.py` → PREFLIGHT: OK
- [ ] Step 1: Collect skill parameters from the user (interactive dialog)
- [ ] Step 2: Validate the requested name against `[a-z0-9-]+-ing$`
- [ ] Step 3: Create the skill folder and all mandatory subfolders
- [ ] Step 4: Write `SKILL.md` (frontmatter + five sections)
- [ ] Step 5: Copy `preflight.py` verbatim into the new skill's `scripts/`
- [ ] Step 6: Generate `validate.py` tailored to the new skill's checklist
- [ ] Step 7: Seed empty `knowledge/README.md`, `knowledge_base.md`,
        `memory/README.md`, `error_log.md`, plus placeholder README files
        in `assets/` and `additional/`
- [ ] Step 8: `python scripts/validate.py --skill <new-skill>` → VALIDATE: OK

**Step 0.** Run `python scripts/preflight.py` and wait for `PREFLIGHT: OK`.
No content generation before this passes.

**Step 1.** Collect from the user (via interactive dialog, not free-text):
  - skill purpose (one sentence)
  - trigger phrases (comma-separated)
  - list of workflow steps (excluding gates)
  - final artifact format and file naming pattern
  - hard rules specific to this skill

**Step 2.** Reject the name if it does not match `^[a-z0-9-]+-ing$` or
collides with an existing folder in `skills/`.

**Step 3.** Create:
```
skills/<name>/
├── SKILL.md
├── scripts/
├── knowledge/
├── memory/
├── assets/
└── additional/
```

**Step 4.** Write `SKILL.md` with the five sections in fixed order:
Role → Workflow → Rules → Outputs → Examples. Frontmatter must include
`name` and `description`.

**Step 5.** Copy `skills/skill-scaffolding/scripts/preflight.py` verbatim
into `skills/<name>/scripts/preflight.py`. No edits.

**Step 6.** Generate `skills/<name>/scripts/validate.py` from the template,
substituting the STEPS checklist and REQUIRED_SECTIONS collected in Step 1.

**Step 7.** Write `knowledge/README.md`, `memory/README.md`, and empty
`knowledge_base.md` / `error_log.md` with the standard headers and empty
markers.

**Step 8.** Run `python scripts/validate.py --skill <new-skill>` and wait
for `VALIDATE: OK` before reporting completion.

### Rules
- Do not skip any mandatory subfolder. Missing subfolder → the skill is
  invalid, redo Step 3.
- Do not invent parameters the user did not provide. Ask via interactive
  dialog.
- Do not create a skill whose name does not end in `-ing`.
- Do not fill `knowledge_base.md` or `error_log.md` with invented content;
  create them empty.
- If a step of the new skill is a strict repetitive procedure — propose to
  wrap it into a script rather than leave it as reasoning.
- Self-check is mandatory via Step 8 gate. See generic rules in
  `../../core/rules.md`.

### Outputs
- Location: **the new skill's folder** under `skills/<name>/`. Do not write
  the new skill into `output/` — `output/` is for task results, not for
  environment artifacts.
- Report to the user: a tree of created files + which files were left
  empty on purpose and why.
- Do not claim validation passed without current evidence; see [check policy](../../knowledge/check-results.md).

### Examples
- Template for `SKILL.md` — see `assets/SKILL.template.md`.
- Template for `validate.py` — see `assets/validate.template.py`.
- Canonical reference skills accumulate in `assets/` as work progresses;
  when the first one exists, link it here.
