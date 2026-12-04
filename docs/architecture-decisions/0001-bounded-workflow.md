# ADR 0001: bounded workflow before autonomous agents

Status: accepted for the learning lab, 2026-12-04.

Context: the enterprise scenario needs repeatable, auditable changes across repositories. Model answers and retrieved repository text are untrusted. The first lesson needs to run without API credentials.

Options:
1. Deterministic automation: cheapest and easiest to validate; insufficient for arbitrary prose and ambiguous planning.
2. Bounded workflow with model steps: preserves explicit state and approval; requires evaluation of each nondeterministic step.
3. Unrestricted autonomous multi-agent system: broader action surface, cost and recovery burden without evidence of extra customer value.

Decision: option 2 for the capstone, starting with option 1 as the Week 1 extraction baseline. Keep one typed application contract and implement one optional live provider. Do not introduce an orchestration framework until Week 6's restart/resume experiment demonstrates a need.

Consequences: users clarify missing facts and approve writes; this may be slower than full autonomy but makes ownership and failure recovery reviewable. Baseline labelled-line parsing is intentionally limited. Revisit when held-out evaluation and customer workflow evidence justify more autonomy; retain authorization, approval and audit boundaries.
