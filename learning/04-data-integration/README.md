# Week 4: Enterprise data integration

[Roadmap](../../ROADMAP.md) · [Progress](../../PROGRESS.md) · [Release gates](../../docs/release-criteria.md)

## Outcome
Auditable ingestion with per-repository permissions.

## Learn — 2 hours
REST, OAuth, GitHub App scopes, MCP contracts, pagination, webhooks, idempotency and deletion.

Use the primary references in [resources](../../docs/resources.md). Record the provider/library version and date when experimenting; the curriculum does not require every framework in the original discussion.

## Build — 4 hours
Build a read-only GitHub adapter against fixtures before a permitted sandbox repository; deduplicate webhook events and process revocation/deletion.

## Evaluate — 1 hour
Pagination complete; duplicate events create one effect; revoked access removes searchable content; errors retry with a finite budget.

## Customer practice — 1 hour
Map data owners, access approval, retention and integration constraints.

## Reflect and show evidence — 1 hour
Deliver: Connector contract, replay fixtures and data-flow map.

Commit the implementation and evidence; add links to the progress tracker. Write a five-sentence note: customer problem, decision, result, failure, next step. Treat targets as proposed acceptance criteria until validated with a customer. If the gate fails, record the gap before proceeding; never relabel an incomplete control as production-ready.
