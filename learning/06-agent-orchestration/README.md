# Week 6: Durable agent orchestration

[Roadmap](../../ROADMAP.md) · [Progress](../../PROGRESS.md) · [Release gates](../../docs/release-criteria.md)

## Outcome
Durable workflow with explicit state and idempotent side effects.

## Learn — 2 hours
Routing, parallel tasks, checkpoints, retries, compensation, Temporal/LangGraph and human handoff.

Use the primary references in [resources](../../docs/resources.md). Record the provider/library version and date when experimenting; the curriculum does not require every framework in the original discussion.

## Build — 4 hours
Compare a plain state machine, LangGraph and Temporal in an ADR; implement only the option justified by restart/resume needs.

## Evaluate — 1 hour
Kill and resume a run without duplicate PR creation; failed checks block approval; cancellation stops future effects.

## Customer practice — 1 hour
Show three architecture alternatives and justify the simplest viable one.

## Reflect and show evidence — 1 hour
Deliver: Restartable plan/implement/review workflow on a sandbox repo.

Commit the implementation and evidence; add links to the progress tracker. Write a five-sentence note: customer problem, decision, result, failure, next step. Treat targets as proposed acceptance criteria until validated with a customer. If the gate fails, record the gap before proceeding; never relabel an incomplete control as production-ready.
