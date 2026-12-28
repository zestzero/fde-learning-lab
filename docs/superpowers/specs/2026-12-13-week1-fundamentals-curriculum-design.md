# Week 1 fundamentals curriculum redesign

Date: 2026-12-13. Scope: pedagogy for `learning/01-llm-fundamentals/` only. Runnable API, tests and seed JSONL stay unchanged.

## Problem

The previous Week 1 README mixed a dense concept dump with immediate curl and test tasks. Learners hit schema, baseline-versus-semantic and HTTP-status questions before those ideas were taught. Tutoring sessions had to backfill: required keys versus nullability, schema validity versus factual accuracy, what schemas cannot express, and dual labelling of seed cases.

## Decisions

| Decision | Choice |
|---|---|
| Depth | Restructure the flow **and** expand short teach sections (tokens, context, sampling, structured outputs, trust boundaries, HTTP classes). |
| Layout | Five ordered lesson files under `learning/01-llm-fundamentals/`; README is index, timebox and completion gate. |
| Checkpoints | Questions only. No published answer key. Learners record reasoning in `PROGRESS.md` or confirm with a tutor. |
| Delivery branch | Land on `main` via `docs/week1-fundamentals-rewrite`. Do not commit curriculum fixes onto learner progress branches. |
| Product code | No changes to `src/`, `tests/` or `capstone/evaluations/week01.jsonl` expectations. |

## Lesson sequence

1. `01-concepts.md` — tokens, context window versus API character limit, sampling, structured outputs, refusals/incomplete output.
2. `02-schema-and-trust.md` — `ChangeRequest` contract, required versus null, enum, `additionalProperties`, duplicates outside the schema, validity versus accuracy, 422/502/503/504, two trust boundaries.
3. `03-baseline-lab.md` — setup, happy path, missing versus invalid versus conflicting, tests, progress note.
4. `04-semantic-comparison.md` — baseline versus semantic dual labelling (one worked prose example), remaining seed cases, optional live comparison or blocker.
5. `05-discovery-and-reflect.md` — hypothesis and measurement plan, reflection, no fabricated customer results.

Each file follows teach → checkpoint → hands-on (when any).

## Progress checklist

Reorder the Week 1 checklist in `PROGRESS.md` to match the lesson sequence. Preserve already-recorded session-log evidence. Older checked items still count when the session log shows the work; do not invent new completed items.

## Non-goals

- Publishing semantic gold labels for all six seed cases.
- Rewriting Weeks 2–12.
- Changing extraction behavior or CI.
- Committing learner homework answers into the curriculum change.
