# WORKFLOW.md

The pipeline that turns a raw feature brief into a working single-file HTML
prototype saved in the local project folder, with publication through the
GitHub plugin after approval. Each stage is delegated to a matching skill
in `skills/`. Do not skip stages. Do not merge stages.

## Step 0. Initialization (once per session)
1. Read `AGENTS.md`.
2. Read `core/rules.md` and `core/guardrails.md`.
3. Read `core/routing.md`.

## Reference-page route (finished screenshot or mockup)
- Route to `reference-page-building` and follow its checkpoints instead of
  generic Steps 2–10 below. The supplied image fixes the visual solution:
  record a brief and target viewport, then build a static, visual-only copy.
- Compare in the browser over HTTP and share the candidate for unlimited user
  corrections within the same dated folder, HTML file and publication branch.
  A correction is an iteration of the same task, not a new hypothesis.
- Inventory visible values/components. Verify each against the indexed local
  design system and authoritative Figma nodes. Integrate confirmed components
  incrementally, adding their needed interactions; synchronize local CSS,
  markup and JSON. Report missing components; for a missing state of an
  existing component, disclose the gap and derive it from Figma conventions,
  then update Figma and local cache when access permits.
- Compare with the reference again and share the updated HTTP link. After
  user review run task-fit, DS, states and visual browser checks, then the
  handoff and Step 12 publication gate. The specialized skill owns its visual
  and integrated review artifacts; no fabricated solution variants or early
  interaction stage. Keep candidate and dated snapshot identical.
- The user's approvals for visual direction and final integration are review
  gates, not permission to publish. Publication follows Step 12.

## Step 1. Feature start
- User sends a raw brief into the chat.
- Identify the accepted prototype and keep unrelated local edits out of
  this feature. Record a unique `feature/YYYY-MM-DD_<slug>` name for later
  publication. Do not change GitHub `main` or require a local branch.
- Create the local feature folder: `features/experiments/YYYY-MM-DD_<slug>/`.
  - `<slug>` = short kebab-case name derived from the brief; confirm with
    the user if ambiguous.
- Route to skill: **`brief-collecting`**.
- Output: `features/experiments/<folder>/brief.md`.

## Step 2. Brief validation
- Route to skill: **`brief-validating`**.
- The skill checks that the brief has: goal, audience, success criteria,
  constraints, out-of-scope. Ask the user for anything missing.
- Do NOT proceed to Step 3 without an explicit "ok" from the user.
- Output: updated `features/experiments/<folder>/brief.md` + user confirmation.

## Step 3. Solutions exploration
- Route to skill: **`solutions-exploring`**.
- Generate 2–3 solution variants (Tree of Thoughts, limit 3 branches).
- Present variants to the user. User picks one.
- Output: `features/experiments/<folder>/solutions.md` with all variants and the
  chosen one marked.

## Step 4. Prototype build
- Route to skill: **`prototype-building`**.
- If `features/main/index.html` exists, use it as the starting product
  state and integrate the chosen feature into it. For the first feature,
  create the initial integrated product. Do not discard accepted behavior.
- Load current state of `design-system/` (tokens.css, components/).
- Assemble a single self-contained `index.html`: HTML + inline CSS +
  inline JS in one file. No external assets unless the user allows.
- Save the complete candidate to local `features/main/index.html` and
  its tested snapshot to `features/experiments/<folder>/prototype/index.html`.
  These two files must contain the same tested candidate at handoff.

## Step 5. Task-fit self-check
- Route to skill: **`taskfit-checking`**.
- Compare the prototype against `brief.md` goal and success criteria.
- Output: `features/experiments/<folder>/reviews/01_taskfit.md` with PASS/FAIL per
  criterion and a list of gaps.

## Step 6. Design-system self-check
- Route to skill: **`ds-checking`**.
- List every visual/interactive primitive used in the prototype.
- For each: either it maps to an existing token/component in
  `design-system/`, or it is flagged as a candidate for extraction.
- Output: `features/experiments/<folder>/reviews/02_ds-check.md`.

## Step 7. States self-check
- Route to skill: **`states-checking`**.
- Enumerate states and edge cases: loading, empty, error, long text,
  overflow, keyboard focus, disabled, hover, active, small viewport.
- For each state: is it handled in the prototype? If not, patch the
  prototype or list as known gap. If patched, update both candidate and
  dated snapshot identically before visual testing.
- Output: `features/experiments/<folder>/reviews/03_states.md`.

## Step 8. Visual testing
- Route to skill: **`visual-testing`**.
- Start a local HTTP server from the project root and open the candidate at
  `http://localhost:<port>/features/main/index.html` in the browser
  (Chrome MCP or in-app Browser pane), including the existing product flow.
  Apply the same HTTP URL pattern to every HTML prototype page; do not use
  `file://` URLs.
- Interact with the primary flow. Screenshot key views.
- Output: `features/experiments/<folder>/reviews/04_visual-test.md` + screenshots in
  the same folder.

## Step 9. Responsive adaptation (optional, on request)
- Fires ONLY when the user explicitly asks: "make it mobile", "add
  mobile", "responsive", etc.
- Route to skill: **`responsive-adapting`**.
- Extend the same `prototype/index.html` with responsive rules; retest
  in a mobile viewport in the browser. Keep `features/main/index.html`
  and the dated snapshot identical.
- Output: updated HTML files + `reviews/05_responsive.md`.

## Step 10. Design-system extraction
- Route to skill: **`ds-extracting`**.
- Take the "candidates for extraction" list from Step 6 (and any refined
  through 7–9).
- Verify candidates against Figma first. Report an absent component; ask the
  user which verified or explicitly derived candidates to promote.
- For each approved candidate: move/copy into `design-system/` and update
  `design-system/CHANGELOG.md` with an entry referencing the feature.
- Output: DS diffs, updated CHANGELOG, reviews/06_ds-extracted.md.

## Step 11. Handoff
- Route to skill: **`handoff-writing`**.
- Assemble `features/experiments/<folder>/handoff.md`:
  - what was built
  - which DS tokens/components were used and which were newly extracted
  - unresolved gaps and known issues
  - links to reviews
- Include the change in `features/main/index.html` against `main`,
  the branch name, and what will enter `main` if approved.
- Output: `features/experiments/<folder>/handoff.md`.

## Step 12. Publish to GitHub
- Route to skill: **`git-pushing`**.
- Confirm the local candidate matches the tested dated snapshot and the
  feature branch name was recorded. Show a diff against the intended GitHub
  base, limited to the feature folder, candidate prototype, approved DS
  updates, and related approved trace or error entries.
- With explicit approval, use the GitHub plugin to create or update only
  the feature branch and commit the selected files directly there. A local
  Git commit is not required. Ask for explicit approval before opening a PR
  into `main`. Never commit a hypothesis directly to GitHub `main`.
- Never merge or delete the branch automatically. After a user-approved PR
  merge, `main` becomes the accepted baseline. Preserve rejected branches;
  ensure GitHub's automatic branch deletion is disabled before merging.
- Output before approval: saved local files and a diff summary. After
  publication: verified GitHub branch and commit link, plus a PR URL if
  the user approved opening a PR.

## Gates
- Each skill has its own `scripts/preflight.py` (opening gate) and
  `scripts/validate.py` (closing gate). No stage result is shown to the
  user without its skill's `VALIDATE: OK`.
- After each step: append a trace entry to `memory/trace.log` per
  `core/schemas/trace_entry.schema.json`.

## Logging
- On any incident — record it in `memory/error_log.md` per
  `core/schemas/error_entry.schema.json`.
