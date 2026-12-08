---
name: git-pushing
description: Final stage. Validate and show the saved local feature changes, then publish selected files through the GitHub plugin only with explicit approval. A local commit is not required. Trigger when handoff.md exists and Step 12 is next.
version: 0.2.0
tags: [pipeline, stage-12, git, github]
---

### Workflow

1. Run `python scripts/preflight.py` and require `PREFLIGHT: OK`.
2. Verify the feature name, its dated snapshot and reviews, and the
   candidate `features/main/index.html`. The two HTML files must match.
   Confirm the user-selected GitHub repository, target feature branch and
   accepted base. Use read-only Git checks if helpful. Do not require a
   local branch, staging or `git commit`.
3. Inspect the local files against the intended GitHub base. Prepare an
   explicit list of paths to add, update or remove: this feature's dated
   folder, the candidate prototype, approved design-system updates, and
   any approved trace or error entries related to this feature. Exclude
   unrelated local edits and files not meant for the repository.
4. Run `python scripts/validate.py --feature <folder>` and require
   `VALIDATE: OK` before presenting the result. Show the diff summary and
   ask for explicit approval to publish to the named branch. Ask
   separately before opening a PR unless the user already approved it.
5. After approval, use the GitHub plugin to create the named feature
   branch from the confirmed base if it is new, or verify the existing
   branch head. Commit the approved file changes directly on GitHub
   with `feat(<slug>): <one-line summary>`. Preserve unrelated remote
   files and never overwrite branch history. If the base or approved
   file list changes, show the new diff before publishing.
6. Verify the remote branch head and report the commit link. If approved,
   open a PR into `main` using the handoff summary and report its URL.
   Record the trace entry.

### Rules

- Do not write to the local `.git` or run a local push as part of this
  workflow. Saving local files and publishing via the plugin are separate
  actions; the plugin does not synchronize the local Git history.
- If the plugin cannot access the repository, handle an asset or verify
  the result, report what was not published. Keep the local files.
- Never force-push, write directly to GitHub `main`, auto-merge or delete
  a branch. A merge requires explicit user approval through the PR UI.
  Check that automatic branch deletion is disabled before merging.
- Follow the generic rules in `../../core/rules.md`.

### Outputs

- Before approval: saved local files and a diff summary.
- After approval: a verified GitHub commit and branch, plus a PR URL if
  opening a PR was approved.
