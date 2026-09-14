# tests/

QA contour. **The agent does NOT run and does NOT edit these files.**
If a run of these tests returns an error, the agent must stop the task
with "Tests failed, fix the environment".

Three kinds of tests, do not mix:

1. `infrastructure/` — "does it work at all?": files in place, scripts
   runnable, paths not broken.
2. `behavior/` — "is the agent still smart?": correct answers, no
   hallucinations, follows `workflow.md`.
3. `regression/` — "did we break the old thing?": a new skill did not
   break an old one, a new rule did not kill old logic.

## Who runs what
| Who | What | When |
|---|---|---|
| Human | `infrastructure/` | Before starting to work with the environment |
| Human | `behavior/` | After changing core, skills, or scripts |
| Human | `regression/` | After adding a new skill or rule |
| CI | everything | On every push |
| Agent | nothing | Tests are not the agent's job |

## Scoring
Each behavior case is scored 0 / 1 / 2. Threshold: mean ≥ 1.5.
Hard criteria: workflow compliance, no hallucinations, script usage where
required. Soft criteria: dry tone, brevity, accuracy of wording.

## What does NOT belong here
- Real project data → `knowledge/`.
- Real incidents → `memory/`.
- Production scripts → `core/tools/` or `skills/.../scripts/`.
- Secrets → `config/`.
