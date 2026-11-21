# RAG Lab PRD
**Version:** 0.1  
**Phase:** Planning  
**Status:** Proposed

## 1. Goal
Create a personal experimental workbench for learning and demonstrating reliable retrieval-augmented generation through reproducible, controlled experiments.

### Central question
**Which retrieval and grounding choices produce reliable, well-supported answers, under what conditions, and at what cost?**

## 2. Primary user
The primary user is the lab owner acting as:
- experiment designer,
- system builder,
- evaluator,
- investigator of failure modes.

The lab is not initially optimized for external end users.

## 3. Learning objectives
The lab must make it possible to explain:
1. why a retrieval configuration succeeds,
2. where it fails,
3. whether failure originates in parsing, retrieval, context assembly, or generation,
4. what intervention improves it,
5. what the intervention costs in latency, tokens, indexing effort, and model cost,
6. when added RAG complexity is justified by evidence.

## 4. Core experiment questions
### Ingestion and representation
- How do parsing quality, document structure, tables, metadata, chunk size, and overlap affect evidence retrieval?
- When do layout-aware or structure-aware chunks outperform naive text chunks?

### Retrieval
- When does lexical retrieval beat dense retrieval?
- When does dense retrieval beat lexical?
- When does hybrid retrieval outperform both?
- What is the marginal value of query rewriting, metadata filtering, and reranking?

### Context construction
- How do ordering, deduplication, compression, and token budgets affect answer quality?
- When does more context reduce quality?

### Generation and grounding
- Can the generator answer correctly when the gold evidence is supplied?
- Are claims supported by cited evidence?
- Are citations attached to the right source span?
- Does the system abstain when evidence is missing or conflicting?

### Robustness
- What happens under missing evidence, misleading retrieval, stale documents, conflicting sources, and malicious instructions embedded in documents?

## 5. In scope
Progressively cover:
- document ingestion and parsing, including PDF and tables,
- chunking, overlap, structure, metadata,
- embedding and index choices,
- lexical, dense, hybrid retrieval,
- query rewriting, filters, reranking,
- context selection, ordering, compression, budgets,
- grounded answering, citations, abstention,
- corpus add/update/delete/freshness/index isolation,
- adversarial and failure-mode experiments,
- oracle-context diagnosis,
- latency/token/indexing/cost measurement,
- deterministic checks + human labels + calibrated model judges.

## 6. Later scope
Only after strong baselines:
- graph retrieval,
- multi-hop retrieval,
- corrective RAG,
- agentic retrieval,
- adaptive routing across retrievers.

Each requires evidence of incremental value against a simpler baseline.

## 7. Explicit exclusions for early milestones
- company code, company systems, or proprietary data,
- production multi-tenant SaaS,
- elaborate auth/RBAC,
- vector database benchmarking at internet scale,
- fine-tuning models,
- long-term conversational memory,
- autonomous agent planning,
- polished dashboard as a substitute for experiment evidence.

## 8. Data principles
- Use public or appropriately licensed data.
- Maintain immutable corpus/question versions.
- Keep development and protected test questions separate.
- Keep source evidence retrievable.
- Never put reference answers, qrels, judge labels, rationales, or evaluation annotations into the retrieval index.
- Treat benchmark suitability as an explicit decision, not an assumption.

## 9. Evaluation dimensions
### Retrieval
- Evidence Recall@k
- MRR / ranking quality where valid relevance labels exist
- nDCG@k where graded relevance exists
- irrelevant retrieval rate / precision-like diagnostic

### Generation
- answer correctness
- evidence support / faithfulness
- citation correctness
- citation completeness where claim-level labeling exists
- abstention precision/recall or equivalent confusion matrix

### Operations
- p50/p95 latency by stage
- prompt/input/output token usage
- index build time
- storage footprint
- estimated or measured monetary cost

## 10. Acceptance criteria for the lab
The lab is successful when it can:
1. reproduce an experiment from versioned config + data + code,
2. inspect every major pipeline artifact,
3. compare configurations while controlling non-tested variables,
4. independently measure retrieval and generation,
5. diagnose failures using stage-level evidence,
6. run oracle-context experiments,
7. verify corpus updates/deletions and index isolation,
8. show judge-vs-human disagreement rather than hiding it,
9. preserve negative or null experimental findings,
10. generate an evidence-linked experiment record.

## 11. UX workflow
**Select corpus → inspect parsing/chunks → configure pipeline → run questions → inspect retrieval/context/answer → compare configurations → record learning**

The UI is secondary to experiment reproducibility.
