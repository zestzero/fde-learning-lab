# FDE Learning Lab

A twelve-week, AI-focused Forward Deployed Engineer learning path for an experienced software engineer. Build one **Enterprise AI Software Factory** while practicing discovery, delivery and ownership of customer outcomes.

Start with [Week 1](learning/01-llm-fundamentals/README.md), then follow the [roadmap](ROADMAP.md) and [progress tracker](PROGRESS.md). Budget 7–10 hours per week; plan on nine.

## What is here
- [Twelve weekly lessons](ROADMAP.md), practical deliverables and measurable completion gates.
- [Capstone architecture](docs/architecture/software-factory.md) and [capstone delivery map](capstone/README.md).
- [Customer interview](docs/customer-discovery/interview.md), [problem brief](docs/customer-discovery/problem-brief.md) and [pilot agreement](docs/customer-discovery/pilot-agreement.md).
- [Evaluation, security and deployment criteria](docs/release-criteria.md), [operations runbook](docs/deployment-runbook.md) and [interview preparation](docs/interview-preparation/README.md).
- Runnable Python/FastAPI/Pydantic extraction API, tests, synthetic examples, pinned dependency lockfile and GitHub Actions CI.

## Start in five minutes
Requires Git and [uv](https://docs.astral.sh/uv/getting-started/installation/). uv can install Python 3.12 when needed. macOS/Linux commands below; on Windows use a compatible shell or run commands individually.

```bash
git clone git@github.com:zestzero/fde-learning-lab.git
cd fde-learning-lab
uv sync --locked --python 3.12
uv run --frozen pytest -q
uv run --frozen uvicorn fde_lab.main:app --host 127.0.0.1 --port 8000
```

In another terminal at the repository root:

```bash
curl --fail http://127.0.0.1:8000/healthz
curl --fail http://127.0.0.1:8000/extract   -H 'Content-Type: application/json' --data-binary @examples/request.json
```

Expected extraction:
```json
{"service":"payments","owner":"platform","priority":"high","problem":"Slow PR reviews"}
```

Interactive API docs: [localhost:8000/docs](http://127.0.0.1:8000/docs). Stop with Ctrl-C. The default `baseline` implementation parses labelled lines; it is deterministic and makes **no model calls**. Unknown facts become `null`; duplicate known labels or invalid values return 422. Unlabelled prose yields null fields, which is a baseline limitation rather than a successful semantic extraction.

## Optional live AI mode
The adapter follows the official [OpenAI structured-output guide](https://developers.openai.com/api/docs/guides/structured-outputs). Choose a currently available model with Responses API structured-output support and access in your API project. No model name is hard-coded or presumed available.

Use only synthetic text for this lesson. This mode sends the request text to OpenAI and incurs API charges; ChatGPT access is separate from API billing. `store=False` disables response storage for this call, but is not a promise of zero provider retention. Review your provider/account data terms before any customer data use.

```bash
export EXTRACTOR=openai
export OPENAI_MODEL='your-accessible-structured-output-model'
read -rs 'OPENAI_API_KEY?API key: '; echo
export OPENAI_API_KEY
uv run --frozen uvicorn fde_lab.main:app --host 127.0.0.1 --port 8000
```

The hidden key prompt above is for zsh. In bash use `read -rs -p 'API key: ' OPENAI_API_KEY; echo`. `.env.example` lists settings; the application **does not auto-load `.env`**. Keep keys out of Git, screenshots and lesson notes. Restart the server after changing settings. Return to no-key mode with `export EXTRACTOR=baseline`.

Live calls have a 20-second SDK timeout, no automatic retries and an 800-token output cap. Provider timeout → 504; refusal, incomplete/invalid output or provider API error → 502; unknown extractor or missing configuration → 503. Errors are sanitized. The test suite exercises the real SDK using simulated HTTP responses; it does not prove live-model factual quality.

## Quality checks
```bash
uv run --frozen ruff check .
uv run --frozen ruff format --check .
uv run --frozen pytest -q
uv build
```

CI runs lint, formatting and all tests on Python 3.12 and 3.13 without credentials or live provider calls. `uv.lock` pins dependencies; update it deliberately with regression checks. A dependency deprecation warning from Starlette's current httpx TestClient compatibility layer may appear; it does not indicate a failed test.

## Public repository hygiene
Commit only synthetic examples. `.env`, virtual environments and generated files are ignored. Local Git is configured with a GitHub no-reply address; check your commit identity on other machines before pushing. Secret scanning cannot guarantee future commits are free of confidential data.

## Production boundary
This repository teaches production engineering. Week 1 is a **local-only learning service**, with no authentication, tenant isolation, persistence or public deployment. Input length validation happens after JSON parsing; it is not an ingress request-body limit. Before exposing any endpoint, satisfy the [release criteria](docs/release-criteria.md), including gateway body/rate limits, authentication and authorization. The capstone architecture is a target design, not deployed infrastructure.

[Verification record](docs/verification.md) lists checks performed and remaining limits.

## Next action
Spend 30 minutes on [Lesson 1: facts, schemas and trust](learning/01-llm-fundamentals/README.md#first-30-minutes). Predict the output before you run it; then add one missing-field and one adversarial example. Track your evidence in [PROGRESS.md](PROGRESS.md).
