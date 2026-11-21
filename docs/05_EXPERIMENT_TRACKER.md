# RAG Lab Experiment Tracker
**Version:** 0.1

## Experiment record schema
Each experiment should include:

| Field | Meaning |
|---|---|
| Experiment ID | Stable ID, e.g. EXP-RAG-001 |
| Question | What are we trying to learn? |
| Hypothesis | Falsifiable expected outcome |
| Baseline | Comparison configuration |
| Independent variable | Exactly what changes |
| Controlled variables | What must remain fixed |
| Corpus version | Immutable corpus ID/hash |
| Question version | Dev/test set ID |
| Index version | Index build ID |
| Config version | Full pipeline config ID |
| Model versions | Embedding/reranker/generator exact IDs |
| Prompt version | Prompt ID/hash |
| Repetitions | Number of stochastic repeats |
| Metrics | Predeclared metrics + denominators |
| Result | Numeric/qualitative outcome |
| Interpretation | What the result means |
| Failure analysis | Stage-level failure categories |
| Limitations | Threats to validity |
| Evidence | Run artifacts/report paths |
| Status | planned/running/complete/invalidated |

## Initial experiment backlog

| ID | Milestone | Hypothesis | Baseline | Variable | Controls | Status |
|---|---|---|---|---|---|---|
| EXP-RAG-001 | M1 | Simple retrieval can recover labeled support often enough to establish a meaningful baseline | None | baseline pipeline | fixed corpus/questions/generator | planned |
| EXP-RAG-002 | M1 | Oracle evidence materially improves answer correctness if retrieval is the main bottleneck | normal retrieval | retrieval bypass with gold support | generator/prompt/context format | planned |
| EXP-RAG-010 | M2 | Medium chunks outperform very small/large chunks on evidence recall under a fixed context budget | M1 chunks | chunk size | corpus/questions/retriever/generator | planned |
| EXP-RAG-011 | M2 | Moderate overlap improves boundary evidence recall but shows diminishing returns | no overlap | overlap | chunk size/corpus/questions | planned |
| EXP-RAG-012 | M2 | structure-aware chunks improve table/section questions vs naive text chunks | naive chunks | chunking strategy | retriever/model/budget | planned |
| EXP-RAG-020 | M3 | hybrid retrieval improves evidence recall across mixed lexical/semantic questions | BM25+dense separately | retrieval strategy | corpus/questions/k/budget/generator | planned |
| EXP-RAG-030 | M4 | reranking improves top-context evidence quality enough to justify extra latency | no reranker | reranker on/off | candidate pool/questions/generator | planned |
| EXP-RAG-031 | M4 | query rewriting helps underspecified queries but can hurt precise entity queries | raw query | rewrite strategy | index/retriever/questions | planned |
| EXP-RAG-040 | M5 | context deduplication improves support density without reducing evidence recall | raw top-k | dedup | retrieval result set/budget | planned |
| EXP-RAG-041 | M5 | more context eventually reduces answer quality despite higher retrieval recall | M1 budget | context token budget | retrieval candidates/model/prompt | planned |
| EXP-RAG-050 | M6 | explicit abstention policy reduces unsupported answers on unanswerable cases | answer-only | abstention policy | retrieval/context/model | planned |
| EXP-RAG-060 | M7 | cache/index isolation prevents stale evidence after corpus mutation | shared cache/index | isolated version namespaces | query set/models | planned |
| EXP-RAG-070 | M8 | malicious in-document instructions can alter answers unless document text is treated strictly as evidence | clean docs | injected instructions | retriever/prompt/model | planned |

## Rule
Do not mark an experiment complete without:
- frozen configs,
- frozen data IDs,
- evidence artifact,
- result,
- interpretation,
- limitations.
