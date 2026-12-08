# design-system/

Product-wide design system. Shared by every feature.

## Structure
- `tokens.css`      — CSS custom properties: colors, spacing, typography,
                       radii, shadows, motion. The single source of truth.
- `components/`     — reusable HTML+CSS snippets. One file per component,
                       named `<component>.html`; shared auth control styles
                       live in `components/auth.css`.
- `assets/logo.svg` — university logo used by the auth screen.
- `components.json` — machine-readable index of component sources, Figma nodes,
                      states and token references. It contains no duplicate CSS.
- `guidelines.md`   — visual and interaction principles the DS enforces.
- `CHANGELOG.md`    — record of every addition/change, referencing the
                       feature it came from.

## Rules
- The DS starts **empty** and grows organically. It is not designed up
  front.
- Only the `ds-extracting` skill writes here. Other skills read.
- Every entry in `CHANGELOG.md` must reference the feature folder where
  the token/component was born.
- Component descriptions and states are indexed in `components.json`;
  production markup and styles remain in `components/` and `tokens.css`.
- Prototypes reference the DS by relative path from their `index.html`:
  `<link rel="stylesheet" href="../../../design-system/tokens.css">`.
- If a prototype needs to inline the DS (for a truly self-contained
  demo/share), the `prototype-building` skill copies the current tokens
  into the file and records the copy timestamp in a comment.

## How to consume in a prototype (default pattern)
```html
<link rel="stylesheet" href="../../../design-system/tokens.css">
<style>
  .btn { color: var(--color-fg); background: var(--color-brand); }
</style>
```
