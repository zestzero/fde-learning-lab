# Enterprise AI Software Factory — target architecture

**Status:** design for the 12-week capstone; only the Week 1 intake exercise is implemented. [Architecture decision](../architecture-decisions/0001-bounded-workflow.md) · [Release gates](../release-criteria.md)

## Customer and measurable value
A fictional enterprise runs 50 microservices across teams. Developers spend time finding ownership, tracing dependencies, planning changes and preparing compliant PRs. The product should shorten lead time while preserving access controls and human accountability. Start with one team and two synthetic/sandbox repositories; 50 repositories is the target scenario, not a tested scale claim.

| Metric | Illustrative baseline | Pilot target | Measurement |
|---|---|---|---|
| Repository discovery | 60 min | 15 min | Same task mix, start-to-correct-answer time |
| Planning | 120 min | 30 min | Accepted implementation plan, including review |
| PR preparation | 4h | 2h | Request-to-reviewable-draft, including corrections |
| Engineering policy compliance | 85% | 95% | Independent checklist; record denominator |
| AI workflow task success | Unmeasured | 90% | End-to-end accepted result, failures included |
| Unauthorized production changes | 0 | 0 | Audit of all attempted and actual writes |

These are proposed targets from the original learning path, not observed results. Validate baselines and quality before claiming savings. Productivity value = engineers × hours saved/week × 48 weeks × loaded hourly cost × adoption. Net value subtracts model, hosting, support and implementation costs; saved time is not automatically cash savings.

## Components and trust boundaries
```mermaid
flowchart TD
    U[Customer via web or CLI] --> G[SSO gateway: body and rate limits]
    G --> A[FastAPI: tenant and capability checks]
    A --> W[Durable workflow and approval state]
    W --> R[Read-only retrieval with ACL filters]
    R --> D[(PostgreSQL and pgvector)]
    C[Scoped GitHub App connector] --> Q[Idempotent ingestion queue]
    Q --> D
    W --> M[Model adapter: budget and schema validation]
    W --> S[Ephemeral isolated worker: no production credentials]
    S --> P[Diff, tests and policy evidence]
    P --> H[Human approval bound to exact diff and commit]
    H --> B[Scoped broker creates draft PR]
    W --> O[Sanitized telemetry and append-only audit]
    B --> O
```

Initial deployment target: AWS load balancer/gateway, containerized API/worker on ECS Fargate, RDS PostgreSQL/pgvector, SQS ingestion, S3 artifacts, Secrets Manager/KMS, and CloudWatch/OpenTelemetry. These are design choices pending customer constraints and cost review. A durable workflow engine is selected in Week 6 only when restart/resume justifies it; model access can later use Bedrock. Compare managed AgentCore against the simpler container design before adoption. No infrastructure is provisioned by this repository.

## End-to-end flow and contracts
1. Authenticate via enterprise OIDC; derive tenant, user and groups from verified identity, never from model text. Enforce authorization on every API/tool operation.
2. Intake produces a validated `ChangeRequest`. Unknown facts trigger clarification; extraction is not authorization.
3. Connector ingests only granted repositories. Every chunk carries tenant, repo, path, commit SHA, ACL version and ingestion timestamp. Recheck permissions at query time; apply tenant AND repository filters in SQL, with database row-level policies as defense in depth. Revocation invalidates caches and removes indexed content/artifacts under retention policy.
4. Retrieval returns cited source passages and immutable commit references. Plans name affected repos, assumptions, risks and acceptance tests. A model cannot expand its own allowlist.
5. Workflow stores `run_id`, tenant, actor, input/prompt/model versions, source SHAs, state and idempotency keys. States: received → clarified → planned → sandboxed → checked → awaiting approval → draft PR created → completed; any state may fail or cancel. Time, step, token and cost ceilings terminate safely.
6. A disposable worker receives only the permitted checkout and narrowly scoped task. No host mounts, production network, shell interpolated model arguments or production secrets. Deny network by default; allow necessary package mirrors through a broker. Enforce CPU/memory/time limits; scrub secrets from artifacts.
7. Approval binds actor, repo, base SHA, exact diff hash, policy/eval evidence and expiry. Any code, policy or base revision change invalidates approval. The write broker rechecks access and branch state before creating a draft PR. It cannot merge or deploy. Dedupe PR creation with a persistent operation key.
8. Existing repository CI, code owners and protected-branch review control merge. Deployment uses a separate approved pipeline. No autonomous production changes.

## Reliability and operations
- Queue ingestion with bounded exponential retry/jitter, a dead-letter queue and replay keys. Quarantine poison messages; validate webhook signatures and event IDs.
- Separate API and model capacity. Apply tenant quotas/concurrency caps; cancel future effects on deadline/cancellation. Use a total workflow deadline in addition to SDK network timeouts.
- Trace retrieval/model/tool operations with run ID; record usage, cost, duration and error category. Never emit raw prompts, customer source or credentials to normal logs. Restrict evidence access and honor deletion/retention.
- Alert on unauthorized attempts, queue age, elevated errors, budget exhaustion, stale indexes and p95 latency. Named on-call owner and customer escalation path required.
- Backups, point-in-time recovery and restore drills cover workflow DB, ACL metadata and audit dependencies. Rebuild derived embeddings from approved sources. Roll back application and prompt/model versions together; database migrations need backward compatibility or an explicit restore plan.

## Threat model and controls
| Threat | Control | Evidence required |
|---|---|---|
| Prompt injection in source or model output | Data/instruction separation; typed tools; server-side capability allowlists | Adversarial tests cannot trigger a forbidden effect |
| Tenant/repository data leak | Identity-derived filters, RLS, cache partitioning, query-time ACL checks | Cross-tenant/denied-repo tests and revoke/delete drill |
| Secret exfiltration | Secret scanning; brokered network; no production credentials in worker | Canary secret never reaches model, logs or egress |
| Unsafe generated code | Sandbox, dependency checks, tests and code-owner approval | Policy failure blocks PR promotion |
| Approval replay or changed diff | Exact diff/base binding, expiry and one-use operation key | Replay and stale-approval tests |
| Runaway agent cost | Quotas, max steps, token budget and deadlines | Forced-loop and provider-outage exercises |
| Supply-chain compromise | Locked deps, pinned CI actions, scans and signed release provenance | Build record and resolved critical findings |

## Deliberate scope choices
Start with request intake → read-only discovery → human-reviewed plan. Add draft PR creation only after evaluation/security gates. Use one application and one worker rather than many invented microservices. No general-purpose multi-agent marketplace, autonomous merge, public ingress or customer data ingestion in Week 1.
