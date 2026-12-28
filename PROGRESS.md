# Learning progress

Started: 2026-12-04 (Asia/Bangkok). **Week 1 is in progress; 0/12 weeks completed by the learner.** Repository scaffolding and automated verification are not evidence that the learner has mastered a lesson.


| Week | Status      | Evidence required                                                           | Evidence link / reflection                             |
| ---- | ----------- | --------------------------------------------------------------------------- | ------------------------------------------------------ |
| 1    | In progress | Validated change-request API, regression tests and a failure notebook.      | [First lesson](learning/01-llm-fundamentals/README.md) |
| 2    | Not started | Prompt changelog, per-request cost table and a customer demo.               | —                                                      |
| 3    | Not started | Retrieval service, 20 question/source labels and ACL tests.                 | —                                                      |
| 4    | Not started | Connector contract, replay fixtures and data-flow map.                      | —                                                      |
| 5    | Not started | Bounded single-agent workflow and tool-abuse tests.                         | —                                                      |
| 6    | Not started | Restartable plan/implement/review workflow on a sandbox repo.               | —                                                      |
| 7    | Not started | Evaluation report with slices, confidence limitations and sanitized traces. | —                                                      |
| 8    | Not started | Staging deployment, dashboard, cost budget and rollback runbook.            | —                                                      |
| 9    | Not started | Completed discovery brief, stakeholder map and pilot success agreement.     | —                                                      |
| 10   | Not started | Architecture review, threat model and five-minute executive recommendation. | —                                                      |
| 11   | Not started | Pilot report, onboarding guide, incident exercise and go/no-go record.      | —                                                      |
| 12   | Not started | Portfolio README, architecture/eval/pilot evidence and interview packet.    | —                                                      |


## Week 1 checklist

Ordered to match [learning/01-llm-fundamentals/README.md](learning/01-llm-fundamentals/README.md). Older checked work still counts when the session log shows the evidence; do not invent new completed items.

- [x] Reference curriculum recovered; runnable lab and tests supplied.
- [ ] **01 Concepts:** Explain API character limit vs model context window, and why live comparison needs three repeats with a stated sample size. Record in the session log.
- [x] **02 Schema and trust:** Explain in your own words that schema validity means the output has the required shape and allowed values, while factual accuracy means its claims match the source text. Add this explanation to the Week 1 session log below.
- [ ] **02 Schema and trust:** After printing `ChangeRequest.model_json_schema()`, record required keys vs nullability, what blocks `"urgent"`, and that duplicates are rejected outside the schema.
- [x] **03 Baseline lab:** Personally run setup, health check and extraction request.
- [x] **03 Baseline lab:** Predict then observe: missing fact → `null` with 200; invalid value (for example `Priority: urgent`) → 422; duplicate known fields → 422. Explain why missing information is accepted but invalid or conflicting information is rejected.
- [x] **03 Baseline lab:** Add three labelled synthetic cases and explain expected results.
- [ ] **04 Semantic comparison:** Dual-label seed cases (baseline vs semantic). Compare baseline with live structured output on the same cases, or write "blocked" and why. Baseline output is not ground truth for free prose. Record in the session log.
- [ ] **05 Discovery:** Record one customer problem hypothesis and a baseline measurement plan.

## Session log


| Date       | Work                                          | Evidence                                                                                                                                                                                                                                                                                                                                                                                                                                           | Next action                                                                                                                |
| ---------- | --------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| 2026-12-04 | Learning lab initialized by assistant         | Tests, CI and setup in repository                                                                                                                                                                                                                                                                                                                                                                                                                  | Learner: run the first 30-minute lesson below                                                                              |
| 2026-12-05 | Explain schema validity and factual accuracy. | **Schema validity** means an extraction matches the required structure and constraints: the expected fields are present, types and allowed values are correct, and missing facts use `null`.<br>**Factual accuracy** means each extracted value is supported by the input. A response can be schema-valid but factually wrong—for example, it may return `"owner": "platform"` in the right format even though the request never named that owner. | Learner: continue on learning Tokens, context limits, sampling, structured outputs; inspect Pydantic-generated JSON schema |


## Reflection template

Date / minutes spent / customer problem / hypothesis / experiment / measured result / unexpected failure / next smallest step / commit or report URL.

Update a week to Complete only when its acceptance gate has evidence and you can explain the decision without reading the solution.
