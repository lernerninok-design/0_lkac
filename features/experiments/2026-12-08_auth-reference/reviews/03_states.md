# States review — auth-reference

Prototype: prototype/index.html  
Date: 2026-12-08

## Matrix

| Category | State | Verdict | Evidence |
|---|---|---|---|
| Data | Loading, empty, error, success | N/A | Static visual copy with no data source. |
| Content | Reference text | HANDLED | All visible strings transcribed into HTML. |
| Content | Long text, RTL, emoji | N/A | Fixed reference content only. |
| Interaction | Hover, focus, active | HANDLED | Native controls, hover/active button, keyboard focus styles. |
| Interaction | Disabled | N/A | No disabled scenario defined for this demo. |
| Layout | 1440 × 750 | HANDLED | Centered 770×357 card and fixed footer. |
| Layout | Small viewport, overflow | MISSING | Minimum width 800px preserves the desktop visual but can scroll. Mobile layout not requested. |
| Input | Invalid, paste, keyboard-only | HANDLED | Native email/password inputs and required checkbox support validation and keyboard use. |
| System | Offline, slow network | HANDLED | Fonts embedded; no external requests. |
| System | Reduced motion, dark mode | HANDLED | No animation; explicit page colors. |

## Missing (ranked by impact)
1. Mobile/small viewport adaptation is outside the approved scope and deferred.

## Applied fixes
- Converted static field, link, checkbox and button representations into native controls; added password visibility and local status feedback.
