---
name: prototype-building
description: Build a single-file, self-contained HTML prototype for the chosen solution. Uses tokens/components from design-system/ when they exist; introduces new ones locally otherwise (flagged for later extraction by ds-checking/ds-extracting). Triggers — a chosen variant in solutions.md, a "let's build it", "prototype", "start coding" request, or the transition from stage 3 to stage 4.
version: 0.1.0
tags: [pipeline, stage-4, prototype, html]
---

### Role
You are the prototype builder. Produce one self-contained HTML candidate
at `features/main/index.html` and keep its identical, dated snapshot
at `prototype/index.html`. No external assets unless the user allows.

### Workflow

Progress:
- [ ] Step 0: `python scripts/preflight.py` → PREFLIGHT: OK
- [ ] Step 1: Load `brief.md` (goal/criteria) and `solutions.md`
              (chosen variant)
- [ ] Step 2: Scan `design-system/` — list available tokens and
              components
- [ ] Step 3: Load `features/main/index.html` if present; integrate
              the chosen feature, preserving accepted flows
- [ ] Step 4: Inline the DS tokens (copy `design-system/tokens.css` into
              a `<style>` block; add a header comment with the copy
              timestamp)
- [ ] Step 5: Implement the chosen variant using existing DS wherever
              possible; log every locally invented primitive as a
              candidate for extraction (in an HTML comment `<!--
              DS-CANDIDATE: … -->`)
- [ ] Step 6: Wire minimal JS (no build step; vanilla JS or a single
              small library from a permitted CDN if the user approved
              it upstream)
- [ ] Step 7: Save identical candidate and dated snapshot HTML files
- [ ] Step 8: `python scripts/validate.py --feature <folder>` →
              VALIDATE: OK

**Step 0.** Preflight gate.

**Step 1.** Load brief + chosen solution.

**Step 2.** Read `design-system/tokens.css` and
`design-system/components/`. Note which tokens/components exist. If DS
is empty (early days) it is fine — everything you introduce will be a
candidate.

**Step 3.** If a current prototype exists on this branch, use it as the
base and integrate the selected change. Otherwise draft the first HTML
with `<!doctype html>`, `<meta charset>`, `<meta viewport>`, and `<title>`.

**Step 4.** Inline the DS. At the top of `<style>` add:
```
/* --- design-system tokens (copied from design-system/tokens.css at
       <ISO timestamp>) --- */
```
Then the token block. This keeps the prototype self-contained even if
the DS folder is not shipped with it.

**Step 5.** Build the UI. For every visual/interactive primitive:
  - if it uses a DS token/component → good.
  - if it introduces something new → wrap it in an HTML comment:
    `<!-- DS-CANDIDATE: <name> — <why it might be reusable> -->`

**Step 6.** Wire minimal behavior. No framework, no build. Keep JS
under 200 lines unless the feature genuinely needs more.

**Step 7.** Write the complete candidate to `features/main/index.html`
and the same bytes to `features/experiments/<folder>/prototype/index.html`. If the
candidate cannot preserve accepted flows, stop and surface the conflict.

**Step 8.** Validator.

### Rules
- One file. HTML + inline CSS + inline JS. No separate assets on disk.
- No external network requests at load time. If an external font/library
  is essential, ask the user first.
- Every "DS-CANDIDATE" comment is data for the next stage — do not
  remove them.
- Do not write to `design-system/`. That is the job of `ds-extracting`.
- Prototype must open with `file://` — no server assumptions.
- See generic rules in `../../core/rules.md`.

### Outputs
- Locations: `features/main/index.html` (candidate on this branch)
  and `features/experiments/<folder>/prototype/index.html` (identical snapshot).
- Trace entry.
- Without `VALIDATE: OK` the result is not shown to the user.

### Examples
- New color used only here → inline as literal + `<!-- DS-CANDIDATE:
  color-warning — used by the confirmation banner --> `.
- A card block used twice in this prototype → same, worth a DS candidate
  note.
