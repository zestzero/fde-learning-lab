# FDE learning lab design

The user approved the AI-focused 12-week learning path in the preceding conversation and explicitly requested implementation here. Use 7–10 hours weekly (nine-hour planning budget), AWS as the enterprise target, Python/FastAPI/Pydantic first, and one Enterprise AI Software Factory capstone. The cached conversation omits detailed weekly tables; fill these in as an actionable continuation rather than claiming verbatim recovery.

Deliver README, roadmap, progress tracker, twelve weekly lessons, customer discovery templates, capstone architecture, architecture decisions, evaluation/security/deployment release gates, interview practice, and a runnable first exercise with tests and CI. Create only a private repository under the authenticated user's account, preferring fde-learning-lab. Do not overwrite an existing repository.

Week 1 exposes POST /extract and GET /healthz. The extraction schema contains nullable service, owner, priority and problem. Missing facts remain null. A strict line-based baseline runs without credentials; an explicitly enabled OpenAI implementation parses the same Pydantic schema with bounded time/output/retries. Unknown configuration fails closed. Reject invalid input without echoing sensitive content. Tests use synthetic text and simulated provider transport; live calls are optional and billable.

This is a local learning exercise. Production readiness is the destination and has explicit release criteria; the initial service has no authentication, persistence, tenancy or public deployment. No production claims are earned by unit tests alone.

## Public-sharing update — 2026-12-04
The user subsequently authorized public visibility after a privacy review. The original repository and its personal commit metadata stay private in a history backup; the public copy uses clean history and a GitHub no-reply identity. The original private-only instruction above records the initial setup requirement.
