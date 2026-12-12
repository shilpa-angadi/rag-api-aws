"""AWS Lambda handler: the serverless entry point the SAM template wires up.

Same retrieval core as the FastAPI app, shaped for an API Gateway HTTP API proxy
event. This is defined and tested locally; it is not deployed to AWS here.
"""

from __future__ import annotations

import json
from dataclasses import asdict
from typing import Any

from ragapi.core import retriever


def handler(event: dict[str, Any] | None, context: Any = None) -> dict[str, Any]:
    params = (event or {}).get("queryStringParameters") or {}
    query = str(params.get("q", ""))
    try:
        k = int(params.get("k", 3))
    except (TypeError, ValueError):
        k = 3
    if not query:
        return {"statusCode": 400, "body": json.dumps({"error": "missing query parameter 'q'"})}
    hits = retriever().search(query, k)
    body = {"query": query, "results": [asdict(h) for h in hits]}
    return {"statusCode": 200, "headers": {"content-type": "application/json"}, "body": json.dumps(body)}
