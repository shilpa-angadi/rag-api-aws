# rag-api-aws

[![CI](https://github.com/shilpa-angadi/rag-api-aws/actions/workflows/ci.yml/badge.svg)](https://github.com/shilpa-angadi/rag-api-aws/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A **keyless** retrieval API for RAG: TF-IDF lexical search over a bundled corpus, returning ranked
passages with citations. It ships as a **FastAPI** app and as an **AWS Lambda** handler wired up by an
**AWS SAM** template — the infrastructure is **validated in CI (cfn-lint) but not deployed**, so running
this repo costs nothing and needs no AWS account or keys.

## Demo

<img src="assets/demo.svg" alt="rag-api-aws demo" width="720">

```console
$ uv run ragapi search "run code in functions that scale to zero"
[0.448] deployment — Serverless deployment
[0.088] testing — Testing
[0.065] embeddings — Embeddings
```

The top retrieved passages with similarity scores and citations for a query.


## Why it's built this way

The point is to show the *shape* of a serverless RAG retrieval service — the retrieval core, the HTTP
contract, the Lambda entry point, and the IaC — honestly and for free. No managed vector DB, no embedding
API, no live AWS. The retriever is hand-written TF-IDF + cosine (no ML library), so the whole thing runs
in-process and is fully testable.

## Retrieval quality

Labelled queries (`ragapi.evalset`), scored with `uv run ragapi eval`:

| metric | value |
|--------|-------|
| **recall@3** | **0.833** (10/12) |
| **MRR** (full ranking) | **0.859** |

The two misses are honest and expected: **"represent sentences as points in space"** (→ embeddings) and
**"throttle abusive callers"** (→ rate limiting) are **pure paraphrases with no shared content words**, so
a lexical retriever cannot find them and they fall to ranks 7 and 6. That is precisely the limitation
vector embeddings exist to fix — and the corpus even contains a document explaining it. The eval keeps
these cases in rather than deleting them, so the number reflects lexical retrieval's real ceiling.

The eval was initially a flat **recall@3 1.000 / MRR 1.000** — the corpus is small and well-separated, so
every in-vocabulary query ranked its gold document first. That is too clean to be informative, so the two
paraphrase queries were added to surface the lexical limit; see CHANGELOG.

## Run it

```bash
uv sync
uv run ragapi search "run code in functions that scale to zero"   # ranked hits with scores
uv run ragapi eval --check                                        # the CI gate (recall@3 >= 0.80, MRR >= 0.70)

# serve the HTTP API locally
uv run uvicorn ragapi.app:app --reload     # GET /health, GET /search?q=...&k=3
```

## Infrastructure (`infra/template.yaml`)

An AWS SAM template describing a Lambda function (`ragapi.handler.handler`, arm64, python3.12) behind an
HTTP API with `/search` and `/health` routes. CI runs **cfn-lint** against it on every push. It is **not
deployed from this repo** — deploying would mean `sam build && sam deploy`, which requires an AWS account;
that step is deliberately omitted.

## Scope and honesty

- **Lexical, not semantic.** No embeddings — paraphrases with no shared words are missed by design.
- **IaC validated, not deployed.** cfn-lint proves the template is well-formed; it does not prove a live
  deploy works. No AWS resources are created.
- **Small synthetic corpus.** 8 documents; the retrieval numbers describe this corpus, not the open web.
