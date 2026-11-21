# RAG Lab Milestone Plan
**Version:** 0.1

## M1 — Walking RAG Baseline
Goal: one reproducible, inspectable RAG pipeline with retrieval and generation evaluated separately.

Capabilities:
- versioned corpus
- dev + protected test question sets
- simple parser
- deterministic chunking
- one baseline retriever
- one fixed generator
- source-aware citations
- unanswerable handling
- retrieval report
- generation report
- oracle-context run
- stage-level latency/token/cost accounting

No dashboard required.

## M2 — Representation Lab
Focus:
- PDF parsing
- tables
- chunk size/overlap
- structure-aware chunking
- metadata
- parser/chunker failure analysis

Gate: demonstrate at least one controlled representation experiment with an interpretable result.

## M3 — Retrieval Lab
Compare on identical corpus/questions:
- lexical BM25
- dense
- hybrid
- metadata filtering

Gate: same generator, prompt, context budget, corpus snapshot, and questions.

## M4 — Ranking & Query Lab
- query rewriting
- reranking
- top-k sensitivity
- candidate pool size
- filters
- ranking diagnostics

Gate: added complexity must beat a simpler baseline on predefined metrics or be recorded as not justified.

## M5 — Context Engineering Lab
- context selection
- ordering
- deduplication
- compression
- token budget
- lost-in-the-middle style tests

Gate: controlled experiments with retrieval held constant.

## M6 — Grounding & Abstention
- claim support
- citation correctness
- citation completeness
- answerable/unanswerable calibration
- conflicting evidence
- missing evidence

Gate: human-labeled calibration subset + judge disagreement report.

## M7 — Corpus Lifecycle
- add/update/delete
- freshness
- versioned snapshots
- cache/index isolation
- stale-result detection

Gate: deterministic corpus mutation tests.

## M8 — Robustness & Adversarial Retrieval
- misleading near-match documents
- malicious document instructions
- conflict injection
- source authority metadata
- irrelevant high-score retrieval

Gate: explicit attack set and failure taxonomy.

## M9 — Advanced Retrieval
Only if justified:
- multi-hop
- graph retrieval
- corrective RAG
- agentic/adaptive retrieval

Gate: compare against M3–M6 baselines and quantify marginal benefit/cost.
