# Week 1: LLM fundamentals and structured extraction

[Roadmap](../../ROADMAP.md) · [Progress](../../PROGRESS.md) · [API implementation](../../src/fde_lab/main.py) · [Schema and baseline](../../src/fde_lab/extraction.py)

## Customer problem

A platform team receives vague change requests. Engineers lose time asking which service is affected, who owns it and what problem needs solving. Our first product slice turns a request into a reviewable record. It does not authorize or implement a change.

Proposed hypothesis: structured intake reduces clarification time. Measure ten real permitted examples before claiming any savings. For now use synthetic examples only.

## How to take this week

Work the lessons in order. Each file teaches first, then asks a checkpoint (write in PROGRESS.md or confirm with a tutor — there is no published answer key), then any hands-on steps.

| Order | Lesson | Focus |
|---|---|---|
| 1 | [01 — Concepts](01-concepts.md) | Tokens, context vs API limits, sampling, structured outputs |
| 2 | [02 — Schema and trust](02-schema-and-trust.md) | Contract, validity vs accuracy, HTTP failure classes |
| 3 | [03 — Baseline lab](03-baseline-lab.md) | Setup, missing/invalid/conflict, tests |
| 4 | [04 — Semantic comparison](04-semantic-comparison.md) | Dual labelling, optional live compare or blocker |
| 5 | [05 — Discovery and reflect](05-discovery-and-reflect.md) | Hypothesis, measurement plan, reflection |

Do not mark Week 1 complete until the completion gate below has evidence.

## Timebox (~9 hours)

| Block | Lesson(s) | Evidence |
|---|---|---|
| Learn ~2h | 01, 02 | Checkpoint notes on limits, schema, validity vs accuracy, HTTP classes |
| Build ~4h | 03 | Passing setup/tests, demo of happy path and failures |
| Evaluate ~1h | 04 | Dual-labelled seed cases; live comparison table or explicit blocker |
| Customer ~1h | 05 | Hypothesis and measurement plan (or labelled role-play) |
| Reflect ~1h | 05 | Failure shown; production gap explained in PROGRESS.md |

## Completion gate

- All tests/lint/format checks pass; demonstrate one happy path and three failures.
- Three additional independently labelled cases and a short baseline/LLM comparison (or explicit live-access blocker).
- Explain schema validity versus factual accuracy; unknown versus invalid versus conflicting information; 422 versus 502/503/504.
- A discovery hypothesis and measurement plan, without fabricated customer results.

## Stretch only after completion

Add evidence spans and manually verify each extracted fact against source text. Design that contract before implementation. Do not add a database, RAG or an agent framework this week.
