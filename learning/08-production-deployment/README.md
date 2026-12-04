# Week 8: AWS production deployment

[Roadmap](../../ROADMAP.md) · [Progress](../../PROGRESS.md) · [Release gates](../../docs/release-criteria.md)

## Outcome
An observable deployment with controlled promotion and recovery.

## Learn — 2 hours
Docker, GitHub Actions, OIDC, least privilege, secrets, networking, OpenTelemetry, alarms and rollback.

Use the primary references in [resources](../../docs/resources.md). Record the provider/library version and date when experimenting; the curriculum does not require every framework in the original discussion.

## Build — 4 hours
Package the service, deploy to an approved AWS staging environment through infrastructure as code; study Bedrock and AgentCore as alternatives.

## Evaluate — 1 hour
Health/readiness, 30-minute target-load soak, alarm exercise, restore drill and rollback evidence meet release gates.

## Customer practice — 1 hour
Walk an operator through an outage and the escalation path.

## Reflect and show evidence — 1 hour
Deliver: Staging deployment, dashboard, cost budget and rollback runbook.

Commit the implementation and evidence; add links to the progress tracker. Write a five-sentence note: customer problem, decision, result, failure, next step. Treat targets as proposed acceptance criteria until validated with a customer. If the gate fails, record the gap before proceeding; never relabel an incomplete control as production-ready.
