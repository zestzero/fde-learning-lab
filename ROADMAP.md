# Twelve-week AI-focused FDE roadmap

Source: the user's “Create FDE Learning Path” conversation. Preserved: twelve weeks, 7–10 hours/week, experienced-engineer audience, enterprise AI/agents, AWS deployment, customer outcome ownership, and the Enterprise AI Software Factory capstone. Detailed weekly tables were absent from the recovered conversation, so the exercises and acceptance gates here are an actionable expansion of its agreed topics.

Planning budget: **9 hours/week, about 108 hours**. Each week: learn 2h, build 4h, evaluate 1h, customer practice 1h, reflect/demo 1h. This is preparation toward Senior/Staff FDE work, not a qualification guarantee.

| Week | Focus | Evidence to produce |
|---|---|---|
| 1 | [LLM fundamentals and structured extraction](learning/01-llm-fundamentals/README.md) | Validated change-request API, regression tests and a failure notebook. |
| 2 | [Reliable LLM applications](learning/02-llm-applications/README.md) | Prompt changelog, per-request cost table and a customer demo. |
| 3 | [Permission-aware retrieval](learning/03-rag/README.md) | Retrieval service, 20 question/source labels and ACL tests. |
| 4 | [Enterprise data integration](learning/04-data-integration/README.md) | Connector contract, replay fixtures and data-flow map. |
| 5 | [Safe agent architecture](learning/05-agent-architecture/README.md) | Bounded single-agent workflow and tool-abuse tests. |
| 6 | [Durable agent orchestration](learning/06-agent-orchestration/README.md) | Restartable plan/implement/review workflow on a sandbox repo. |
| 7 | [Evaluation and observability](learning/07-ai-evaluation/README.md) | Evaluation report with slices, confidence limitations and sanitized traces. |
| 8 | [AWS production deployment](learning/08-production-deployment/README.md) | Staging deployment, dashboard, cost budget and rollback runbook. |
| 9 | [Customer discovery and outcome ownership](learning/09-customer-discovery/README.md) | Completed discovery brief, stakeholder map and pilot success agreement. |
| 10 | [Solution architecture and commercial reasoning](learning/10-solution-architecture/README.md) | Architecture review, threat model and five-minute executive recommendation. |
| 11 | [Customer pilot and adoption](learning/11-customer-deployment/README.md) | Pilot report, onboarding guide, incident exercise and go/no-go record. |
| 12 | [FDE interview and capstone delivery](learning/12-interview-preparation/README.md) | Portfolio README, architecture/eval/pilot evidence and interview packet. |

## Learning loop
Discover a costly customer bottleneck → establish a baseline → build the smallest useful workflow → evaluate failures and security → deploy a controlled pilot → measure adoption and value.

Customer discovery starts in Week 1 and becomes a dedicated practice in Week 9. Evaluate from the first commit; Week 7 formalizes the full capstone harness. Keep one coherent product throughout.

## Stack sequence
Python, FastAPI and Pydantic first; TypeScript/React only when a UI is needed. Learn direct model/tool calls before choosing an agent SDK. Add PostgreSQL/pgvector for retrieval and AWS for deployment. Compare OpenAI, Anthropic and Bedrock through a stable application contract; implement one provider at a time. Add Temporal/LangGraph, MCP, OpenTelemetry/Langfuse or managed AgentCore only when the week's use case justifies them.
