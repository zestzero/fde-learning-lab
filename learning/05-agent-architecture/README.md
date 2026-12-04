# Week 5: Safe agent architecture

[Roadmap](../../ROADMAP.md) · [Progress](../../PROGRESS.md) · [Release gates](../../docs/release-criteria.md)

## Outcome
A planning agent that emits a proposal rather than executing arbitrary instructions.

## Learn — 2 hours
Tool schemas, deterministic state machines, model-driven decisions, approval gates and capability limits.

Use the primary references in [resources](../../docs/resources.md). Record the provider/library version and date when experimenting; the curriculum does not require every framework in the original discussion.

## Build — 4 hours
Implement a small plan/retrieve/propose loop without an orchestration framework. Tools are allowlisted and read-only first.

## Evaluate — 1 hour
Maximum five tool steps and one approval checkpoint; prompt injection cannot grant a new capability; timeout ends safely.

## Customer practice — 1 hour
Explain why a proposed production change requires a human decision.

## Reflect and show evidence — 1 hour
Deliver: Bounded single-agent workflow and tool-abuse tests.

Commit the implementation and evidence; add links to the progress tracker. Write a five-sentence note: customer problem, decision, result, failure, next step. Treat targets as proposed acceptance criteria until validated with a customer. If the gate fails, record the gap before proceeding; never relabel an incomplete control as production-ready.
