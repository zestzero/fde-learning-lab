# FDE interview preparation

Suggested allocation from the original plan: AI system design 30%, customer problem solving 25%, coding/integration 20%, reliability/security 15%, leadership 10%.

## Practice prompts
1. When is RAG preferable to fine-tuning, and when is neither needed?
2. Design an agent that safely interacts with enterprise APIs. Where is authority enforced?
3. Evaluate a nondeterministic workflow: dataset, metrics, baselines and failure slices.
4. Deploy across 50 repositories with different access policies and revocation requirements.
5. A sponsor asks for autonomy; deterministic automation would solve the problem. How do you respond?
6. Your pilot passes technical checks but adoption is low. What do you investigate?
7. Reduce inference cost by 50% while protecting customer outcomes. What experiment comes first?
8. Balance a customer-specific integration with reusable product architecture.

These are practice questions, not confirmed employer interview questions.

## Five-minute answer structure
Customer workflow and measurable problem (45s) → constraints and unknowns (45s) → three options and decision (60s) → architecture and safety boundaries (60s) → evaluation, rollout, cost and failure recovery (60s) → what you would verify next (30s).

## Evidence packet
Link one discovery brief, architecture/ADR, reproducible demo, eval report, production failure/rollback exercise and pilot result. Label simulated customer work and unmeasured assumptions. Prepare six STAR stories: ambiguity, disagreement, incident, delivery trade-off, adoption, reusable product feedback. Include your own contribution and what you learned.

## Mock interview rubric (0–2 each)
Customer outcome / clarifying questions / trade-off reasoning / concrete implementation / evaluation and limits / security / operation and recovery / concise communication. Record feedback and repeat the weakest category.
