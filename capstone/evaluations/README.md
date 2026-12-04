# Evaluation evidence

`week01.jsonl` contains six synthetic, independently written baseline cases: expected status and exact result for labelled text, missing data, duplicates, invalid priority, instruction-like prose and unlabelled prose. It is consumed by pytest. The all-null prose case deliberately exposes the baseline's limits.

Week 7 expands this into a versioned 50-case task dataset with a separate 20-case held-out split. Do not call these six cases a model-quality benchmark. Label semantic extraction facts independently of baseline behavior, include per-tenant access cases, and collect human review for citations/task acceptance.

Report template: date / commit / model/prompt/tool/corpus versions / data split / sample size and repetitions / per-slice metrics / cost and latency including failures / disagreements and failure examples / promotion decision / reviewer.
