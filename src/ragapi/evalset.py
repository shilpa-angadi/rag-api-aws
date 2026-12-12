"""Labelled retrieval queries: each maps to the single relevant document id."""

from __future__ import annotations

QUERIES: tuple[tuple[str, str], ...] = (
    ("how do I store responses to avoid recomputing them", "caching"),
    ("limit the number of requests a client can make in a window", "rate_limiting"),
    ("find the most relevant documents for a question", "retrieval"),
    ("turn text into vectors for semantic search", "embeddings"),
    ("verify the identity of a caller with tokens", "auth"),
    ("record events as machine-readable entries for debugging and audit", "logging"),
    ("run code in functions that scale to zero", "deployment"),
    ("catch regressions with automated checks before release", "testing"),
    # harder: lexical mismatch ("hammering"/"endpoint" vs "requests"/"window"), still shares "client"
    ("stop one client from hammering the endpoint", "rate_limiting"),
    ("rank passages by tf-idf relevance", "retrieval"),
    # pure paraphrases with no shared content words — lexical retrieval is expected to miss these,
    # which is exactly why vector embeddings exist (see the "embeddings" document)
    ("represent sentences as points in space", "embeddings"),
    ("throttle abusive callers", "rate_limiting"),
)
