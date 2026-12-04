import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from fde_lab.main import app

CASES = [
    json.loads(line)
    for line in (Path(__file__).parents[1] / "capstone/evaluations/week01.jsonl")
    .read_text()
    .splitlines()
]


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_baseline_golden_cases(case, monkeypatch):
    monkeypatch.setenv("EXTRACTOR", "baseline")
    with TestClient(app) as client:
        response = client.post("/extract", json={"text": case["text"]})
    assert response.status_code == case["status"]
    if "expected" in case:
        assert response.json() == case["expected"]
