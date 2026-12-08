# features/

Two sibling folders:
- `main/` — integrated runnable prototype. On Git branch `main` it
  contains only approved changes; on an experiment branch it is a candidate.
- `experiments/` — one dated folder per hypothesis, containing its brief,
  prototype snapshot, reviews and handoff.

`main/index.html` is created by the first experiment and reaches Git branch
`main` only after approval and merge.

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
`design-system/`. Only the `ds-extracting` skill writes there.

Start `feature/YYYY-MM-DD_<feature-slug>` from Git branch `main` before
creating the folder in `experiments/`. Build from the accepted product
(if it exists), then keep the tested result both at `main/index.html`
and as the dated prototype snapshot in `experiments/`.
Use the PR diff to review the proposed change. Only approved merges update
`main`. Git commits retain revisions; preserve feature branches even if a
hypothesis is rejected. Never force-push or reuse published version tags.
