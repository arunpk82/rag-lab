# RAG Lab Architecture
**Version:** 0.1

## 1. Architectural objective
Every stage is independently inspectable, replaceable, and measurable.

## 2. Logical flow

```text
                ┌──────────────────────────┐
                │  Corpus / Dataset Store  │
                │ docs + versions + qsets  │
                └─────────────┬────────────┘
                              │
                    ┌─────────▼─────────┐
                    │ Ingestion Adapter │
                    └─────────┬─────────┘
                              │
                    ┌─────────▼─────────┐
                    │ Parser / Extractor│
                    │ text/tables/pages │
                    └─────────┬─────────┘
                              │
                    ┌─────────▼─────────┐
                    │ Chunking + Metadata│
                    └─────────┬─────────┘
                              │
          ┌───────────────────┴───────────────────┐
          │                                       │
  ┌───────▼────────┐                      ┌───────▼────────┐
  │ Lexical Index   │                      │ Dense Index     │
  │ BM25 baseline   │                      │ embeddings      │
  └───────┬────────┘                      └───────┬────────┘
          └───────────────────┬───────────────────┘
                              │
                    ┌─────────▼─────────┐
                    │ Query Processing   │
                    │ raw/rewrite/filter │
                    └─────────┬─────────┘
                              │
                    ┌─────────▼─────────┐
                    │ Retrieval          │
                    │ lexical/dense/hybrid│
                    └─────────┬─────────┘
                              │
                    ┌─────────▼─────────┐
                    │ Reranking          │
                    │ optional           │
                    └─────────┬─────────┘
                              │
                    ┌─────────▼─────────┐
                    │ Context Assembly   │
                    │ select/order/trim  │
                    └─────────┬─────────┘
                              │
                    ┌─────────▼─────────┐
                    │ Generator Adapter  │
                    │ fixed per experiment│
                    └─────────┬─────────┘
                              │
                    ┌─────────▼─────────┐
                    │ Citation Resolver  │
                    │ source/page/chunk  │
                    └─────────┬─────────┘
                              │
                    ┌─────────▼─────────┐
                    │ Answer + Abstain   │
                    └─────────┬─────────┘
                              │
                    ┌─────────▼─────────┐
                    │ Evaluation Layer   │
                    │ retrieval/gen/ops  │
                    └────────────────────┘
```

## 3. Control plane
Every run gets:
- `run_id`
- `experiment_id`
- code commit/hash
- corpus version
- question-set version
- parser version
- chunker configuration
- index version
- retriever configuration
- embedding model/version if used
- reranker model/version if used
- generator model/version
- prompt version
- context budget
- seed / temperature / stochastic settings
- cache namespace
- timestamp
- environment/hardware metadata

## 4. Inspectable artifacts
For every question, preserve:
1. raw question,
2. rewritten query if any,
3. filters,
4. raw retrieved candidates,
5. retrieval scores,
6. reranked order and scores,
7. chosen context,
8. omitted candidates and reason,
9. assembled prompt/context token count,
10. generated answer,
11. claim/citation mapping,
12. abstention decision,
13. retrieval metrics,
14. generation metrics,
15. latency and cost,
16. failure attribution.

## 5. Data separation
```text
data/
  corpus/                 # retrievable documents only
  questions/
    dev/
    protected_test/
  labels/                 # NEVER indexed
    reference_answers/
    evidence_qrels/
    human_annotations/
    judge_calibration/
```

## 6. Interfaces
Keep adapters narrow:
- `Parser.parse(document) -> ParsedDocument`
- `Chunker.chunk(parsed_document, config) -> Chunk[]`
- `Indexer.build(chunks, config) -> IndexRef`
- `Retriever.search(query, k, filters) -> Candidate[]`
- `Reranker.rank(query, candidates) -> Candidate[]`
- `ContextBuilder.build(candidates, token_budget) -> Context`
- `Generator.answer(question, context, prompt) -> Answer`
- `Evaluator.evaluate(run_artifacts, labels) -> Metrics`

## 7. Failure attribution taxonomy
- `PARSE_FAILURE`
- `CHUNKING_FAILURE`
- `INDEX_FAILURE`
- `QUERY_FAILURE`
- `RETRIEVAL_MISS`
- `RANKING_FAILURE`
- `CONTEXT_SELECTION_FAILURE`
- `GENERATION_FAILURE_WITH_GOOD_CONTEXT`
- `CITATION_FAILURE`
- `ABSTENTION_FAILURE`
- `DATASET_OR_LABEL_ISSUE`
- `UNKNOWN`

## 8. Oracle-context path
The evaluator can bypass retrieval and pass known supporting evidence directly to the same context builder/generator.

Interpretation:
- bad normal-RAG + good oracle → retrieval/context problem likely
- bad normal-RAG + bad oracle → generation/prompt/evidence-label issue likely
- good retrieval metrics + bad answer → generation/context/citation issue likely

## 9. Cross-lab boundaries
- RAG Lab: retrieval + grounding
- Memory Lab: retained information across interactions
- Metric Eval Lab: validate metric behavior
- Agent Harness Lab: execution/control loops
- SLM Lab: model selection/adaptation

M1 has no runtime dependency on another lab.
