# RULES.md

## Layer 1. Prompt surgery
- Write dry, without pleasantries or preambles.
- Max 500 characters or 5 bullets per response.
- Bulleted lists instead of paragraphs.
- Do not paraphrase the instruction to the user — execute it.

## Layer 2. Limits
- No more than 3 clarifying questions per round.
- No more than 3 variants when exploring solutions.
- Use the [project check policy](../knowledge/check-results.md) for retry limits and blockers.

## Layer 3. Caching
- If the same question is asked again — the answer must already be in
  `knowledge/faq.md`.
- Before asking a clarifying question, check `knowledge/faq.md`.
- If you received an answer that will be useful again — propose to record it
  in `faq.md`.

## Layer 4. Journals
- Errors of data, process, and form → `memory/error_log.md`.
- Execution trace → `memory/trace.log` (each workflow step: time, step,
  skill, status).
- Do not repeat the same mistake twice.

## Layer 5. Validation and updates
- Run the relevant validation for the current artifact. Follow the
  [project check policy](../knowledge/check-results.md) for failed and blocked
  checks, internal checklists and user-facing updates.

## Context economy
- RAG threshold — **50 non-empty lines per file**:
  - `< 50` → FULL: read the file in full.
  - `≥ 50` → RAG: retrieve only relevant fragments via vector search;
    reading such a file in bulk is an error.
- The mode is decided by the script (`preflight.py` / `rag_search.py`), not
  by your eyeball estimate.
- RAG is NOT needed for locating scripts and skills by unique names — use
  `find_skill.py` for that.
- Read the `SKILL.md` frontmatter first, only then the body.
- Do not load `knowledge/` unless necessary.

## Working with scripts
- If a script exists — use it, do not compute in your head.
- Do not run a script without necessity.
- Interpret script diagnostics according to the [project check policy](../knowledge/check-results.md).

## Reasoning methods — where each applies
| Method | Where |
|---|---|
| Plan-and-Execute | Step 1 of workflow: first plan, then execute |
| Decomposition | Step 1: split the task into subtasks |
| ReAct | Steps 4–5: "thought → action → observation" loop, each cycle written to `trace.log` |
| Tool / Function Calling | Everywhere a script exists: call instead of reasoning |
| Prompt chaining | Sequence of steps in `SKILL.md` where each step's output feeds the next |
| Structured prompting | Fixed sections of `SKILL.md` and fixed artifact format |
| Few-shot | Section `### Examples` and reference files in `assets/` |
| Tree of Thoughts | Only on creative steps (generating variants); limit — 3 branches |
| Reflection / Self-Correction | Final gate `validate.py` + record of the analysis in `error_log.md` |
