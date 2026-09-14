# features/

One task — one folder. Folder name pattern:
`YYYY-MM-DD_<feature-slug>/`.

Inside each folder:
- `brief.md`            — task, goal, audience, success criteria
- `research/`           — references, analytics inputs (optional)
- `solutions.md`        — considered options and the chosen one
- `prototype/index.html`— single-file HTML prototype (self-contained)
- `reviews/`            — journal of self-checks and tests
  - `01_taskfit.md`
  - `02_ds-check.md`
  - `03_states.md`
  - `04_visual-test.md`
  - `05_responsive.md`  (only if responsive was requested)
  - `06_ds-extracted.md`
- `handoff.md`          — what was built, gaps, known issues

Nothing is written into a feature folder until the corresponding skill's
`validate.py` returns `VALIDATE: OK`.

The design system that features consume lives at repo root:
`design-system/`. Only the `ds-extracting` skill writes there.
