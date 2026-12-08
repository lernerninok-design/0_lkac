---
name: git-pushing
description: Final stage — commit an existing isolated feature branch locally, then push and open a PR only with explicit user confirmation. Never merges. Triggers — handoff.md exists and stage 12 is next.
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
- [ ] Step 1: Verify the existing feature branch and matching candidate
- [ ] Step 2: Stage only this feature's files and inspect the diff
- [ ] Step 3: Commit locally with a descriptive message
- [ ] Step 4: `python scripts/validate.py --feature <folder>` →
              VALIDATE: OK
- [ ] Step 5: Show the resulting commit and request push/PR confirmation
- [ ] Step 6: On explicit approval, push and open a PR into `main`
- [ ] Step 7: Report the PR URL; never merge or delete branches

**Step 0.** Preflight gate.

**Step 1.** `git status` — ensure the branch is
`feature/YYYY-MM-DD_<slug>`, created at workflow Step 1. Abort if there
is unrelated dirty work. Confirm the candidate product HTML and dated
snapshot match exactly and the reviews describe the tested candidate.

**Step 2.** Stage only the related paths and inspect the staged diff.
Show the changes that would enter `main`.

`git add` only the files touched by this feature:
  - `features/experiments/<folder>/**`
  - `features/main/index.html`
  - anything in `design-system/**` that changed (via `ds-extracting`)
  - trace/error log entries created during this feature, if tracked
Do not `git add -A`.

**Step 3.** Commit locally with message:

```
feat(<slug>): <one-line summary from brief What>
```

**Step 4.** Validator. If it fails, do not show the result.

**Step 5.** Show the commit hash and diff summary. Ask whether to push
`feature/<folder>` to origin and open a PR. Proceed only on explicit yes.

**Step 6.** `git push -u origin feature/<folder>` after approval.

Open a PR from this branch into `main`, with title `feat(<slug>): …` and
a body based on `handoff.md`. Do not enable auto-merge.

**Step 7.** Report the PR URL. Preserve the feature branch even for a
rejected hypothesis. Only the user decides whether to merge the PR.
Before merging, ensure GitHub's automatic branch deletion is disabled.

### Rules
- NEVER `git push --force` to any branch.
- NEVER merge or delete a feature branch automatically. Merging requires
  the user's explicit approval, through the PR UI.
- NEVER use `--no-verify` or bypass hooks.
- NEVER `git add -A` from repo root — stage only files that belong to
  this feature and DS deltas.
- If the push fails (auth, non-fast-forward, network), do NOT retry
  destructively. Report the error and ask.
- See generic rules in `../../core/rules.md`.

### Outputs
- Local feature commit; after approval, branch pushed and PR URL reported.
- Trace entry.
- Without `VALIDATE: OK` the result is not shown to the user.

### Examples
- Feature `2026-12-07_email-code-login` → branch
  `feature/2026-12-07_email-code-login`, commit
  `feat(email-code-login): passwordless login screen`, PR into
  `main` with the handoff summary in the body.
