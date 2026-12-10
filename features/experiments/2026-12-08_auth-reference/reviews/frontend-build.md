# Фактическая сборка перед UX: Вход в личный кабинет

Built SHA-256: 19329bd90bcdf8a7ca61711cd707ea577855131d2596d461abf85b292ae24088

## Source
- Кандидат: features/main/index.html
- Снимок: features/experiments/2026-12-08_auth-reference/prototype/index.html
- Справочные материалы: brief.md и reviews/reference-integrated.md в этой задаче.
- Запись сделана по фактически прочитанной существующей сборке перед UX; не является задним числом отчётом о её создании.

## Component hierarchy
Основной landmark main → карточка входа → нативная форма и элементы управления.

## Design-system mapping
- auth-button: .ds-auth-button; запись components/auth-button.html / components/auth.css в локальном реестре. Наличие класса не доказывает полное совпадение.
- auth-field: .ds-auth-field, .ds-auth-field__control, .ds-auth-field__input, .ds-auth-field__password; запись components/auth-field.html / components/auth.css в локальном реестре. Наличие класса не доказывает полное совпадение.
- auth-checkbox: .ds-auth-checkbox, .ds-auth-checkbox__box, .ds-auth-checkbox__text; запись components/auth-checkbox.html / components/auth.css в локальном реестре. Наличие класса не доказывает полное совпадение.
- auth-link: .ds-auth-link; запись components/auth-link.html / components/auth.css в локальном реестре. Наличие класса не доказывает полное совпадение.

## Layout decisions
Самостоятельный HTML-прототип со встроенными стилями; Montserrat подключается из Google Fonts. Изменения вёрстки на этом шаге не делались.

## Verification
Проверены байтовое совпадение продуктовой страницы и датированного снимка и SHA-256. Живая Figma, пиксельное совпадение и браузерные состояния в рамках этой записи не проверялись.

## Audit handoff
Исходная версия перед UX. Если текст изменится, итоговый аудит должен проверять новый хеш; связь версий хранится в записи UX.
