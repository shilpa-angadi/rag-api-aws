# Changelog

2026-12-12 | initial build | keyless lexical RAG retrieval API: hand-written TF-IDF + cosine over an 8-doc corpus, served via FastAPI (/health, /search) and an AWS Lambda handler; AWS SAM template in infra/ validated by cfn-lint in CI, not deployed. Retrieval: recall@3 0.833, MRR 0.859 over 12 labelled queries.
2026-12-12 | evalset.py | added 2 paraphrase queries (no shared content words) after the first run came back a too-clean recall@3 1.000 / MRR 1.000 (Rule 3); they correctly fall outside top-3 (ranks 7, 6), exposing the lexical ceiling. recall@3 1.000 -> 0.833, MRR 1.000 -> 0.859.
2026-12-12 | core.py | replaced a module global singleton with functools.lru_cache for the shared retriever (ruff PLW0603).
Gate floors: recall@3 0.80, MRR 0.70. CI: lint / test (3.12+3.13) / eval / iac (cfn-lint) / attribution / secrets.
