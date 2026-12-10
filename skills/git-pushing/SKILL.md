---
name: git-pushing
description: Final stage. Validate and show the saved local feature changes, then publish selected files through the GitHub plugin only with explicit approval. A local commit is not required. Trigger when handoff.md exists and Step 12 is next.
version: 0.2.0
tags: [pipeline, stage-12, git, github]
---

### Workflow

1. Run `python scripts/preflight.py` and require `PREFLIGHT: OK`.
2. Verify the feature name, its dated snapshot and reviews, and the
   exact product HTML being published. The two HTML files must match.
   Confirm work mode, repository, target branch and base per [publication policy](../../knowledge/publication.md).
   A checked-out branch does not determine the publishing target. Use
   read-only Git checks; no staging or local commit is required.
3. Inspect the local files against the intended GitHub base. Prepare an
   explicit list of paths to add, update or remove: this feature's dated
   folder, the candidate prototype, approved design-system updates, and
   any approved trace or error entries related to this feature. Exclude
   unrelated local edits and files not meant for the repository.
4. Run `python scripts/validate.py --feature <folder> --page <product-html>` and require
   `VALIDATE: OK` before presenting the result. The validator also requires
   the UX editor gate and final frontend audit to pass. Show the diff summary and
   ask for explicit approval to publish to the named branch. Ask
   separately before opening a PR unless the user already approved it.
5. After approval, use the GitHub plugin to commit only selected files
   to the confirmed target according to [publication policy](../../knowledge/publication.md). Check the branch
   head before writing, preserve unrelated files and show a new diff for
   approval if the base, target or file list changed.
6. Verify the remote branch head and report the commit link. If a separate
   PR applies and has explicit approval, report its URL. Record the trace.

### Rules

- Do not write to the local `.git` or run a local push as part of this
  workflow. Saving local files and publishing via the plugin are separate
  actions; the plugin does not synchronize the local Git history.
- If the plugin cannot access the repository, handle an asset or verify
  the result, report what was not published. Keep the local files.
- Follow [publication policy](../../knowledge/publication.md) for direct product publication, hypothesis branches
  and separate PR/merge approval. Check that automatic branch deletion is
  disabled before merging a hypothesis.
- Follow the generic rules in `../../core/rules.md`.

### Outputs

- Before approval: saved local files and a diff summary.
- After approval: a verified GitHub commit and branch, plus a PR URL if
  opening a PR was approved.
