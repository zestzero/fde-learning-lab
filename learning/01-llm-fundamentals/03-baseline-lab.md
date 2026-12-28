# 03 — Baseline lab

[Week index](README.md) · [Previous](02-schema-and-trust.md) · [Next: semantic comparison](04-semantic-comparison.md) · [Root setup](../../README.md#start-in-five-minutes)

## Teach

The default extractor is a **baseline**: one `Key: value` per line. It ignores unknown labels and free prose, rejects duplicate known labels and invalid known values, and normalizes label case and priority case. It makes no model calls.

Three failure classes you will observe:

| Situation | Example | Expected behavior |
|---|---|---|
| Missing fact | Owner line omitted | 200 with that field `null` |
| Invalid known value | `Priority: urgent` | 422 — do not rewrite to `high` |
| Conflicting facts | two `Service:` lines | 422 — ambiguous |

Missing information is accepted as null. Invalid or conflicting known information is rejected. Unlabelled prose yields null fields under the baseline; that is a parser limit, not proof of semantic understanding.

Our product slice turns a request into a reviewable record. It does not authorize or implement a change.

## Checkpoint (predict before you run)

Inspect [examples/request.json](../../examples/request.json). In [PROGRESS.md](../../PROGRESS.md), predict:

1. The four output values for the sample request.
2. What happens when `Owner` is removed from that sample.
3. Why `Please fix payments`, `Priority: urgent` and two `Service:` lines should differ (status and/or fields).

## Hands-on (~30 minutes)

1. Follow [root setup](../../README.md#start-in-five-minutes). Run all tests, start the service and make the sample request. Confirm missing Owner becomes null.
2. Open the API docs or use curl. Try `{"text":"Please fix payments"}`, `{"text":"Priority: urgent"}` and `{"text":"Service: a\nService: b"}`. Compare results to your predictions; update the session log if you were wrong and why.
3. Add a test to `tests/test_api.py`: an unrecognized label must not invent an owner. Run `uv run pytest -q`. Then add a test for malformed JSON using `content` and a JSON content-type header.
4. Write five sentences in PROGRESS.md: customer problem, schema choice, observed failure, what is still unproven, next experiment.

Do not mark Week 1 complete yet. Continue to [04 — Semantic comparison](04-semantic-comparison.md).
