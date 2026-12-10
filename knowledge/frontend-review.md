# Frontend review and ownership

This is the only policy for starting optional page and block reviews. The main agent owns
transitions. A finished build, edits to states, responsive work, a changed
hash, or a request to publish do not authorize starting a reviewer.

1. **Finish the build first.** Save the actual page and identical dated
   snapshot after the last implementation, interaction and responsive
   changes in scope. Validate the build itself. The main agent can show the
   working page for preview without starting a reviewer or describing it
   as audited.
2. **Frontend audit, on explicit request only.** Assign
   `frontend-auditing` to the final HTML for a separate review. Return the
   auditor's verdict and report to the user, including material findings
   and evidence. The auditor does not edit the page. Major findings
   remain open until the user asks for fixes or explicitly accepts them
   for that exact SHA-256. Record acceptance in
   `reviews/frontend-audit-decision.md` with `Decision: accept-as-is`,
   `Reviewed SHA-256: <hash>` and `User instruction: <verbatim wording>`.
3. **UX editing, on explicit request only.** Assign `ux-editing`
   independently: no prior audit or approval of proposed copy is required
   for the requested edits. Apply in-scope copy fixes directly; keep the
   dated snapshot synchronized. Save the validation record internally and
   reply with a brief completion or blocker, not a separate UX report.
   If the user asks for both reviews, edit first and audit the final HTML
   unless the user specifies another order.
4. **Current version and closing gates.** HTML changes can make earlier
   conclusions stale; do not auto-run or re-run a reviewer. Keep the final
   snapshot synchronized and clearly mark missing or stale reviews if asked
   to hand off or publish. Existing final handoff/publication validators
   require valid exact-version evidence; if blocked, explain what is
   missing and wait for a review request. An approval to hand off or publish
   is not itself a review request. Structural checks can be re-run without
   starting reviewers or generating new review records.

## Validation
- Use the active skill's `preflight.py` and `validate.py` as applicable.
  Follow the [check policy](check-results.md) for reporting failures, blockers
  and previews. Do not equate a successful structural check with acceptance.
- For frontend building, frontend auditing, UX editing, handoff and
  publication, run the validator with both `--feature <folder>` and
  `--page <product-html>`. `--check-skill` only checks skill files and
  prints `CHECK-SKILL: OK`; never use it to approve a page.
- Do not backfill or invent reviews. When the user requests both reviews
  after a real edit, pilot the full opt-in flow against the same final page
  and record each requested check's scope. A validation does not publish.
