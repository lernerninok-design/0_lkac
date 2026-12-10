# Error Log — project level

## Общая история проекта
- [Аудит от 10 декабря 2026](AUDIT-2026-12-10.md) — проблемы, решения и статусы исправлений.
- `error_log.md` — общие инциденты; в скиллах ведутся отдельные журналы.
- `trace.log` — действия и их исходы, а не правила.
- Действующие правила: [knowledge](../knowledge/knowledge_base.md).

Incident journal. Purpose: the same mistake never repeats.
`knowledge_base.md` says "how to do it"; `error_log.md` says "how NOT to
do it and why".

## For the agent
1. Read the journal right after the knowledge base, before starting work.
   The read mode is decided by `preflight.py`.
2. Before an action that repeats a pattern from the journal (same type of
   section, question, operation) — verify you are not committing the
   described error again.
3. When the user points to an error ("not like this", "stop, you did it
   again", "this is wrong") — after fixing, draft a record and show it to
   the user. Do not write silently.
4. Do not delete records on your own. Mark obsolete ones as
   `[obsolete since <date>: reason]`; keep the text — the historical
   mistake is useful too.
5. A memory entry is evidence, not a rule. Follow current project knowledge; if in doubt, ask.

## For the user
- Errors and their analyses go here; wishes and rules go to
  `knowledge_base.md`.
- The more concrete the symptom, the more useful the record.

## Entry template

### <YYYY-MM-DD> — <short error title>
**What happened:** <the actual wrong action of the agent>
**How it should be:** <what should have happened instead>
**How to prevent:** <the signal by which the agent will recognize this
situation next time>
**Related rules:** <bullet in `knowledge_base.md` or a proposal to add one>

New entries go on top.
