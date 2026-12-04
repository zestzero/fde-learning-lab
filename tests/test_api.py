import pytest
from fastapi.testclient import TestClient

from fde_lab.main import app


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("EXTRACTOR", "baseline")
    with TestClient(app) as test_client:
        yield test_client


def test_extracts_explicit_fields(client):
    response = client.post(
        "/extract",
        json={
            "text": (
                "Service: payments\nOwner: platform\n"
                "Priority: high\nProblem: Slow PR reviews"
            )
        },
    )
    assert response.status_code == 200
    assert response.json() == {
        "service": "payments",
        "owner": "platform",
        "priority": "high",
        "problem": "Slow PR reviews",
    }


def test_unknown_fields_are_null_without_guessing(client):
    assert client.post("/extract", json={"text": "Please fix this"}).json() == {
        "service": None,
        "owner": None,
        "priority": None,
        "problem": None,
    }


def test_baseline_handles_case_and_whitespace(client):
    response = client.post(
        "/extract", json={"text": " service: payments \nPRIORITY: LOW"}
    )
    assert response.json()["service"] == "payments"
    assert response.json()["priority"] == "low"


@pytest.mark.parametrize(
    "text",
    [
        "Service: a\nService: b",
        "Service: a\nService: a",
        "Priority: urgent",
        "Owner: ",
        "Service: " + "x" * 101,
    ],
)
def test_invalid_or_ambiguous_baseline_fields_fail_closed(client, text):
    response = client.post("/extract", json={"text": text})
    assert response.status_code == 422


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"text": ""},
        {"text": "   "},
        {"text": "x" * 10001},
        {"text": 123},
        {"text": "ok", "extra": "rejected"},
    ],
)
def test_invalid_requests_do_not_echo_input(client, payload):
    response = client.post("/extract", json=payload)
    assert response.status_code == 422
    assert response.json() == {"detail": "Invalid request"}


def test_health_is_local_and_does_not_require_provider(client):
    assert client.get("/healthz").json() == {"status": "ok"}


def test_openai_requires_explicit_configuration(client, monkeypatch):
    monkeypatch.setenv("EXTRACTOR", "openai")
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_MODEL", raising=False)
    response = client.post("/extract", json={"text": "Service: payments"})
    assert response.status_code == 503
    assert response.json() == {"detail": "Extractor unavailable"}


def test_unknown_provider_never_silently_falls_back(client, monkeypatch):
    monkeypatch.setenv("EXTRACTOR", "typo")
    assert (
        client.post("/extract", json={"text": "Service: payments"}).status_code == 503
    )
