# Design system CHANGELOG

## 2026-12-08 — Interactive auth controls and local catalog
- Source: features/experiments/2026-12-08_auth-reference/
- Added tokens: spacing 8 and 24 from indexed Figma variables.
- Added components: reusable interactive styles in `components/auth.css`; updated auth field, button, checkbox and link examples; `assets/logo.svg`; `stylebook.html` catalog.
- Added guidelines: —
- Notes: The prototype embeds the same token and component CSS plus the supplied SVG to remain a single file. Default appearance retains the approved reference geometry.

## 2026-12-08 — Welcome page essentials
- Source: features/experiments/2026-12-08_welcome-ds-rebuild/
- Added tokens: brand 700, accent 500, grey 100, white, spacing 4/16/40, radius 12/16, Montserrat family/sizes/weights, and scoped auth colors.
- Added components: auth-field, auth-button, auth-checkbox, auth-link.
- Added guidelines: —
- Notes: Figma component export contained names and IDs but no implementation. Screenshot-only colors are marked separately from Figma primitives.

Every addition/change to `tokens.css`, `components/`, or `guidelines.md`
is recorded here.

Entry format:

```
## YYYY-MM-DD — <short summary>
- Source: features/<feature-folder>/
- Added tokens: <list or —>
- Added components: <list or —>
- Added guidelines: <list or —>
- Notes: <optional context>
```

New entries go on top.

---

_(empty — entries are added as work progresses)_

- 2026-12-08: Добавлено состояние `text field / state=error` из экспорта Figma: красная рамка, фон и текст ошибки; красный чекбокс согласия; шрифт Medium для ссылки восстановления. Каталог `stylebook.html` дополнен примерами.

- 2026-12-08: Для заполненного поля добавлена кнопка очистки; у пароля она размещена слева от переключателя видимости. Убрана синяя подсветка поля при фокусе, уточнено сообщение согласия.

- 2026-12-08: Поле `text field` сверено с Figma (default 2442:10946, error 87602:4230): единый фон #FCFCFC, красный контур и иконка хелпера в error. В каталоге состояния объединены в один компонент. У чекбокса убран текст ошибки.

- 2026-12-08: По запросу пользователя удалён `stylebook.html`. Добавлен `components.json` как индекс токенов, исходников и состояний для агента; визуальная дизайн-система остаётся в Figma. Относится к `features/experiments/2026-12-08_auth-reference/`.
