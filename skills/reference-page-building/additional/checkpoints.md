# Reference page checkpoints

## Intake and visual copy
1. Store the supplied image/mockup at a stable path in the same experiment.
   Record source, dimensions, target viewport and which existing product
   behavior must survive. A finished reference supplies the chosen visual
   direction; do not request artificial solution variants.
2. Save the first static copy in `features/main/index.html` and in the
   experiment's `prototype/index.html`. No click handlers, form validation,
   toggles or action promises. Native focus/typing is not a substitute for
   approved behavior.
3. Serve from the project root over HTTP. At the reference viewport capture
   the rendered page, compare geometry, text, color, typography, radii and
   spacing with the reference. Write specific deltas and fixes to
   `reviews/reference-visual.md`. The script cannot certify pixel equality.
4. Show the link and wait for the user's visual review. Each correction edits
   the same candidate and snapshot. Recheck only affected regions and their
   immediate surroundings; retain prior approved parts.

## Component inventory and Figma integration
5. After visual review, run `python3 skills/reference-page-building/scripts/inventory.py
   --html features/main/index.html` for raw declarations. Curate the actual
   visible inventory in `reviews/reference-inventory.md`; do not treat
   regex output as computed CSS or design-system provenance.
6. Search `design-system/components.json` for names, states and source paths.
   Open the linked local HTML/CSS/tokens. Verify the exact Figma component,
   variant, values and screenshot before reusing it. If the cache and Figma
   differ, Figma wins; correct the cache and document the change.
7. If a component does not exist in Figma, report the gap and pause that
   component. If an existing component lacks a needed state, tell the user
   which state is missing; derive it from existing Figma tokens and variants,
   create the state in Figma, then update local code, tokens if needed and
   `components.json`. Never assert Figma sync if that edit failed.
8. Integrate one required component at a time, with the necessary interaction.
   Keep the page single-file and self-contained by inlining confirmed local
   code/assets into it. The local cache is reusable source, not a runtime
   dependency of the prototype. Do not add every library component at once.
9. Repeat visual comparison at the same viewport after DS substitution.
   Record differences and corrections in `reviews/reference-integrated.md`.
   Show the link and wait for user review; repeat within the same task.

## Final checks and publication
10. After approval run the project checks for task fit, design-system match,
    input/states and visual behavior. If a requested state has no data or
    backend, say so; do not invent successful authentication or real data.
11. Prepare handoff and show selected changes against the intended GitHub
    base. Publish after explicit approval. The task uses one dated folder
    and at most one feature branch; corrections do not create another.
