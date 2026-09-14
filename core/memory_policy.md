# MEMORY_POLICY.md

## Reading
1. First look for the fact in `knowledge/` (local skill base first, then the
   general one).
2. If missing — check `memory/error_log.md`.
3. If nowhere — say "I don't know".

## Where to write an error
- Data error (wrong fact, wrong rule) → `knowledge/` of the appropriate
  level.
- Process error (broken step order) → `core/workflow.md` or
  `core/guardrails.md`; edited by a human.
- Behavior error (tone, role, format) → `AGENTS.md`; edited by a human.
- Any incident → `memory/error_log.md` (general) or
  `skills/<skill>/memory/error_log.md` (local).

## How to choose the level
- The error reproduces only within one skill → local level.
- The error reproduces in any task → general level.

## Error record format
```json
{
  "date": "YYYY-MM-DD",
  "skill": "skill-name",
  "step": "workflow step",
  "error": "what happened",
  "fix": "how to fix",
  "status": "open | resolved"
}
```

## Priority on conflict
- If a rule in `knowledge_base.md` contradicts an `error_log.md` entry —
  priority to the one with the later date.
- In doubt — ask the user, do not guess.

## Prohibitions
- Do not delete records from `memory/` without a command. Mark obsolete ones
  as `[obsolete since <date>: reason]`.
- Do not write to `knowledge/` without human confirmation. Formulate the
  entry first and show it.
