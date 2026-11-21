# RAG Lab Decisions, Risks & Compute Budget
**Version:** 0.1

## A. Decision log

| ID | Decision | Rationale | Status |
|---|---|---|---|
| DEC-RAG-001 | Start with simple retrieval before advanced RAG | Need causal understanding before complexity | proposed |
| DEC-RAG-002 | Keep evaluation labels physically/logically outside the index | Prevent benchmark leakage | proposed |
| DEC-RAG-003 | Measure retrieval and generation separately | End-to-end score cannot localize failures | proposed |
| DEC-RAG-004 | Include oracle-context experiment in M1 | Separates retrieval bottlenecks from generation bottlenecks | proposed |
| DEC-RAG-005 | One authoritative project tracker | Avoid status drift across documents | proposed |
| DEC-RAG-006 | Separate implemented from experimentally verified | Technical completion is not evidence of learning | proposed |
| DEC-RAG-007 | Default M1 data: compact SQuAD 2.0-derived slice, not treated as a ready-made retrieval benchmark | It provides answerable/unanswerable QA and evidence spans; retrieval relevance labels must be constructed explicitly for the chosen corpus slice | proposed |
| DEC-RAG-008 | Add BEIR-style retrieval benchmark in M3, not M1 | Better retrieval comparison, but unnecessary complexity for walking skeleton | proposed |
| DEC-RAG-009 | Start local-first with inexpensive model adapters | Keep experimentation under personal control | proposed |

## B. Risks

| ID | Risk | Impact | Mitigation |
|---|---|---|---|
| RISK-01 | Benchmark leakage into index | Invalid evaluation | strict corpus/labels directories; automated leak check |
| RISK-02 | Dataset not suitable for retrieval measurement | Misleading conclusions | dataset suitability checklist; explicit qrels |
| RISK-03 | LLM judge silently becomes ground truth | Metric illusion | human-labeled calibration set + disagreement table |
| RISK-04 | Changing multiple variables at once | Cannot explain causality | experiment contract with controlled-variable field |
| RISK-05 | Cached results contaminate experiments | False reproducibility | versioned cache namespaces or clean-cache mode |
| RISK-06 | Provider/model drift | Results change over time | exact model IDs, run dates, repeated anchors |
| RISK-07 | Overengineering UI/framework | Slow learning | CLI/report first; UI later |
| RISK-08 | Advanced RAG added without evidence | Complexity without value | baseline gate before M9 |
| RISK-09 | Cost grows with repeated judge/generator calls | Budget pressure | tiny M1 sets, cache immutable calls, staged evaluation |
| RISK-10 | False confidence from small benchmark | Poor external validity | label findings as local; later add heterogeneous benchmark |

## C. Proposed personal compute budget

### M1 default
- Corpus: ~50–100 source passages/doc units
- Dev questions: ~30–50
- Protected test: ~20–30
- Answerable/unanswerable mix: approximately balanced enough to measure abstention behavior
- Retriever: local BM25 initially
- Generator: one low-cost API model OR local model
- Runs: deterministic generation where possible; 3 repeats only for stochastic tests
- Index: local files / lightweight search library
- Target M1 cash spend: near-zero to low single-digit USD equivalent, excluding existing subscriptions
- Target hardware: ordinary laptop; no GPU required for BM25 baseline

### Escalation rule
Do not introduce GPU-heavy models, hosted vector databases, or paid rerankers until a planned experiment requires them.

## D. M1 dataset suitability checklist
Before freezing M1 data:
- license recorded,
- source documents are available,
- answerable questions have evidence locations,
- unanswerable semantics are understood,
- retrieval relevance labels can be built without leaking answers,
- source and label stores can be separated,
- dev and protected test partitions are independent,
- sample size is sufficient for learning but small enough to inspect manually.

## E. Proposed defaults pending user answers
- Language: English
- Platform: local Python
- Baseline retrieval: BM25
- Baseline generator: low-cost API model available to user; otherwise local small instruct model
- M1 corpus: compact SQuAD 2.0-derived source subset
- Later retrieval benchmark: one BEIR subset
- Reports: Markdown + JSON artifacts
- UI: deferred until after M1 evidence is stable
