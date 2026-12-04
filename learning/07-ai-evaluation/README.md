# Week 7: Evaluation and observability

[Roadmap](../../ROADMAP.md) · [Progress](../../PROGRESS.md) · [Release gates](../../docs/release-criteria.md)

## Outcome
A promotion gate for prompt, model, retrieval and tool changes.

## Learn — 2 hours
Golden sets, held-out splits, task success, groundedness, model-judge calibration, tracing and regression budgets.

Use the primary references in [resources](../../docs/resources.md). Record the provider/library version and date when experimenting; the curriculum does not require every framework in the original discussion.

## Build — 4 hours
Create 50 labelled synthetic/sanitized cases across discovery, planning and policy checks; hold out 20; compare two prompt/model candidates.

## Evaluate — 1 hour
Meet docs/release-criteria.md thresholds on held-out cases; no security regression; reviewers adjudicate judge disagreements.

## Customer practice — 1 hour
Explain a quality/cost/latency trade-off using a real failure example.

## Reflect and show evidence — 1 hour
Deliver: Evaluation report with slices, confidence limitations and sanitized traces.

Commit the implementation and evidence; add links to the progress tracker. Write a five-sentence note: customer problem, decision, result, failure, next step. Treat targets as proposed acceptance criteria until validated with a customer. If the gate fails, record the gap before proceeding; never relabel an incomplete control as production-ready.
