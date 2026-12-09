# Error Log — reference-page-building

_(empty — incidents are added as they occur)_
### 2026-12-09 — reference-page-building — DS integration of sidebar
**What happened:** Added sidebar button, promo and logo to components.json but omitted the complete sidebar component. Cause: agent indexed the child components but missed their composed parent.
**How to fix:** Added sidebar entry with Figma node, source files, assets and disclosure states; check the composed component as well as its children during DS inventory.
**Status:** resolved
### 2026-12-09 — reference-page-building — Sidebar DS integration
**What happened:** Sidebar collapse control beside logo was rendered as a static image; the 60 px hidden variant was omitted. Cause: agent implemented only the visible instance instead of inspecting the component set.
**How to fix:** Implement visible/hidden sidebar states from Figma variants and browser-check both.
**Status:** resolved
### 2026-12-09 — reference-page-building — Sidebar DS integration
**What happened:** Navigation rows were static divs and lacked hover/pressed feedback. Cause: agent failed to apply the sidebar button component to every row.
**How to fix:** Convert all rows to interactive buttons, map default/active states, and add documented hover/pressed variants locally and in Figma.
**Status:** resolved
### 2026-12-09 — reference-page-building — Sidebar DS integration
**What happened:** Learning disclosure hid the performance row instead of revealing the three-item second-level menu with gray background. Cause: agent inferred behavior from the screenshot without inspecting the open Figma variant.
**How to fix:** Inspect the open variant and implement its three-item submenu. The initial gray-panel interpretation was superseded by the later white-background correction recorded below; retain this entry as incident history.
**Status:** resolved
### 2026-12-09 — reference-page-building — Sidebar DS integration
**What happened:** Mobile app artwork was clipped at the top and promo text had no hover state. Cause: agent added overflow:hidden and treated the promo as static.
**How to fix:** Allow image overflow, use a button, and add hover text color with a matching Figma state.
**Status:** resolved
### 2026-12-09 — reference-page-building — Sidebar correction
**What happened:** Opened second-level menu had a gray panel, contrary to the supplied reference and Figma component: the text is gray on white. Cause: agent interpreted the component color as the container fill.
**How to fix:** Remove panel fill; use Figma secondary-menu spacing, x offset and text color.
**Status:** resolved
### 2026-12-09 — reference-page-building — Sidebar correction
**What happened:** Selected navigation buttons kept gray icons and Medium labels, especially in compact sidebar. Cause: agent changed only the row background and omitted icon/text variant properties.
**How to fix:** Apply a shared selected state to every navigation button: exact primary SVG color and SemiBold label, in both sidebar widths.
**Status:** resolved
### 2026-12-09 — reference-page-building — Browser inspection
**What happened:** Read-only browser evaluation did not expose atob for inspecting SVG data URI content. Cause: inspection API restriction, not product code.
**How to fix:** Compared rendered image src with its stored active/default data URI and checked weight, screenshots and browser console.
**Status:** resolved
### 2026-12-09 — reference-page-building — Sidebar correction
**What happened:** Submenu and button rules used literal font weights 500/600 although matching Figma typography tokens and local base tokens existed. Cause: agent copied resolved values instead of token references.
**How to fix:** Introduced semantic local weight aliases and used them in all sidebar component text rules.
**Status:** resolved
### 2026-12-09 — reference-page-building — Sidebar correction
**What happened:** Expanded learning menu retained a down chevron and 4 px top padding, contrary to user correction and visual reference. Cause: Figma open variant and local code still used prior values; the agent did not resolve the mismatch against user review.
**How to fix:** Swapped the Figma open-state icon to the library up chevron, bound spacing/12 in Figma, and synchronized local SVG and CSS.
**Status:** resolved
### 2026-12-09 — reference-page-building — Sidebar width and secondary state
**What happened:** The cached wide sidebar used 256 px with 24 px horizontal padding, and selecting a secondary-menu item inherited the first-level SemiBold weight. Cause: agent reused page-screenshot geometry for the outer component and applied one selected-state typography rule to both menu levels; Figma `87780:1082` and `87780:1071` specify 240 px / 16 px and Medium 500 for the secondary level.
**How to fix:** Set the wide sidebar to 240 px with 16 px horizontal padding, move the adjacent page skeleton to x=240 px, and override selected secondary text with the Medium token while retaining its active color.
**Status:** resolved
### 2026-12-09 — reference-page-building — Horizontal page overflow
**What happened:** The learning-entry page scrolled horizontally at window widths from 1366 to 1439 px, although the requested threshold is below 1366 px. Cause: agent kept the screenshot's 1440 px as a fixed page/minimum width and did not recalculate the right content container after reducing the sidebar.
**How to fix:** Use a fluid page width up to 1440 px and a calculated right-container width; apply the 1366 px minimum only when the window is narrower than 1366 px. Browser-check both sides of the breakpoint and the collapsed sidebar.
**Status:** resolved
### 2026-12-09 — reference-page-building — Sidebar top padding
**What happened:** The local sidebar placed the logo 24 px from the page top; the user specified 16 px and Figma variants already bound `paddingTop` to `spacing/16`. Cause: agent retained a screenshot-derived outer padding value in the code cache instead of rechecking the Figma variant.
**How to fix:** Set top padding to the `--space-16` token in expanded and collapsed CSS, synchronize the candidate and snapshot, and verify the rendered logo top.
**Status:** resolved
### 2026-12-09 — reference-page-building — Mobile preview spacing
**What happened:** The first standalone preview of the achievements block had an extra 64 px top gap. Cause: agent placed a preview margin override before an equal-specificity component rule, which then won in the cascade.
**How to fix:** Use a preview-scoped selector, check the computed section top on a narrow viewport, and keep the page component's intended 64 px desktop separation.
**Status:** resolved
### 2026-12-09 — reference-page-building — Figma bonus lookup
**What happened:** Design-system search returned a published bonus asset whose node suffix `87780:90` failed in `get_design_context`. Cause: stale search index node ID; the local file's current component ID is `87780:738`.
**How to fix:** Sent connector feedback, found the current component by exact name in the file, and verified its key, dimensions, publish status and design context before caching it.
**Status:** resolved
