"""The eval gate. Floors below the measured recall@3 and MRR to catch regressions;
lexical retrieval misses paraphrases, so the gate does not demand perfection."""

from __future__ import annotations

from dataclasses import dataclass

from ragapi.evaluate import EvalReport

MIN_RECALL_AT_3 = 0.80
MIN_MRR = 0.70


@dataclass(frozen=True)
class GateResult:
    passed: bool
    reason: str


def check_gate(report: EvalReport, *, min_recall: float = MIN_RECALL_AT_3, min_mrr: float = MIN_MRR) -> GateResult:
    passed = report.recall_at_k >= min_recall and report.mrr >= min_mrr
    miss = "; ".join(f"{r.query[:28]}...(rank {r.rank})" for r in report.misses)
    reason = f"recall@{report.k} {report.recall_at_k:.3f}, MRR {report.mrr:.3f} over {report.n}" + (
        f"; outside top-{report.k}: {miss}" if miss else ""
    )
    return GateResult(passed=passed, reason=reason)
