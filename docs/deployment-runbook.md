# Deployment and incident runbook

Status: target operating procedure; no AWS environment has been created.

## Before promotion
1. Release owner gathers all [release evidence](release-criteria.md) for the exact commit and image digest. Confirm data/region permissions, service owners, spend ceiling and current provider access.
2. Run locked CI/evaluation/security checks; deploy to staging with short-lived OIDC credentials and managed secrets. Run smoke/load/restore/rollback exercises.
3. Customer, security and operator sign the pilot agreement. Enable read-only access for two approved users/repos. Enable draft-PR broker separately after approval tests pass.
4. Observe task success, p95 latency, errors, adoption and cost against agreed targets. Increase rollout only after a recorded go/no-go.

## Provider outage or budget exhaustion
Operator disables new model work and draft-PR writes; leave read-only status available. Mark runs failed/retryable without inventing success or silently changing providers. Alert delivery owner; retry only idempotent operations after recovery and budget approval.

## Security incident
Disable affected connector/write broker, revoke credentials, isolate workers and preserve restricted audit evidence. Notify the agreed security/customer contacts. Assess exposure and deletion obligations under the customer's incident process. Re-enable only after root cause, regression evidence and owner approval.

## Rollback
Record current version and affected run IDs. Disable new writes; route traffic to the last known-good image and prompt/model configuration. Cancel pending approvals that no longer match code/policy versions. Drain or quarantine incompatible jobs; never replay external writes blindly. Use backwards-compatible DB migration paths, or restore from a verified backup under an approved recovery plan. Verify health, permissions, one read-only task and telemetry before resuming.

## Recovery record
Incident window / customer impact / versions / actions and owners / data impact / restore RPO/RTO / verified recovery / follow-up tests / customer communication.
