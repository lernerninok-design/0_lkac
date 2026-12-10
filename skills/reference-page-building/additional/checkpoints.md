# Reference page checkpoints

## Intake and visual copy
1. Store the supplied image/mockup at a stable path in the same experiment.
   Record source, dimensions, target viewport and which existing product
   behavior must survive. A finished reference supplies the chosen visual
   direction; do not request artificial solution variants.
2. Save to the actual product page under features/main/ and store its
   permanent snapshot in the experiment's prototype/index.html.
   Set page-target.json in the same experiment to {"page": "<product-html>"}.
   From the project root, run the reference-page validator with
   --phase <phase> --feature <folder> --page <product-html>.
   It compares these two files directly. A missing or wrong binding fails
   instead of picking another page. No click handlers, form validation,
   toggles or action promises. Native focus/typing is not a substitute for
   approved behavior.
3. Follow the [shared browser and font rules](../../../knowledge/browser-typography.md#browser-preview-and-typography).
   Compare the browser render of the exact HTML with the supplied screenshot.
   Keep factual evidence in `reviews/reference-visual.md` for the validator,
   without a separate visual status or verdict for the user.
4. Show the link and wait for the user's visual review. Each correction edits
   the same candidate and snapshot. Recheck only affected regions and their
   immediate surroundings; retain prior approved parts.

## Component inventory and Figma integration
5. After the user accepts the visual copy, run `python3 skills/reference-page-building/scripts/inventory.py
   --html <product-html>` for raw declarations. Curate the actual
   visible inventory in `reviews/reference-inventory.md`; do not treat
   regex output as computed CSS or design-system provenance.
6. Search `design-system/components.json` for names, states and source paths.
   Open the linked local HTML/CSS/tokens. Verify the exact Figma component,
   variant and token values before reusing it. Fix a confirmed mismatch in
   the local cache; that is a DS data check, not visual arbitration between
   a mockup and the browser.
7. Report missing components or variants to the main agent. Follow
   [design-system ownership](../../../knowledge/design-system.md#design-system-ownership).
8. Return the candidate and component inventory to the main agent. The
   [shared frontend workflow](../../../knowledge/frontend-review.md#frontend-review-and-ownership)
   governs the review and any further edits.
9. Compare the returned browser page with the same supplied screenshot.
   Keep factual notes in `reviews/reference-integrated.md` and share the
   final HTML preview, not a visual status report.

## Final checks and publication
10. After approval run the project checks for task fit, design-system match,
    input/states and visual behavior. If a requested state has no data or
    backend, say so; do not invent successful authentication or real data.
    Use the final validation requirements in the shared workflow.
11. Prepare handoff and show selected changes against the intended GitHub
    base. Follow [publication policy](../../../knowledge/publication.md) for branch selection and explicit approval.
    Keep the same dated folder and publication target for corrections.
