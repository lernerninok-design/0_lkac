# Component architecture

Use this checklist while planning and reviewing a page, not as a reason to
change unrelated code.

1. Draw the page tree: landmarks (`header`, `nav`, `main`, `section`, `footer`),
   heading levels and repeated units. Make a component when a block has a
   repeatable purpose, data slots or states. Keep instance data outside its
   markup. Do not turn every styling wrapper into a component.
2. Search `components.json` before writing a primitive. Compare its actual
   markup/CSS and state with the requested reference. Copy the verified
   source and required tokens into the autonomous prototype. Record the Figma
   node if verified; mark user-export-only values as provisional.
3. Prefer Grid for section/card tracks and Flexbox for one-dimensional
   alignment. Let content determine height where possible. Use responsive
   constraints (`minmax`, `min-width: 0`, wrapping) instead of per-card
   coordinate fixes. Structural elements remain in normal flow; image labels
   can use a justified overlay.
4. Use real `button`/`a` elements for actions, `img` with meaningful `alt`
   or empty `alt` for decoration, and explicit states for hover, focus,
   pressed, active and disabled where the component defines them. Do not
   imply a route or backend that the brief did not provide.
5. After any refactor, compare the approved viewport and nearby blocks in
   the browser. Check text wrapping, no unintended scroll, keyboard focus,
   state changes and candidate/snapshot identity. Record intentional visual
   differences and unresolved source gaps before audit.
