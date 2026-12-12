# Results — lexical RAG retrieval

**Retriever:** `ragapi.core.Retriever` (hand-written TF-IDF + cosine, keyless). **Data:** 8-document
corpus (`ragapi.corpus`), 12 labelled queries (`ragapi.evalset`). **Scored** by rank of the single gold
document in the full ranking. Deterministic.

| metric | value |
|--------|-------|
| recall@3 | 0.833 (10/12) |
| MRR (full ranking) | 0.859 |

## The two misses

Both are pure paraphrases with no content-word overlap with their gold document, so lexical scoring
cannot rank them:

- "represent sentences as points in space" -> embeddings (rank 7)
- "throttle abusive callers" -> rate_limiting (rank 6)

This is the lexical-retrieval ceiling, not a bug — it is the gap vector embeddings close.

## Note on the first run (Rule 3)

The first eval was recall@3 1.000 / MRR 1.000. The corpus is small and well-separated, so every
in-vocabulary query ranked its gold document first. A flat 1.0 hides the method's real weakness, so two
paraphrase queries were added to make the ceiling visible. The numbers above include them.

## Gate

`ragapi eval --check` requires recall@3 >= 0.80 and MRR >= 0.70 (below the measured values). Current: PASS.

## Infrastructure

`infra/template.yaml` (AWS SAM) is validated by cfn-lint in CI. It is not deployed — no AWS account, no
live resources.
