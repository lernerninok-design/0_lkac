# features/

Two sibling folders:
- main/ holds the integrated product HTML pages.
- experiments/ holds the dated brief, prototype snapshot, reviews and
  handoff for both ordinary product tasks and explicit hypotheses.

One task — one folder. Folder name pattern:
`experiments/YYYY-MM-DD_<feature-slug>/`.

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

Each stage writes its files, then completes only after its skill's
`validate.py` returns `VALIDATE: OK`.

The design system that features consume lives at repo root:
`design-system/`. See [design-system ownership](../knowledge/design-system.md#design-system-ownership).

Build from the accepted product and keep the tested result in the actual
HTML and its dated snapshot. Branch selection, GitHub approval and
publication are governed by [publication policy](../knowledge/publication.md).
