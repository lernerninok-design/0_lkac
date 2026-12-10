# Фактическая сборка перед UX: Моё обучение

Built SHA-256: b321c153b609387d38b2b89bd6723813bf6f02e62acf22ae32a4e10e2b4c47ba

## Source
- Кандидат: features/main/learning-entry.html
- Снимок: features/experiments/2026-12-09_learning-entry/prototype/index.html
- Справочные материалы: brief.md и reviews/reference-integrated.md в этой задаче.
- Запись сделана по фактически прочитанной существующей сборке перед UX; не является задним числом отчётом о её создании.

## Component hierarchy
Верхняя панель → боковая навигация и main → текущий курс, достижения, мероприятия и рекомендации. Повторяемые карточки мероприятий и рекомендаций используют HTML-шаблоны.

## Design-system mapping
- sidebar: .ds-sidebar, .ds-sidebar[data-sidebar-state="collapsed"], .ds-sidebar__collapse-btn, .ds-sidebar__submenu; запись components/sidebar.html / components/sidebar.css в локальном реестре. Наличие класса не доказывает полное совпадение.
- sidebar-button: .ds-sidebar__item, .ds-sidebar__item[data-selected="true"], .ds-sidebar__item:hover, .ds-sidebar__item:active; запись components/sidebar.html / components/sidebar.css в локальном реестре. Наличие класса не доказывает полное совпадение.
- mobile-app-promo: .ds-sidebar__promo, .ds-sidebar__promo:hover, .ds-sidebar__phone, .ds-sidebar__smartphone; запись components/sidebar.html / components/sidebar.css в локальном реестре. Наличие класса не доказывает полное совпадение.
- sidebar-logo: .ds-sidebar__logo; запись components/sidebar.html / components/sidebar.css в локальном реестре. Наличие класса не доказывает полное совпадение.
- bonus: .ds-bonus, .ds-bonus__icon, .ds-bonus__details, .ds-bonus__title; запись components/bonus.html / components/bonus.css в локальном реестре. Наличие класса не доказывает полное совпадение.
- webinar-card: .ds-webinar-card, .ds-webinar-card__content, .ds-webinar-card__tags, .ds-webinar-card__copy; запись components/webinar-card.html / components/webinar-card.css в локальном реестре. Наличие класса не доказывает полное совпадение.
- program-card: .ds-program-card, .ds-program-card__media, .ds-program-card__body, .ds-program-card__category--solid; запись components/program-card.html / components/program-card.css в локальном реестре. Наличие класса не доказывает полное совпадение.
- event-chip: .ds-event-chip, .ds-event-chip__icon; запись components/event-chip.html / components/event-chip.css в локальном реестре. Наличие класса не доказывает полное совпадение.

## Layout decisions
Самостоятельный HTML-прототип со встроенными стилями; Montserrat подключается из Google Fonts. Изменения вёрстки на этом шаге не делались.

## Verification
Проверены байтовое совпадение продуктовой страницы и датированного снимка и SHA-256. Живая Figma, пиксельное совпадение и браузерные состояния в рамках этой записи не проверялись.

## Audit handoff
Исходная версия перед UX. Если текст изменится, итоговый аудит должен проверять новый хеш; связь версий хранится в записи UX.
