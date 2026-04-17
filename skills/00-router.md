# Skill: Router

## Goal
Choose the smallest set of skills needed for the current task.

## Decision tree

- New source added:
  - `01-ingest-source`
  - `02-update-page`
  - `03-maintain-links`
  - `07-manage-index-log`
- Question about existing knowledge:
  - `04-answer-query`
  - maybe `05-file-insight`
  - `07-manage-index-log` only if the wiki changed
- Wiki health check:
  - `06-lint-wiki`
  - `08-propose-next-work`
  - `07-manage-index-log`
- Targeted page refinement:
  - `02-update-page`
  - `03-maintain-links`
  - `07-manage-index-log`

## Rules

- Do not load all skills by default.
- Prefer 2-4 relevant skills.
- Read `wiki/index.md` first for orientation.
- Use QMD before opening many wiki pages.
- Re-route if the task changes mid-flight.
