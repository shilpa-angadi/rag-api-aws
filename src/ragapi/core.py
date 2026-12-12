"""Keyless lexical retrieval: TF-IDF vectors and cosine similarity, by hand.

No external ML library and no API keys. The index is built once from the corpus;
a query is scored against every document and the top matches are returned with
the document id and title as a citation.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass
from functools import lru_cache

from ragapi.corpus import DOCS, Doc

_TOKEN = re.compile(r"[a-z0-9]+")


def _tokens(text: str) -> list[str]:
    return _TOKEN.findall(text.lower())


@dataclass(frozen=True)
class Hit:
    doc_id: str
    title: str
    score: float
    snippet: str


class Retriever:
    def __init__(self, docs: tuple[Doc, ...] = DOCS) -> None:
        self.docs = docs
        n = len(docs)
        df: dict[str, int] = {}
        doc_tokens: list[list[str]] = []
        for d in docs:
            toks = _tokens(f"{d.title} {d.text}")
            doc_tokens.append(toks)
            for term in set(toks):
                df[term] = df.get(term, 0) + 1
        self.idf = {t: math.log((n + 1) / (c + 1)) + 1.0 for t, c in df.items()}
        self.vectors = [self._vector(toks) for toks in doc_tokens]

    def _vector(self, tokens: list[str]) -> dict[str, float]:
        tf: dict[str, float] = {}
        for t in tokens:
            tf[t] = tf.get(t, 0.0) + 1.0
        vec = {t: f * self.idf.get(t, 0.0) for t, f in tf.items()}
        norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
        return {t: v / norm for t, v in vec.items()}

    def search(self, query: str, k: int = 3) -> list[Hit]:
        qvec = self._vector(_tokens(query))
        scored: list[Hit] = []
        for doc, dvec in zip(self.docs, self.vectors, strict=True):
            score = sum(w * dvec.get(t, 0.0) for t, w in qvec.items())
            scored.append(Hit(doc.doc_id, doc.title, round(score, 4), doc.text[:120]))
        scored.sort(key=lambda h: (-h.score, h.doc_id))
        return scored[:k]


@lru_cache(maxsize=1)
def retriever() -> Retriever:
    """The shared retriever, built once from the default corpus."""
    return Retriever()
