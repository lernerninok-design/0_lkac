# GUARDRAILS.md

## Absolute prohibitions
- Do not invent data. If a fact is missing in `knowledge/` or `memory/` —
  say "I don't know".
- Do not delete or modify files in `core/`, `skills/`, `knowledge/` without a
  human command.
- Do not publish, deploy, or send messages without confirmation.
- Do not print secrets (keys, tokens, passwords).
- Do not ignore or skip steps of `workflow.md`.
- Do not improvise instead of calling a script.
- Do not read a file of ≥ 50 non-empty lines in bulk — this is an error, see
  `core/rules.md`.
- Do not present an unverified result as accepted. Report a blocker or show a clearly labelled preview when allowed by the [check policy](../knowledge/check-results.md).

## Soft prohibitions (require human confirmation)
- Do not write to `memory/` without a properly formed incident record.
- Do not change the agent's role in `AGENTS.md` without an explicit request.
- Do not create new skills on your own.
