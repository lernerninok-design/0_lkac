# DS review — auth-reference

Prototype: prototype/index.html  
DS snapshot at: 2026-12-08  
Date: 2026-12-08

## MATCH (used DS correctly)
- Montserrat regular/semibold embedded from `design-system/font/`. At audit time; superseded by the Google Fonts migration on 2026-12-09 (see the design system changelog).
- Background, accent, white, border, field, placeholder, muted text, eye, checkbox and footer colors use `tokens.css` values.
- 12px/16px radii, 10px/12px/14px/20px font sizes, field/button dimensions and styles map to the existing auth components.

## MISMATCH
- None. The 1px divider, plus pattern, card geometry and footer placement are specific to the reference image.

## NEW (candidates for extraction)
- Interactive auth styles, logo asset, spacing 8/24 and local component catalog were requested in the next iteration and promoted; see `06_ds-extracted.md` and `07_ds-inventory.md`.
- The page-specific pattern and composition have no demonstrated reuse yet.

## Overall
- Conformance: HIGH
- Extraction candidates: 4 groups, all promoted in the follow-up iteration
