# Skill: Ingest Source

## Goal
Convert one raw source into durable wiki knowledge.

## Inputs
- one file from `raw/`
- existing related wiki pages
- `wiki/index.md`

## Steps
1. Read the source.
2. Extract key claims, entities, concepts, dates, and open questions.
3. Create or update a source summary page.
4. Identify affected wiki pages.
5. Update those pages with new information.
6. Record contradictions or superseded claims explicitly.
7. Hand off to link maintenance and index/log maintenance.

## Outputs
- source summary page
- updated wiki pages

## Guardrails
- Do not paraphrase away uncertainty.
- Do not merge unrelated concepts into one page.
- Prefer explicit source references.
