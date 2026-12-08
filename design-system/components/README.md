# components/

Reusable HTML+CSS snippets. One file per component.

File naming: `<component>.html`, e.g. `button.html`, `input-text.html`,
`card.html`.

Component markup lives in `*.html`; shared auth styles live in `auth.css`.
The machine-readable state and source index is `../components.json`.
Styles are not duplicated in the index.

Empty on start; populated by the `ds-extracting` skill.
