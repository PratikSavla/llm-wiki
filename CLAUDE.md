# CLAUDE.md

Follow `AGENTS.md` as the primary project guide.

## Workflow

1. Open `AGENTS.md`.
2. Open `skills/00-router.md`.
3. Load only the skill files required for the current task.
4. Read `wiki/index.md`.
5. Use QMD to identify the smallest relevant set of pages.
6. Read those pages before editing.
7. Make minimal, traceable edits.
8. Update `wiki/index.md` and `wiki/log.md` when required.
9. Run `qmd update` after meaningful wiki changes.

## Tool usage

- Use QMD as the default local retrieval tool.
- Prefer reading the index before scanning many pages.
- Use scripts in `scripts/` only when they help; QMD is the primary search path.

## Editing behavior

- Avoid rewriting large sections unless necessary.
- Keep markdown human-readable.
- Preserve frontmatter if present.
- Show the user what changed at a high level.
