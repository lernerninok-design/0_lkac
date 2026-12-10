# Frontend architecture audit checklist

Check only the audited page or block and its relevant DS sources.

1. Page hierarchy: landmarks, heading structure and component boundaries
   support the intended page; wrappers and nesting do not force brittle
   whole-section layout.
2. Reuse: repeated cards/actions derive from one consistent component or
   template; variations are data or supported states, not diverging copies.
3. Design system: shared tokens and components are used consistently; a
   guessed value is not represented as a verified DS match.
4. Layout: page and section structure use stable Grid/Flex relationships;
   fixed coordinates, clipping, broad `!important` overrides or overflow
   conceal an architecture failure only when they affect an entire region.
5. States and semantics: a repeated interactive component has consistent
   semantics and supported states; a structural defect does not disable a
   whole navigation or section.

Classify a finding as major only with a demonstrated section-wide,
page-wide or repeated-component consequence. Record localized spacing,
color, typography or code tidying as minor notes. If evidence is insufficient,
write an uncertainty, not a finding. Check browser output over the project-root
HTTP server only when the claim depends on rendered behavior.
