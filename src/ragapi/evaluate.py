"""Score retrieval quality on the labelled queries: recall@k and MRR (full ranking)."""

from __future__ import annotations

from dataclasses import dataclass

from ragapi.core import Retriever
from ragapi.corpus import DOCS
from ragapi.evalset import QUERIES


@dataclass(frozen=True)
class QueryResult:
    query: str
    gold: str
    rank: int | None  # 1-based rank of the gold doc, None if unranked


@dataclass(frozen=True)
class EvalReport:
    k: int
    results: tuple[QueryResult, ...]

    @property
    def n(self) -> int:
        return len(self.results)

    @property
    def recall_at_k(self) -> float:
        hit = sum(1 for r in self.results if r.rank is not None and r.rank <= self.k)
        return hit / self.n if self.n else 0.0

    @property
    def mrr(self) -> float:
        return sum(1.0 / r.rank for r in self.results if r.rank) / self.n if self.n else 0.0

    @property
    def misses(self) -> tuple[QueryResult, ...]:
        return tuple(r for r in self.results if r.rank is None or r.rank > self.k)


def run_eval(k: int = 3) -> EvalReport:
    retriever = Retriever()
    results: list[QueryResult] = []
    for query, gold in QUERIES:
        hits = retriever.search(query, k=len(DOCS))
        rank = next((i + 1 for i, h in enumerate(hits) if h.doc_id == gold), None)
        results.append(QueryResult(query, gold, rank))
    return EvalReport(k=k, results=tuple(results))
