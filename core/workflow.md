# WORKFLOW.md

The pipeline that turns a raw feature brief into a working single-file HTML
prototype pushed to git. Each stage is delegated to a matching skill in
`skills/`. Do not skip stages. Do not merge stages.

## Step 0. Initialization (once per session)
1. Read `AGENTS.md`.
2. Read `core/rules.md` and `core/guardrails.md`.
3. Read `core/routing.md`.

## Step 1. Feature start
- User sends a raw brief into the chat.
- Create the feature folder: `features/YYYY-MM-DD_<slug>/`.
  - `<slug>` = short kebab-case name derived from the brief; confirm with
    the user if ambiguous.
- Route to skill: **`brief-collecting`**.
- Output: `features/<folder>/brief.md`.

## Step 2. Brief validation
- Route to skill: **`brief-validating`**.
- The skill checks that the brief has: goal, audience, success criteria,
  constraints, out-of-scope. Ask the user for anything missing.
- Do NOT proceed to Step 3 without an explicit "ok" from the user.
- Output: updated `features/<folder>/brief.md` + user confirmation.

## Step 3. Solutions exploration
- Route to skill: **`solutions-exploring`**.
- Generate 2–3 solution variants (Tree of Thoughts, limit 3 branches).
- Present variants to the user. User picks one.
- Output: `features/<folder>/solutions.md` with all variants and the
  chosen one marked.

## Step 4. Prototype build
- Route to skill: **`prototype-building`**.
- Load current state of `design-system/` (tokens.css, components/).
- Assemble a single self-contained `index.html`: HTML + inline CSS +
  inline JS in one file. No external assets unless the user allows.
- Output: `features/<folder>/prototype/index.html`.

## Step 5. Task-fit self-check
- Route to skill: **`taskfit-checking`**.
- Compare the prototype against `brief.md` goal and success criteria.
- Output: `features/<folder>/reviews/01_taskfit.md` with PASS/FAIL per
  criterion and a list of gaps.

## Step 6. Design-system self-check
- Route to skill: **`ds-checking`**.
- List every visual/interactive primitive used in the prototype.
- For each: either it maps to an existing token/component in
  `design-system/`, or it is flagged as a candidate for extraction.
- Output: `features/<folder>/reviews/02_ds-check.md`.

## Step 7. States self-check
- Route to skill: **`states-checking`**.
- Enumerate states and edge cases: loading, empty, error, long text,
  overflow, keyboard focus, disabled, hover, active, small viewport.
- For each state: is it handled in the prototype? If not, patch the
  prototype or list as known gap.
- Output: `features/<folder>/reviews/03_states.md`.

## Step 8. Visual testing
- Route to skill: **`visual-testing`**.
- Open the prototype in the browser (Chrome MCP or in-app Browser pane).
- Interact with the primary flow. Screenshot key views.
- Output: `features/<folder>/reviews/04_visual-test.md` + screenshots in
  the same folder.

## Step 9. Responsive adaptation (optional, on request)
- Fires ONLY when the user explicitly asks: "make it mobile", "add
  mobile", "responsive", etc.
- Route to skill: **`responsive-adapting`**.
- Extend the same `prototype/index.html` with responsive rules; retest
  in a mobile viewport in the browser.
- Output: updated `index.html` + `reviews/05_responsive.md`.

## Step 10. Design-system extraction
- Route to skill: **`ds-extracting`**.
- Take the "candidates for extraction" list from Step 6 (and any refined
  through 7–9).
- Ask the user which candidates to promote into `design-system/`.
- For each approved candidate: move/copy into `design-system/` and update
  `design-system/CHANGELOG.md` with an entry referencing the feature.
- Output: DS diffs, updated CHANGELOG, reviews/06_ds-extracted.md.

## Step 11. Handoff
- Route to skill: **`handoff-writing`**.
- Assemble `features/<folder>/handoff.md`:
  - what was built
  - which DS tokens/components were used and which were newly extracted
  - unresolved gaps and known issues
  - links to reviews
- Output: `features/<folder>/handoff.md`.

## Step 12. Commit and push
- Route to skill: **`git-pushing`**.
- Create branch `feature/<slug>` from `main`.
- Commit everything created/changed for this feature and any DS updates.
- Push to `origin`.
- Open PR (do not merge — user's decision).
- Output: branch pushed, PR URL reported to the user.

## Gates
- Each skill has its own `scripts/preflight.py` (opening gate) and
  `scripts/validate.py` (closing gate). No stage result is shown to the
  user without its skill's `VALIDATE: OK`.
- After each step: append a trace entry to `memory/trace.log` per
  `core/schemas/trace_entry.schema.json`.

## Logging
- On any incident — record it in `memory/error_log.md` per
  `core/schemas/error_entry.schema.json`.
