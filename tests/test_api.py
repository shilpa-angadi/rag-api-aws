"""The FastAPI app and the AWS Lambda handler, both over the retrieval core."""

from __future__ import annotations

import json

from fastapi.testclient import TestClient

from ragapi.app import app
from ragapi.handler import handler

client = TestClient(app)


def test_health() -> None:
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
    assert r.json()["docs"] == 8


def test_search_endpoint() -> None:
    r = client.get("/search", params={"q": "run code in functions that scale to zero", "k": 3})
    assert r.status_code == 200
    body = r.json()
    assert len(body["results"]) == 3
    assert body["results"][0]["doc_id"] == "deployment"


def test_lambda_handler_returns_results() -> None:
    resp = handler({"queryStringParameters": {"q": "verify the identity of a caller with tokens"}})
    assert resp["statusCode"] == 200
    body = json.loads(resp["body"])
    assert body["results"][0]["doc_id"] == "auth"


def test_lambda_handler_rejects_missing_query() -> None:
    resp = handler({"queryStringParameters": {}})
    assert resp["statusCode"] == 400
    assert "error" in json.loads(resp["body"])
