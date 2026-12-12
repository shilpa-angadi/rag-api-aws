"""The bundled document set the API retrieves over."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Doc:
    doc_id: str
    title: str
    text: str


DOCS: tuple[Doc, ...] = (
    Doc(
        "caching",
        "Caching",
        "Caching stores the response to a request so that repeated or similar "
        "requests are served from memory without recomputing the answer, lowering latency and cost.",
    ),
    Doc(
        "rate_limiting",
        "Rate limiting",
        "Rate limiting caps how many requests a single client may "
        "make within a time window, rejecting the excess to protect the service from overload and abuse.",
    ),
    Doc(
        "retrieval",
        "Retrieval",
        "Retrieval ranks documents by relevance to a query using lexical "
        "scoring such as TF-IDF or BM25, or vector similarity, returning the most relevant passages.",
    ),
    Doc(
        "embeddings",
        "Embeddings",
        "Embeddings map text to numeric vectors so that semantic "
        "similarity becomes geometric distance, enabling semantic search beyond exact keyword matches.",
    ),
    Doc(
        "auth",
        "Authentication",
        "Authentication verifies the identity of a caller; API keys and "
        "OAuth tokens are common methods, and tokens should be scoped and rotated regularly.",
    ),
    Doc(
        "logging",
        "Logging",
        "Structured logging records each event as a machine-readable entry with "
        "fields, making debugging, auditing and alerting far easier than parsing free-form text.",
    ),
    Doc(
        "deployment",
        "Serverless deployment",
        "Serverless deployment runs code in managed functions "
        "that scale to zero when idle, such as AWS Lambda behind an API Gateway, billed per request.",
    ),
    Doc(
        "testing",
        "Testing",
        "Automated tests catch regressions before release; unit tests check a "
        "single function in isolation while integration tests check that components work together.",
    ),
)


def by_id(doc_id: str) -> Doc | None:
    return next((d for d in DOCS if d.doc_id == doc_id), None)
