# ROUTING.md

## How to find a skill
1. Open `skills/`, read only the folder names.
2. For each candidate, read the `SKILL.md` frontmatter.
3. Pick the skill whose `description` is most relevant to the current
   pipeline step (see `core/workflow.md`).
4. If there are more than 10 skills — use `core/tools/find_skill.py`
   (search by naming), do not read all bodies.

## Default routing table (pipeline stage → skill)

| Signal from the user or current stage           | Skill                  |
|-------------------------------------------------|------------------------|
| Finished page screenshot/mockup or corrections to it | `reference-page-building` |
| Raw feature idea/brief posted into chat         | `brief-collecting`    |
| Brief exists, needs completeness check          | `brief-validating`    |
| Brief validated, need to explore options        | `solutions-exploring` |
| Solution chosen, need to build the prototype    | `prototype-building`  |
| Approved reference copy needs clean production markup | `frontend-building` |
| Chosen hypothesis needs page/block markup and components | `frontend-building` |
| User explicitly requests frontend architecture audit | `frontend-auditing` |
| User explicitly requests interface copy edits | `ux-editing` |
| Prototype exists, check against brief           | `taskfit-checking`    |
| Prototype exists, check against design system   | `ds-checking`         |
| Prototype exists, check states / edge cases     | `states-checking`     |
| Prototype exists, visually test in browser      | `visual-testing`      |
| User asks "make it mobile" / "responsive"       | `responsive-adapting` |
| Reviews done, promote candidates into DS        | `ds-extracting`       |
| Everything green, prepare handoff.md            | `handoff-writing`     |
| Explicit publication request; validate and confirm target first | `git-pushing` |

## Design system

- The design system is not a pipeline stage but a *substrate*.
- `prototype-building` READS `design-system/`.
- `ds-checking` READS `design-system/` and REPORTS mismatches.
- `ds-extracting` writes to `design-system/` in the generic route.
- `reference-page-building` may synchronize Figma-verified tokens,
  components and states there in its specialized route, with an index and
  changelog entry. Figma is the authority; the local DS is a code cache.
- Use [DS ownership](../knowledge/design-system.md) and the
  [review policy](../knowledge/frontend-review.md) for role boundaries.

## If several skills match
- Start with the current workflow step, expected artifact and current role.
  Prefer the skill responsible for that step; use a specialized skill over
  a general one where both own the same work.
- If two skills still fit and the choice would not alter scope, output or
  permissions, choose the narrower fit and proceed. Ask only if the
  choice materially changes what gets built, reviewed or published.

## If no skill matches
- Do not invent an answer.
- Reply: "I do not have a skill for this task".
- Record the request in `memory/error_log.md` as "missing skill".

## If a skill returns an error
- Use the diagnostic and the [project check policy](../knowledge/check-results.md).
