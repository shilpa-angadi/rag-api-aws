"""Command line: search the corpus, or run the retrieval eval."""

from __future__ import annotations

import sys

import typer

from ragapi.core import retriever
from ragapi.evaluate import run_eval
from ragapi.gate import check_gate

app = typer.Typer(add_completion=False, help="Keyless lexical RAG retrieval over a bundled corpus.")


@app.callback()
def main() -> None:
    """TF-IDF retrieval API; AWS SAM infra is in infra/ (validated, not deployed)."""


@app.command()
def search(query: str, k: int = 3) -> None:
    """Retrieve the top-k documents for a query, with citations."""
    for hit in retriever().search(query, k):
        typer.echo(f"[{hit.score:.3f}] {hit.doc_id} — {hit.title}")


@app.command()
def eval(check: bool = False, k: int = 3) -> None:
    """Score retrieval quality (recall@k, MRR) on the labelled queries."""
    report = run_eval(k=k)
    gate = check_gate(report)
    typer.echo(gate.reason)
    if check:
        typer.echo(f"GATE: {'PASS' if gate.passed else 'FAIL'}")
        if not gate.passed:
            sys.exit(1)


if __name__ == "__main__":
    app()
