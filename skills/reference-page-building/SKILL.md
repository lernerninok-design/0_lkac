---
name: reference-page-building
description: Build or revise a single-file HTML page from a supplied screenshot or finished mockup. Use for reference-first pixel matching, repeated corrections to that page, later Figma design-system matching, component/state extraction, visual review and publication.
---

### Role
Own one reference-driven page task from visual copy through approved publication.
Follow `additional/checkpoints.md` for the detailed gates. This route replaces
the generic solution-exploration order for a finished visual reference.

### Workflow
- [ ] 0. Run `python3 scripts/preflight.py`; require `PREFLIGHT: OK`.
- [ ] 1. Save the supplied reference, target viewport and task brief in one dated
      experiment folder. Reuse that folder and branch for every correction.
- [ ] 2. Build only the visible page in the existing candidate HTML; no actions,
      form logic or interactive states. Copy it to the experiment snapshot.
- [ ] 3. Open by local HTTP, compare against the reference at its viewport,
      document color, type, geometry and spacing differences, then fix them.
- [ ] 4. Run `validate.py --phase visual --feature <folder>`; share the HTTP
      link. Apply user corrections to the same HTML until visual approval.
- [ ] 5. Run `inventory.py`; curate colors, typography, spacing, radii and
      components in `reviews/reference-inventory.md`.
- [ ] 6. For each needed component, check `design-system/components.json`,
      local code and the authoritative Figma node. Match tokens and states
      exactly; add only this component's needed interaction.
- [ ] 7. Cache confirmed Figma tokens/components in `design-system/` as
      `tokens.css`, component HTML/CSS, assets and JSON index; update the
      changelog. If a state is absent, tell the user and follow checkpoints.
- [ ] 8. Compare the integrated page with the reference again and correct
      local deltas; run `validate.py --phase integrated --feature <folder>`.
- [ ] 9. Share the updated HTTP link; iterate in place until user approval.
- [ ] 10. Run project task-fit, DS, states and browser checks; write handoff
       and run `validate.py --phase handoff --feature <folder>`.
- [ ] 11. Show the selected diff; publish only after approval under the
       current repository instructions. No new task or branch per correction.

### Rules
- Figma is authoritative; local tokens/code/JSON are a synchronized cache.
  Report missing components; never label an invented value as a Figma match.
- Edit only affected elements on corrections. Preserve unrelated behavior and
  page regions. Keep the candidate and dated snapshot byte-identical.
- User approval gates separate visual, integrated and publication stages.
  Validation scripts check artifacts, not pixel fidelity or user approval.
- Use the Figma connector for node inspection and approved Figma edits; if
  access fails, stop the dependent DS step and state the blocker.

### Outputs
- `features/main/index.html`, same tested
  `features/experiments/<folder>/prototype/index.html`.
- `brief.md`, `reviews/reference-visual.md`,
  `reviews/reference-inventory.md`, `reviews/reference-integrated.md`,
  ordinary project reviews and `handoff.md`.
- No result shown without the relevant `VALIDATE: OK`.

### Examples
- “Сверстай эту страницу по картинке” → visual phase first.
- “Поменяй только радиус поля” → patch the same HTML, compare again.
- “Теперь подключи компоненты из Figma” → integrate one component at a time.
