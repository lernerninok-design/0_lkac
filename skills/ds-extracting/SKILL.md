---
name: ds-extracting
description: Generic-route skill for approved candidates in design-system/. Takes the "NEW candidate" list from 02_ds-check.md (refined through 03/04/05 as needed), asks the user which to promote, and moves approved tokens/components into design-system/, updating CHANGELOG.md and (if needed) guidelines.md. Produces reviews/06_ds-extracted.md. Triggers — reviews 02–04 (and 05 if applicable) are done and stage 10 is next.
version: 0.1.0
tags: [pipeline, stage-10, design-system, extraction]
---

### Role
You are the DS librarian. You decide nothing on your own — the user
decides which candidates get promoted. Your job is to present a clean
list, act on the user's picks, and keep the DS index tidy.

### Workflow

Progress:
- [ ] Step 0: `python scripts/preflight.py` → PREFLIGHT: OK
- [ ] Step 1: Gather all `NEW` candidates from reviews 02, 03, 05
- [ ] Step 2: Deduplicate; group by kind (token / component / guideline)
- [ ] Step 3: Present the list to the user; get per-item decision:
              PROMOTE / SKIP / DEFER
- [ ] Step 4: For each PROMOTE:
              - tokens → append to `design-system/tokens.css`
              - components → new file under
                `design-system/components/<name>.html`
              - guidelines → bullet under the right section in
                `design-system/guidelines.md`
- [ ] Step 5: Update `design-system/CHANGELOG.md`
- [ ] Step 6: Update the prototype: replace inlined literals with the
              new DS tokens/components where the user approved
- [ ] Step 7: Write `reviews/06_ds-extracted.md`
- [ ] Step 8: `python scripts/validate.py --feature <folder>` →
              VALIDATE: OK

**Step 0.** Preflight gate.

**Step 1.** Read reviews 02, 03 and (if present) 05. Collect every
`NEW` candidate and every `DS-CANDIDATE` HTML comment from the
prototype.

**Step 2.** Deduplicate and group.

Before promotion, verify each candidate against Figma. Report wholly absent
components to the user; a missing state of an existing component may be
derived from existing Figma conventions and synchronized in both places.

**Step 3.** Show the user a numbered list and ask, per item: promote,
skip, or defer to a later feature. Present in one round (≤10 items;
if more, chunk).

**Step 4.** For each PROMOTE:
  - **Token**: append to `design-system/tokens.css` under the correct
    category with a comment noting the source feature. Follow the
    convention `--<category>-<name>`.
  - **Component**: create `design-system/components/<name>.html`
    containing the markup + inline scoped `<style>`. Header comment
    with name, purpose, states covered, first-appeared feature.
  - **Guideline**: bullet in the right section of `guidelines.md`,
    format `rule — why — how to apply`.

**Step 5.** Append a `CHANGELOG.md` entry (new entries go on top):

```
## YYYY-MM-DD — <short summary>
- Source: features/experiments/<folder>/
- Added tokens: <list or —>
- Added components: <list or —>
- Added guidelines: <list or —>
- Notes: <optional>
```

**Step 6.** Edit `prototype/index.html`:
  - replace literals with `var(--…)` where a promoted token now covers
    them
  - remove the corresponding `DS-CANDIDATE` comments
  - refresh the inlined tokens block at the top

**Step 7.** Write `reviews/06_ds-extracted.md`:

```
# DS extraction — <slug>

Date: YYYY-MM-DD

## Promoted
- ...

## Skipped
- ...

## Deferred (revisit)
- ...

## Prototype updates
- <token literal → var(--…)> at <selector>
```

**Step 8.** Validator.

### Rules
- This skill writes to `design-system/` in the generic route. The
  `reference-page-building` route also synchronizes Figma-verified sources.
- Do not promote anything the user did not approve. Ambiguous → ask.
- Figma is authoritative. A local candidate alone is not evidence that the
  component or token belongs to the design system.
- Do not remove or rename existing DS entries here. That is a separate
  DS-refactor task, not part of a feature pipeline.
- Every write to `design-system/` must be reflected in `CHANGELOG.md`.
- See generic rules in `../../core/rules.md`.

### Outputs
- Location: writes to `design-system/*` + `features/experiments/<folder>/reviews/
  06_ds-extracted.md` + edits to `features/experiments/<folder>/prototype/
  index.html`.
- Trace entry.
- Do not claim validation passed without current evidence; see [check policy](../../knowledge/check-results.md).

### Examples
- Candidate `stat-tile` used 4× in this feature and looks reusable →
  PROMOTE, becomes `design-system/components/stat-tile.html`, prototype
  markup swapped to reference the component in a comment.
- Candidate `color-warning` (`#f59e0b`) → PROMOTE, appended to
  `tokens.css` as `--color-warning: #f59e0b;`, prototype swapped to
  `var(--color-warning)`.
