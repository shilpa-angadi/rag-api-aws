"""FastAPI app: the local / container runtime for the retrieval API."""

from __future__ import annotations

from dataclasses import asdict

from fastapi import FastAPI

from ragapi.core import retriever

app = FastAPI(title="rag-api-aws", version="0.1.0")


@app.get("/health")
def health() -> dict[str, object]:
    return {"status": "ok", "docs": len(retriever().docs)}


@app.get("/search")
def search(q: str, k: int = 3) -> dict[str, object]:
    hits = retriever().search(q, k)
    return {"query": q, "results": [asdict(h) for h in hits]}
