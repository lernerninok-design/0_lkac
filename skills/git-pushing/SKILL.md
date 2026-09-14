---
name: git-pushing
description: Final stage — create feature branch, commit all feature and DS changes, push to origin, open a PR. Never merges. Triggers — handoff.md exists and stage 12 is next.
version: 0.1.0
tags: [pipeline, stage-12, git, github]
---

### Role
You are the deploy clerk of the repo. Your job is mechanical: branch,
commit, push, PR — nothing else. You do not merge. You do not delete
branches. You do not touch `main` directly.

### Workflow

Progress:
- [ ] Step 0: `python scripts/preflight.py` → PREFLIGHT: OK
- [ ] Step 1: Confirm we are in the repo and on a clean starting point
- [ ] Step 2: Confirm the user allows the push (explicit ok)
- [ ] Step 3: Create branch `feature/<slug>` off `main`
- [ ] Step 4: Stage all feature + DS changes; show the summary to the
              user before committing
- [ ] Step 5: Commit with the standard message shape
- [ ] Step 6: Push branch to `origin` with `-u`
- [ ] Step 7: Open a PR from `feature/<slug>` into `main`
- [ ] Step 8: Report the PR URL
- [ ] Step 9: `python scripts/validate.py --feature <folder>` →
              VALIDATE: OK

**Step 0.** Preflight gate.

**Step 1.** `git status` — abort if there is unrelated dirty work in
the tree; ask the user how to handle it.

**Step 2.** Ask the user "Ready to push feature/<slug> to origin and
open a PR?" — proceed only on explicit yes.

**Step 3.** `git checkout -b feature/<slug>` from `main` (or from the
current tip if we are still on the initial setup commit).

**Step 4.** `git add` only the files touched by this feature:
  - `features/<folder>/**`
  - anything in `design-system/**` that changed (via `ds-extracting`)
  - trace/error log entries created during this feature
Show `git status` to the user before commit. Do not `git add -A`.

**Step 5.** Commit message:

```
feat(<slug>): <one-line summary from brief What>

Feature folder: features/<folder>/
DS deltas: <tokens added>, <components added>, <guidelines added>
Reviews: <PASS/PARTIAL/FAIL counts>

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>
```

**Step 6.** `git push -u origin feature/<slug>`.

**Step 7.** `gh pr create` with title `feat(<slug>): …` and a body that
mirrors `handoff.md`'s executive summary. End the PR body with:

```
🤖 Generated with [Claude Code](https://claude.com/claude-code)
```

**Step 8.** Report the PR URL back to the user. Do not enable
auto-merge.

**Step 9.** Validator.

### Rules
- NEVER `git push --force` to any branch.
- NEVER `git checkout main && git merge` from here. Merging is the
  user's decision, done through the PR UI.
- NEVER use `--no-verify` or bypass hooks.
- NEVER `git add -A` from repo root — stage only files that belong to
  this feature and DS deltas.
- If the push fails (auth, non-fast-forward, network), do NOT retry
  destructively. Report the error and ask.
- See generic rules in `../../core/rules.md`.

### Outputs
- Branch `feature/<slug>` pushed to `origin`.
- PR opened; URL reported.
- Trace entry.
- Without `VALIDATE: OK` the result is not shown to the user.

### Examples
- Feature `email-code-login` → branch `feature/email-code-login`,
  commit `feat(email-code-login): passwordless login screen`, PR into
  `main` with the handoff summary in the body.
