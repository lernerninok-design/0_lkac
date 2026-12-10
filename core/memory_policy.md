# Two levels of project knowledge and memory

1. Read `AGENTS.md`, the linear `core/workflow.md` and the relevant links in
   `knowledge/knowledge_base.md`. Then load the active skill's own materials.
2. **Project practices** live in top-level `knowledge/`. **Skill-specific
   practices** live in `skills/<skill>/knowledge/`. Link to the project rule
   instead of restating it or overriding it in a skill.
3. **Project-wide audits, decisions and incidents** live in top-level
   `memory/`. **Skill-specific incidents** live in
   `skills/<skill>/memory/error_log.md`. Keep historical evidence and link
   the current rule; historical records do not override current knowledge.
4. Log actual actions and results in `memory/trace.log` using
   `core/schemas/trace_entry.schema.json`. Use `core/schemas/error_entry.schema.json`
   for project incident records. Do not invent past executions.
5. Only change agreed project rules with user authorization. Keep core
   limited to the workflow, routing and guardrails. Do not delete historical
   records without a command; mark obsolete ones and point to replacements.
