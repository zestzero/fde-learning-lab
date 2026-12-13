# 01 — Tokens, context, sampling and structured outputs

[Week index](README.md) · [Next: schema and trust](02-schema-and-trust.md) · [Resources](../../docs/resources.md)

## Teach

A language model predicts the next tokens from the text already in context. Tokens are the model’s text units; word pieces, punctuation and schema boilerplate all consume budget. Plausible wording is not the same as a verified fact.

**Context window** is the model’s maximum input-plus-output size in tokens. This lab’s API also enforces an application limit: request `text` may be at most 10 000 characters (`ExtractionInput` in `src/fde_lab/main.py`). That character cap is not the model context window. Live mode further caps model output with `max_output_tokens=800`.

**Sampling** means the same prompt can produce different completions across calls. The deterministic baseline cannot vary. When you later compare a live model, repeat each case three times and report the sample size. Identical repeats are still a result worth recording.

**Structured outputs** ask the provider to return JSON that matches an application schema (here, Pydantic `ChangeRequest` via the Responses API). Shape constraints reduce malformed replies; they do not prove that each field is supported by the source text. See the [OpenAI structured-output guide](https://developers.openai.com/api/docs/guides/structured-outputs).

**Refusals and incomplete replies** never become a validated `ChangeRequest` in this app. They surface as HTTP failures (covered in the next lesson), not as silently invented fields.

## Checkpoint

Write answers in [PROGRESS.md](../../PROGRESS.md) (session log). Do not look for an answer key in the repo.

1. In one or two sentences, distinguish the API’s 10 000-character `text` limit from a model’s context window.
2. Why does the Week 1 comparison ask for three live repeats and a stated sample size, while the baseline needs only one run per case?

## Hands-on

None yet. When the checkpoint is written, continue to [02 — Schema and trust](02-schema-and-trust.md).
