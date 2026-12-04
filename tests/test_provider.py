import json

import httpx
import pytest
from fastapi.testclient import TestClient
from openai import OpenAI

from fde_lab import main


@pytest.fixture
def provider_client(monkeypatch):
    monkeypatch.setenv("EXTRACTOR", "openai")
    monkeypatch.setenv("OPENAI_API_KEY", "synthetic-test-key")
    monkeypatch.setenv("OPENAI_MODEL", "synthetic-test-model")

    def build(handler):
        sdk = OpenAI(
            api_key="synthetic-test-key",
            max_retries=0,
            http_client=httpx.Client(transport=httpx.MockTransport(handler)),
        )
        monkeypatch.setattr(main, "OpenAI", lambda **kwargs: sdk)
        return sdk

    yield build


def response_body(content, status="completed"):
    return {
        "id": "resp_test",
        "object": "response",
        "created_at": 0,
        "model": "synthetic-test-model",
        "status": status,
        "error": None,
        "incomplete_details": None,
        "output": [
            {
                "type": "message",
                "id": "msg_test",
                "role": "assistant",
                "status": "completed",
                "content": [content],
            }
        ],
    }


def test_live_adapter_uses_schema_and_untrusted_user_text(provider_client):
    def handler(request):
        payload = json.loads(request.content)
        assert payload["model"] == "synthetic-test-model"
        assert payload["store"] is False
        assert payload["max_output_tokens"] == 800
        assert payload["text"]["format"]["strict"] is True
        assert payload["input"][1] == {
            "role": "user",
            "content": "payments owned by platform",
        }
        data = {
            "service": "payments",
            "owner": "platform",
            "priority": None,
            "problem": None,
        }
        return httpx.Response(
            200,
            json=response_body(
                {
                    "type": "output_text",
                    "text": json.dumps(data),
                    "annotations": [],
                }
            ),
        )

    with provider_client(handler), TestClient(main.app) as client:
        response = client.post("/extract", json={"text": "payments owned by platform"})
    assert response.status_code == 200
    assert response.json() == {
        "service": "payments",
        "owner": "platform",
        "priority": None,
        "problem": None,
    }


@pytest.mark.parametrize(
    "content,status",
    [
        ({"type": "refusal", "refusal": "Cannot extract"}, "completed"),
        ({"type": "output_text", "text": "{}", "annotations": []}, "completed"),
        (
            {"type": "output_text", "text": "invalid json", "annotations": []},
            "completed",
        ),
        ({"type": "output_text", "text": "{}", "annotations": []}, "incomplete"),
    ],
)
def test_refusal_incomplete_and_malformed_outputs_are_sanitized(
    provider_client, content, status
):
    with (
        provider_client(
            lambda request: httpx.Response(200, json=response_body(content, status))
        ),
        TestClient(main.app) as client,
    ):
        response = client.post("/extract", json={"text": "sensitive source"})
    assert response.status_code == 502
    assert response.json() == {"detail": "Extraction failed"}


@pytest.mark.parametrize("status", [401, 429, 500])
def test_provider_errors_do_not_leak_details(provider_client, status):
    with (
        provider_client(
            lambda request: httpx.Response(
                status, json={"error": {"message": "sensitive provider detail"}}
            )
        ),
        TestClient(main.app) as client,
    ):
        response = client.post("/extract", json={"text": "sensitive source"})
    assert response.status_code == 502
    assert response.json() == {"detail": "Extraction failed"}


def test_timeout_is_bounded_failure(provider_client):
    def handler(request):
        raise httpx.ReadTimeout("sensitive timeout", request=request)

    with provider_client(handler), TestClient(main.app) as client:
        response = client.post("/extract", json={"text": "sensitive source"})
    assert response.status_code == 504
    assert response.json() == {"detail": "Extractor timed out"}
