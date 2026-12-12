"""Retrieval core, the eval numbers, the gate, and the documented paraphrase misses."""

from __future__ import annotations

from ragapi.core import Retriever
from ragapi.evaluate import EvalReport, QueryResult, run_eval
from ragapi.gate import check_gate


def test_clear_query_ranks_gold_first() -> None:
    hits = Retriever().search("run code in functions that scale to zero", k=3)
    assert hits[0].doc_id == "deployment"


def test_search_respects_k() -> None:
    assert len(Retriever().search("caching responses", k=2)) == 2


def test_eval_numbers() -> None:
    r = run_eval(k=3)
    assert r.n == 12
    assert abs(r.recall_at_k - 0.833) < 0.01
    assert r.mrr > 0.80
    assert len(r.misses) == 2


def test_paraphrase_queries_are_missed() -> None:
    # pure paraphrases with no shared content words fall outside top-3 (lexical limit)
    missed = {r.query for r in run_eval(k=3).misses}
    assert "represent sentences as points in space" in missed
    assert "throttle abusive callers" in missed


def test_gate_passes_on_measured() -> None:
    assert check_gate(run_eval()).passed


def test_gate_fails_when_nothing_retrieved() -> None:
    weak = EvalReport(k=3, results=tuple(QueryResult(f"q{i}", "x", None) for i in range(10)))
    g = check_gate(weak)
    assert not g.passed  # recall 0, MRR 0
