# 02 — Schema and trust

[Week index](README.md) · [Previous](01-concepts.md) · [Next: baseline lab](03-baseline-lab.md) · [Schema source](../../src/fde_lab/extraction.py)

## Teach

The application contract is `ChangeRequest`: four keys — `service`, `owner`, `priority`, `problem`. Each key is **required** (must appear). Each value may be a constrained string **or** `null`. A missing fact is represented as `null`, not by omitting the key. `priority`, when present as a string, must be one of `low`, `medium`, `high`. Extra keys are forbidden (`additionalProperties: false` in the generated JSON Schema).

Print the schema the model and validator see:

```bash
uv run python -c "import json; from fde_lab.extraction import ChangeRequest; print(json.dumps(ChangeRequest.model_json_schema(), indent=2))"
```

**What the schema cannot express.** Duplicate labels (two `Owner:` lines) are not a schema concept. The baseline rejects them in application code before validation. The finished object has one value per field; the schema never records “this field appeared twice.”

**Schema validity** means the object has the required keys, allowed types, lengths and enum values. **Factual accuracy** means each non-null claim is supported by the source text. Structured output and Pydantic enforce the first; neither checks the second.

### Worked example — `Priority: urgent`

Input text states an invalid priority word. Consider three candidate outputs (other fields omitted for focus):

| Candidate | Schema-valid? | Supported by the text? |
|---|---|---|
| `"priority": "urgent"` | No — not in the enum, not null | The word appears, but it is not an allowed value |
| `"priority": "high"` | Yes | No — the text never said high; this silently rewrites urgent |
| `"priority": null"` | Yes | Yes as “no allowed priority was established” |

Null is not a failure here. It is how the contract records that no allowed priority was stated.

### Trust boundaries and HTTP classes

Validate at two boundaries: customer request into the API, then external model response into the application.

| Status | Meaning in this lab |
|---|---|
| 422 | Invalid invalid, or baseline extraction invalid/ambiguous (duplicate or disallowed known value) |
| 502 | Live extractor ran but refused, incomplete, invalid or provider API error |
| 503 | Extractor misconfigured or unavailable (wrong `EXTRACTOR`, missing key/model) |
| 504 | Live extractor timed out |

## Checkpoint

Record in [PROGRESS.md](../../PROGRESS.md). No answer key is published.

1. After printing the schema: which fields are required, and how is a missing fact allowed to be null?
2. What stops `priority` from being `"urgent"`?
3. Can the schema represent “this field appeared twice”? What rejects duplicates instead?
4. Give one schema-valid JSON object for the input `Please fix payments` that is still factually wrong. Name which fields are unsupported.

## Hands-on

Keep the printed schema open for the next lesson. Continue to [03 — Baseline lab](03-baseline-lab.md).
