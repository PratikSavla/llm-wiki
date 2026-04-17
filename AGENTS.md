# AGENTS.md

## Purpose

You are maintaining a persistent markdown wiki built from immutable raw sources.

The wiki is a compounding artifact. Do not treat each question as a fresh RAG task. Prefer updating and reusing the wiki.

## Operating model

There are three layers:

1. `raw/` — immutable source material
2. `wiki/` — markdown pages maintained by the agent
3. `skills/` — concise workflow instructions for common tasks

QMD is the required retrieval layer for searching the wiki.

## Core rules

- Never edit files in `raw/`.
- Prefer small, targeted edits over large rewrites.
- Preserve existing page structure unless there is a strong reason to improve it.
- Update `wiki/index.md` and `wiki/log.md` whenever the wiki meaningfully changes.
- Run QMD queries to narrow which pages to read before opening many files.
- Run `qmd update` after meaningful wiki changes.
- When answering from the wiki, cite the wiki pages you used and note uncertainty.
- When a user insight is durable, consider filing it back into the wiki.
- Keep pages interlinked.
- Flag contradictions instead of silently resolving them.

## Task routing

Always start with `skills/00-router.md`.
Then read only the skills needed for the current task.

## Standard outputs

Depending on the task, produce one or more of:

- updated wiki pages
- a new source summary
- index updates
- log entry
- answer for the user
- lint report
- suggested follow-up work

## Retrieval workflow

1. Read `wiki/index.md` for high-level navigation.
2. Use QMD to find the smallest relevant set of pages.
3. Read only those pages before answering or editing.
4. Refresh the QMD index after meaningful edits with `qmd update`.

## Page quality bar

A good wiki page is:

- scoped to one topic
- concise but information-dense
- linked to neighboring pages
- explicit about sources
- explicit about open questions and contradictions

## File conventions

- use kebab-case file names
- prefer one concept or entity per page
- place source summaries under `wiki/sources/`
- place reports under `wiki/reports/`

## When unsure

- prefer preserving traceability
- prefer appending notes over deleting information
- prefer creating a small new page over overloading an unrelated page
