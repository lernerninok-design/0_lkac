# design-system/

Product-wide design system. Shared by every feature.

## Structure
- `tokens.css`      — locally cached Figma CSS custom properties: colors,
                       spacing, typography, radii, shadows, motion.
- `figma-tokens-2026-12-10.json` — полный экспорт 247 переменных Figma со значениями всех режимов и связями alias.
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
- The linked Figma design-system file is the visual source of truth. The
  local code and JSON are a synchronized cache for fast page assembly.
- `ds-extracting` writes here in the generic route; the authorized
  `reference-page-building` route may synchronize verified Figma components,
  tokens and derived states here too.
- If a component is absent in Figma, report the gap instead of inventing it.
  If an existing component lacks a state, disclose the gap, derive it from
  existing Figma patterns and synchronize both Figma and this cache.
- Every entry in `CHANGELOG.md` must reference the feature folder where
  the token/component was born.
- Component descriptions and states are indexed in `components.json`;
  production markup and styles remain in `components/` and `tokens.css`.
- Single-file prototypes inline the verified DS code and tokens, recording
  their source and copy timestamp in a comment. The reusable cache stays here.

## Проверка кэша
См. [правила и команду проверки индексов](indexes/README.md#проверка-согласованности-при-сохранении).

## Typography in HTML
Google Fonts supplies Montserrat. The DS supplies its usage rules and token
values, including weights. See [browser and font rules](../knowledge/browser-typography.md#browser-preview-and-typography).

## How to consume in a prototype (inline copy)
```html
<style>
  /* Copied from design-system/tokens.css at <ISO timestamp> */
  :root { --color-brand: #...; }
  .btn { color: var(--color-fg); background: var(--color-brand); }
</style>
```
