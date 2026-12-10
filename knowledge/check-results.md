# Check results and next actions

- **PASS**: the check actually ran for the current artifact and scope and
  passed. Show completed work as verified only to that extent. A skill
  self-check, a prior-version review and a structural pass alone do not
  approve the page, visual result or publication.
- **FAIL**: the check ran and found a defect in the artifact. Use the actual
  diagnostic. If the active role may edit and the correction is clear,
  reversible and in scope, fix only the affected part and recheck once.
  Maximum two attempts total per failing step; never retry unchanged.
  If unresolved, report the affected step and what remains wrong. A review
  role reports findings instead of making the fix.
- **BLOCKED**: a prerequisite is missing or the check cannot produce a
  reliable verdict: environment, access, an input, approval, or a missing
  or stale review. Do not rewrite a correct artifact or retry blindly.
  Restore the prerequisite if already authorized and safe, then rerun
  the affected check. Otherwise state what is missing and ask only for
  the decision or action that unblocks it. Preserve completed work.

These are internal interpretations of check results. Use the tool's exact
diagnostic when useful, but not its label alone: some validators print
`FAIL` for missing prerequisites, which is operationally `BLOCKED`.
Do not change validator outputs, add visible status fields or add a
visual scorecard to the browser preview. If an unaffected preview is useful
and safe to show, label it as a preview rather than an accepted result.

## What to tell the user
Keep checklists internal unless the user asks or a shared checklist would
help them decide. Report the affected step, what happened and the next
decision if needed; do not narrate each retry or handoff. A failure is not
permission to hide the blocker and a blocker is not a passing result.
For a requested frontend audit, report material architecture issues with
evidence and ask whether to fix or accept them. Separate minor notes;
they do not block or trigger changes. Follow the [review policy](frontend-review.md)
for independent audits and the [browser rules](browser-typography.md) for
visual delivery. Do not start unrequested audits or UX editing.
