# Knowledge Base — project level

[Оглавление действующих правил](knowledge_base.md).
Не дублируй проектные правила в скиллах; детали одного навыка остаются на его уровне.

Accumulated rules, patterns, canonical wordings and positive examples that
the agent must respect on every run.

## For the agent
1. Read the knowledge base before starting a task. The read mode (FULL/RAG)
   is decided by `preflight.py` — see `core/rules.md`.
2. Rules here override your defaults. If a rule contradicts your first
   impulse — follow the rule.
3. If the user asks for something already described here as a rule — do not
   re-ask, just apply it.
4. If the user says "remember for the future", "always do this", "this is a
   rule" — draft an entry using the template below and offer to add it. Do
   not write silently.
5. If rules contradict each other or look outdated — tell the user and
   clarify, do not guess.

## For the user
- This is for things the agent must apply every time: terminology, formats,
  question style, canonical examples, delivery style.
- Formulate as one bullet: rule → why → how to apply.
- Mark outdated entries as `[obsolete — replaced by: <link>]`.

## Entry template

### <short rule name>
**Rule:** <one phrase — do or don't>
**Why:** <past case, preference, project constraint>
**How to apply:** <when it fires, which workflow step it belongs to>
**Example:** <short positive example or link to assets/>
**Date:** YYYY-MM-DD

New entries go on top. Group by `##` sections; add a new section when a new
topic appears.
