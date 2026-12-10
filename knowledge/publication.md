# Version control and publication
- This policy applies to lernerninok-design/0_lkac. Verify the repository with
  git remote get-url origin without changing it. Select the exact repository
  and publication branch explicitly in the GitHub plugin.
- **Default: product work → main.** New product pages, layouts from a
  reference, fixes and refinements target main. Do not create an experiment
  branch or open a PR for ordinary product work. A new page, dated folder,
  internal variant or existing checkout branch does not make a hypothesis.
- **Exception: explicit hypothesis → feature/YYYY-MM-DD_<slug>.** Use a
  separate branch from main only when the user explicitly asks to test a
  hypothesis or run an experiment. Create or select that isolated working
  branch when permitted and safe; use one branch for all its iterations.
  If local Git access is unavailable, report the limitation; do not fall
  back to main or make a local commit mandatory. Create or update the branch
  on GitHub only after publishing is explicitly approved. Its results enter
  main only through a separately approved PR and merge; rejected hypotheses
  stay separate.
- Record the work mode (product or hypothesis) and target branch in the
  task and handoff. Never derive the target from the checked-out branch.
  Save and validate working files without requiring staging or a local
  commit. If unrelated local edits make switching branches unsafe, do not
  switch or move them silently. Keep the approved diff isolated.
- Before every publication, pass the final validation gates and show the
  exact repository, branch and selected diff. With explicit approval,
  commit only those files through the GitHub plugin to that target. For
  product work this is a direct approved commit to main, without a PR.
  Reconfirm if the approved diff, target or base changes. Never force-push,
  auto-merge or delete historical branches. Keep commits for later review;
  never move or reuse published tags.
