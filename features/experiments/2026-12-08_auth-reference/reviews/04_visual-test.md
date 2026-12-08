# Visual test — auth-reference

Prototype: features/main/index.html (same bytes as dated snapshot)  
Browser: in-app browser via `http://localhost:8000/features/main/index.html`  
Viewport: 1440 × 750 CSS px  
Date: 2026-12-08

## Flow walked
1. Opened local URL; title and all static content rendered. Screenshot inspected in browser session; screenshot export to this directory was unavailable.
2. Compared the rebuilt default state with the reference: white card x335 y196.5 770×357; SVG logo slot x375 y236.5; login field x720 y259.5 344×44; password x720 y342.5; button x720 y468.5; footer y700. Geometry is unchanged from the previously approved visual state.
3. Checked embedded Montserrat, indexed DS colors, 16px card radius and 12px field/button radii. The supplied 157×36 SVG is rendered in the original logo position.
4. Clicked visibility control and checkbox: password type/aria-pressed and checked state changed. Submitted filled form: local demo message appeared. Clicked recovery action: status displayed inside the card at x721 y530.5.
5. Opened `design-system/stylebook.html`; confirmed 10 swatches, logo asset and reusable interactive controls render.

## Issues found
- Low — screenshot rendering can differ by browser rasterization and display scale; layout geometry matches the reference within approximately 2px.

## Overall
- Visual pass: yes. The controls now have functional local states; authentication remains a demo.
