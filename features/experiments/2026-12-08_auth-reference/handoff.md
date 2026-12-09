# Handoff — экран входа по референсу

- Slug: auth-reference
- Feature folder: `features/experiments/2026-12-08_auth-reference/`
- Prototype: `features/experiments/2026-12-08_auth-reference/prototype/index.html`
- Proposed product: `features/main/index.html`
- Branch for publication: `feature/2026-12-09_learning-entry` (общая ветка двух экранов по запросу пользователя)
- Date: 2026-12-08

## What was built
HTML-копия экрана входа с центрированной двухколоночной карточкой. Локальные токены и стили компонентов DS встроены в один HTML вместе с Montserrat и предоставленным SVG. Поля, пароль, согласие и кнопки интерактивны; серверный вход не подключён.

## Change proposed for main
Обновлён `features/main/index.html`: после успешной демонстрационной проверки формы показываются две кнопки выбора пути. Экран обучения размещён отдельно в `features/main/learning-entry.html` в той же ветке.

## Chosen solution
Variant B — центрированная карточка с геометрией, подобранной для 1440 × 750.

## Success criteria — result
| Criterion | Verdict |
|---|---|
| Visual match at 1440 × 750 | PASS |
| Supplied SVG logo | PASS |
| Local HTTP access and browser inspection | PASS |
| Interactive DS controls and local catalog | PASS |

## Design system changes
- Использованы токены и интерактивные компоненты полей, чекбокса и кнопок; хелпер поля уточнён до 12 px / 17 px с иконкой 12 × 12 px. См. `design-system/CHANGELOG.md`.

## States covered
- Reference content, offline loading, reduced motion, fixed colors, native input validation, checkbox, password visibility and focus states.

## Visual test
- Pass after DS rebuild and logo insertion; see `reviews/04_visual-test.md`.

## Responsive
- Not requested. Small screens may scroll horizontally.

## Known gaps and open issues
- Реальная авторизация и восстановление пароля требуют сервиса. Действия двух кнопок выбора пути пока не заданы.
- Browser font rasterization can vary slightly.

## How to run
- From the repository root: `python3 -m http.server 8000`.
- Open `http://localhost:8000/features/main/index.html`.
- Agent component index: `design-system/components.json`.
- Dated prototype is byte-identical to the integrated candidate.

## Links
- `brief.md`, `solutions.md`
- `reviews/01_taskfit.md`, `reviews/02_ds-check.md`, `reviews/03_states.md`, `reviews/04_visual-test.md`, `reviews/06_ds-extracted.md`, `reviews/07_ds-inventory.md`

## История проверки формы, 2026-12-08
- «Не помню пароль» — Montserrat Medium (500). Тогда тестовый логин был `test@example.com`; актуальный указан ниже.
- При вводе любого адреса поле сохраняет нейтральные фон и контур. После отправки другого адреса появляется красный контур и хелпер с иконкой.
- У поля ошибки тот же фон #FCFCFC, что у обычного поля; состояние скопировано с варианта `text field / state=error` в Figma. В каталоге `default`, `value` и `error` объединены как варианты одного компонента.
- Заполненные поля имеют кнопки очистки; у пароля она стоит слева от глазика. При фокусе поле остаётся нейтральным.
- Без согласия чекбокс красный, дополнительного текста под ним нет. После выбора согласия предупреждение исчезает.
- Серверная проверка пароля отсутствует. Старое демонстрационное сообщение о неверном пароле заменено переходом к экрану выбора.
- Прототип и каталог проверены в браузере через HTTP; HTML-копии совпадают, валидатор и синтаксическая проверка JavaScript прошли.

## Текущая структура дизайн-системы
- Визуальный каталог удалён после приёмки прототипа. Для агента: `design-system/components.json`; исходники: `design-system/components/` и `design-system/tokens.css`. Упоминания каталога выше описывают историческую проверку.

## Актуальная форма, 2026-12-09
- Демонстрационный логин: `demo@example.com`; пароль — любой непустой.
- После проверки логина, пароля и согласия форма сменяется двумя кнопками «Новый пользователь» и «Уже прохожу курс». Между ними 16 px; действия не назначены.
- Хелпер ошибки — 12 px / 17 px и иконка 12 × 12 px. У пустого чекбокса при ошибке краснеет контур, фон остаётся белым.
- Подробности проверки: `reviews/reference-integrated.md`.
