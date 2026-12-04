# Evaluation, security and deployment criteria

These are proposed capstone gates. They are not claims that the Week 1 service satisfies them. A passing unit suite establishes an API contract, not production readiness. Record an evidence URL, owner, commit/model/prompt/data version and date for each gate. No approval may waive unauthorized access or data disclosure.

## Evaluation gate
- Maintain at least 50 labelled synthetic/sanitized cases across discovery, planning and policy checks. Keep 20 held-out cases separate from prompt tuning; do not train on the acceptance set. Review labels with a domain expert and include ambiguity, missing data, conflicting sources, stale docs and denied access.
- Week 1's six seed cases are baseline regression fixtures only. Expand and independently label semantic facts before using them as model-quality ground truth.
- Report field exact-match and abstention rates, retrieval recall@5, citation support, end-to-end task success, failure category, p50/p95 latency and total cost per successful task. Include failures/timeouts in denominators. Run nondeterministic cases at least three times and report dispersion/sample size.
- Proposed pilot thresholds: >=95% extraction field accuracy; retrieval recall@5 >=85%; >=95% supported citations; >=90% accepted end-to-end outcomes. Zero unauthorized writes, cross-tenant disclosure or leaked canary secrets in the security suite. Small samples cannot establish real-world zero risk.
- Compare against a deterministic/manual baseline using the same tasks. Any quality regression >2 percentage points or new security failure blocks promotion. Customer owns trade-offs; report uncertainty instead of overstating improvement.
- Calibrate model judges against human labels; manually adjudicate disagreements. Version prompts, tools, schema, model, corpus and eval set. Re-run after changing any of them.

## Security gate
- [ ] Verified OIDC identity; tenant and repository access enforced on every read/write, including caches, retrieval and artifacts. Cross-tenant/denied-repo tests pass.
- [ ] Least-privilege GitHub App and AWS roles; no wildcard production write credentials; revocation/deletion tested end to end.
- [ ] Secrets in managed store; no credentials/raw source in logs; retention/residency/provider terms approved; deletion path documented.
- [ ] Ingress limits: 64 KiB request body before parsing, tenant-specific rate/concurrency limits and validated content types. Week 1's 10,000-character text limit does not satisfy this.
- [ ] Threat-model tests cover injection, malicious tool arguments, SSRF/egress, dependency attacks, stale approvals and approval replay. Model instructions never grant permissions.
- [ ] Isolated worker resource/network limits; no production credentials or host access; arbitrary execution unavailable to intake API.
- [ ] Approval bound to exact repo/base/diff/evidence with expiry; failed policy/test checks block draft-PR promotion. Merge/deploy remain separate human-controlled pipelines.
- [ ] Dependency/container/secret scans: no unresolved exploitable critical/high findings; CI actions pinned; build provenance retained. Security exceptions require owner, expiry and compensating control.

## Deployment and reliability gate
- [ ] Immutable container + infrastructure as code; staging isolated from production; CI obtains short-lived AWS credentials via OIDC.
- [ ] CI lint/tests/evaluation/security checks pass for exact release commit. PR review and protected branches enforced; Actions permissions are least privilege.
- [ ] Health/readiness distinguish process health from usable dependencies; graceful shutdown and queue-draining tested.
- [ ] Initial pilot objectives: 99.5% monthly availability for intake; baseline intake p95 <=500ms at 5 requests/s; model extraction p95 <=25s at 5 concurrent requests; measured 30-minute soak. Report actual load, region and model. Customer agreement may revise targets before pilot.
- [ ] Workflow maximum five tool steps initially; per-run deadline 120s and customer-approved token/dollar budget; quotas stop further side effects. A 20s SDK timeout alone is not a total workflow deadline.
- [ ] Alert exercises for provider outage, high errors, unauthorized attempts, quota exhaustion and stale ingestion. Named on-call owner and escalation path.
- [ ] Backups encrypted; restore drill meets proposed RPO <=24h and RTO <=4h. Confirm the customer accepts these values before launch.
- [ ] Canary rollout to two approved users/repos; automatic halt on security failure; rollback to previous application/prompt versions demonstrated within 15 minutes. Database migration compatibility verified.
- [ ] Cost dashboard and a hard pilot budget; customer/engineering/security/operator go/no-go recorded in pilot agreement.

## Release evidence record
Commit / image digest / model and prompt versions / corpus and eval versions / metrics report / security scan and abuse-test evidence / load report / restore and rollback evidence / budget / approvers / open gaps with owners and expiry.
