# llm-wiki-skills

A portable, skills-first implementation of the LLM Wiki pattern, updated to use **QMD** as the required local search layer.

This project turns the core idea from Andrej Karpathy's **LLM Wiki** gist into a reusable repo that works across AI coding tools such as Claude Code, Codex, and Cursor.

Instead of one huge instruction file, this repo splits behavior into small, focused skills that agents can discover and follow:

- ingest a source
- update wiki pages
- maintain links and metadata
- answer a query from the wiki with QMD
- file useful outputs back into the wiki
- lint the wiki for contradictions, staleness, and gaps

## Why this shape

The original pattern relies on three layers: immutable raw sources, an LLM-maintained markdown wiki, and a schema/instruction layer that teaches the agent how to maintain it. This repo keeps that model, but makes the schema modular and easier to reuse across tools.

## QMD is required

This repo assumes `qmd` is installed and available on `PATH`.

Use:

```bash
bun install -g @tobilu/qmd
```

Then register your wiki as a QMD collection:

```bash
qmd collection add ./wiki --name wiki
qmd context add qmd://wiki "Project wiki pages maintained by the agent"
qmd update
```

After meaningful wiki changes, refresh the collection:

```bash
qmd update
```

## Layout

```text
.
├── AGENTS.md                  # Tool-agnostic primary entrypoint
├── CLAUDE.md                  # Claude Code adapter
├── .cursor/rules/
│   ├── wiki-core.mdc          # Cursor adapter
│   └── wiki-skills.mdc
├── skills/
│   ├── 00-router.md
│   ├── 01-ingest-source.md
│   ├── 02-update-page.md
│   ├── 03-maintain-links.md
│   ├── 04-answer-query.md
│   ├── 05-file-insight.md
│   ├── 06-lint-wiki.md
│   ├── 07-manage-index-log.md
│   └── 08-propose-next-work.md
├── templates/
│   ├── page.md
│   ├── source-summary.md
│   ├── log-entry.md
│   └── index-section.md
├── scripts/
│   ├── wiki_check.py
│   └── qmd_query.sh
└── examples/wiki/
    ├── raw/
    ├── sessions/
    └── wiki/
```

## How agents should use it

1. Read `AGENTS.md`.
2. Identify the task type.
3. Read `skills/00-router.md`.
4. Open only the relevant skill files for the task.
5. Use QMD to find the smallest useful set of wiki pages.
6. Execute the workflow.
7. Update the wiki, `index.md`, and `log.md` when needed.
8. Run `qmd update` after meaningful wiki changes.

This keeps context lean and avoids a giant monolithic prompt.

## Recommended task mapping

- **New source arrives** → `01-ingest-source`, `02-update-page`, `03-maintain-links`, `07-manage-index-log`
- **User asks a question** → `04-answer-query`, optionally `05-file-insight`, then `07-manage-index-log`
- **Periodic maintenance** → `06-lint-wiki`, `08-propose-next-work`, then `07-manage-index-log`

## Minimal wiki conventions

- Raw sources are immutable.
- Wiki pages are markdown owned by the agent.
- Every wiki page should have:
  - title
  - short summary
  - updated date
  - source references where applicable
  - links to related pages
- `wiki/index.md` is the catalog.
- `wiki/log.md` is append-only.

## QMD query pattern

For most tasks, agents should:

1. read `wiki/index.md`
2. run a focused QMD query over the wiki collection
3. open only the highest-signal pages
4. synthesize or edit
5. run `qmd update` if the wiki changed

Example shell usage:

```bash
qmd query "discovery managed labels vs DAC integration labels"
```

For richer agent workflows, prefer structured queries and the QMD MCP server where supported.

## Suggested usage examples

### Claude Code
Point Claude Code at this repo and ask it to follow `CLAUDE.md`.

### Codex
Open the repo and let the agent read `AGENTS.md`.

### Cursor
Keep the `.cursor/rules/*.mdc` files in the repository so the agent gets persistent guidance.

## Other implementation options

### Option A — skills + QMD CLI
Keep everything as markdown skills plus QMD on the command line.

Best when:
- you want maximum portability
- you mostly work with markdown
- you want minimal setup

### Option B — skills + QMD MCP
Keep the same skills, but expose QMD through its MCP server so the agent gets a native search tool instead of shelling out.

Best when:
- the wiki becomes large
- you want hybrid keyword + semantic search
- you want stricter tool boundaries
- your coding agent supports MCP well

### Option C — skills + review pipeline
Add a review stage where the agent writes proposed wiki changes to a staging area before promotion.

Best when:
- multiple humans or agents collaborate
- the wiki is used for team knowledge or regulated workflows

### Option D — evented knowledge compiler
Ingest sources through a watcher or queue and let an agent process them into the wiki continuously.

Best when:
- you ingest many sources
- you want near-automatic wiki maintenance
- you can tolerate more infra complexity

## Design choices in this repo

- Skills are small and task-oriented.
- The router skill reduces unnecessary context loading.
- QMD is the default retrieval layer.
- Templates keep page structure consistent.
- Adapters are thin so one repo works across multiple agent tools.

## Getting started

1. Copy this repo.
2. Install QMD with `bun install -g @tobilu/qmd`.
3. Put sources in `examples/wiki/raw/` or your own `raw/` directory.
4. Start the agent with `AGENTS.md`.
5. Register `./wiki` as a QMD collection.
6. Ask the agent to ingest one source.
7. Run `qmd update`.
8. Review the resulting wiki pages, index, and log.
9. Evolve the skills as your domain matures.
