# Inventory and DS mapping — auth-reference

Reference: `features/main/references/welcome.png` (1440 × 750). Current page: `features/main/index.html`.

## Colors

| Usage | Value | DS token / indexed source |
|---|---|---|
| Page background, logo | `#1C5FA6` | `--color-brand-700`; `colors/background/brand`, logo component |
| Primary button and title | `#3B82F6` | `--color-accent-500`; accent scale |
| Card | `#FFFFFF` | `--color-white`; `grey/white` |
| Main text | `#292C30` | `--auth-text` |
| Divider | `#F5F6F9` | `--auth-divider` |
| Field surface and border | `#FCFCFC`, `#E5E9F0` | `--auth-field-bg`, `--color-grey-100` |
| Placeholder | `#A5B0C2` | `--auth-placeholder` |
| Secondary link and eye | `#728198`, `#77869D` | `--auth-muted`, `--auth-eye` |
| Checkbox and consent | `#E0E7F1`, `#8997AD` | `--auth-check-border`, `--auth-consent` |
| Footer | `#D6E2F0` | `--auth-footer` |
| Plus pattern | `#3772B1` | Page-specific reference value |

## Spacing, size and radius

| Usage | Value | DS match |
|---|---|---|
| Card padding / support inset | 40px | `--space-40`, `spacing/40` |
| Field group separation | 16px | `--space-16`, `spacing/16` |
| Support paragraph separation | 8px | `spacing/8` (added as `--space-8`) |
| Heading gap from logo slot | 23px | Reference-specific placement |
| Forgot link gap | 6px | Reference-specific placement |
| Consent gap / inset | 9px / 4px | Component reference value / `--space-4` |
| Consent top/bottom | 18px / 16px | Reference-specific / `--space-16` |
| Footer bottom | 24px | `spacing/24` (added as `--space-24`) |
| Card | 770 × 357px, 16px corners | `--radius-16`; page-specific geometry |
| Inputs, button | 344 × 44px, 12px corners | Existing auth components, `--radius-12` |
| Checkbox | 20 × 20px, 6px corners | Existing auth checkbox pattern |
| Logo SVG | 157 × 36px | Indexed `logo / type=text icon` |

## Components

| On page | DS source | Rebuild |
|---|---|---|
| Logo | `figma-components-lk.json`: `logo / type=text icon` | Provided SVG, inline in the card and stored as asset |
| Login/password fields | `components/auth-field.html` | Actual labeled inputs; password visibility control |
| Forgot link | `components/auth-link.html` | Focusable button with local status message |
| Consent | `components/auth-checkbox.html` | Native checkbox and label |
| Sign-in button | `components/auth-button.html` | Native submit button |
| Card, support text, footer, plus pattern | Reference composition | Page-specific layout, not shared components |

Source of truth: `design-system/tokens.css`, `design-system/components/`, indexed Figma exports. Page and catalog copy these styles for a portable HTML prototype and quick browsing.
