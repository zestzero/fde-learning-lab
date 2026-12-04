# Week 2: Reliable LLM applications

[Roadmap](../../ROADMAP.md) · [Progress](../../PROGRESS.md) · [Release gates](../../docs/release-criteria.md)

## Outcome
Reliable intake service with observable provider behavior.

## Learn — 2 hours
Prompt versions, provider boundaries, retry budgets, token/cost accounting, caching and streaming trade-offs.

Use the primary references in [resources](../../docs/resources.md). Record the provider/library version and date when experimenting; the curriculum does not require every framework in the original discussion.

## Build — 4 hours
Add a versioned prompt and provider contract; capture latency, usage and sanitized error categories without source text. Compare 20 synthetic examples.

## Evaluate — 1 hour
All contract tests pass; report exact-match accuracy, failures, p50/p95 latency and cost with sample size/model/date.

## Customer practice — 1 hour
Present one useful workflow and one failure to a stakeholder without technical jargon.

## Reflect and show evidence — 1 hour
Deliver: Prompt changelog, per-request cost table and a customer demo.

Commit the implementation and evidence; add links to the progress tracker. Write a five-sentence note: customer problem, decision, result, failure, next step. Treat targets as proposed acceptance criteria until validated with a customer. If the gate fails, record the gap before proceeding; never relabel an incomplete control as production-ready.
