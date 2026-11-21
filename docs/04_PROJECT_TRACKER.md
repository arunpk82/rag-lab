# RAG Lab — Authoritative Project Tracker
**Version:** 0.1  
**Rule:** This is the single source of truth for project status.

| ID | Milestone | Deliverable | Acceptance criterion | Dependencies | Status | Evidence |
|---|---|---|---|---|---|---|
| RAG-001 | M1 | Repository skeleton | Clean structure for src/data/configs/runs/tests/docs | None | planned | — |
| RAG-002 | M1 | Dataset manifest | Corpus, dev, protected-test and label versions recorded | RAG-001 | planned | — |
| RAG-003 | M1 | Baseline corpus | Public/licensed corpus snapshot reproducibly created | RAG-002 | planned | — |
| RAG-004 | M1 | Labeled QA set | Answerable + unanswerable questions, reference answers, evidence locations; labels excluded from index | RAG-003 | planned | — |
| RAG-005 | M1 | Parser | Source text and source coordinates preserved | RAG-003 | planned | — |
| RAG-006 | M1 | Chunker | Deterministic chunks with source/page/section metadata | RAG-005 | planned | — |
| RAG-007 | M1 | Baseline index | Rebuildable, versioned index | RAG-006 | planned | — |
| RAG-008 | M1 | Baseline retriever | Returns ranked candidates + scores + source IDs | RAG-007 | planned | — |
| RAG-009 | M1 | Context builder | Deterministic top-k context within fixed budget | RAG-008 | planned | — |
| RAG-010 | M1 | Generator adapter | Fixed prompt/model config, answer + abstain path | RAG-009 | planned | — |
| RAG-011 | M1 | Citation mapping | Answer citations resolve to retrieved source units | RAG-010 | planned | — |
| RAG-012 | M1 | Retrieval evaluator | Recall@k + ranking/irrelevance diagnostics with declared denominators | RAG-004,RAG-008 | planned | — |
| RAG-013 | M1 | Generation evaluator | correctness/support/citation/abstention metrics | RAG-004,RAG-011 | planned | — |
| RAG-014 | M1 | Oracle-context run | Same generator evaluated with known support evidence | RAG-004,RAG-010 | planned | — |
| RAG-015 | M1 | Operations metrics | stage latency, token usage, index time/storage, measured/estimated cost labeled clearly | RAG-007,RAG-010 | planned | — |
| RAG-016 | M1 | Inspectable report | Per-question evidence + answer + failure attribution + aggregate metrics | RAG-012:RAG-015 | planned | — |
| RAG-017 | M1 | Reproducible run | One command/config reproduces accepted M1 report from clean environment | RAG-001:RAG-016 | planned | — |
| RAG-018 | M1 | M1 experimental verification | Baseline results interpreted; at least 3 observed failure cases classified | RAG-017 | planned | — |
| RAG-020 | M2 | PDF/table parsing experiments | Controlled parser comparison | M1 | planned | — |
| RAG-030 | M2 | Chunking experiments | chunk size/overlap/structure tested under controls | M1 | planned | — |
| RAG-040 | M3 | BM25 baseline | lexical result set recorded | M1 | planned | — |
| RAG-041 | M3 | Dense baseline | dense result set recorded | RAG-040 | planned | — |
| RAG-042 | M3 | Hybrid comparison | hybrid compared fairly to lexical+dense | RAG-041 | planned | — |
| RAG-050 | M4 | Query/rerank experiments | incremental value quantified | M3 | planned | — |
| RAG-060 | M5 | Context experiments | selection/order/compression/budget tested | M4 | planned | — |
| RAG-070 | M6 | Grounding/abstention experiments | human calibration + disagreement visible | M5 | planned | — |
| RAG-080 | M7 | Corpus lifecycle suite | updates/deletes/freshness/isolation verified | M1 | planned | — |
| RAG-090 | M8 | Adversarial suite | malicious/misleading/conflicting docs tested | M6 | planned | — |
| RAG-100 | M9 | Advanced retrieval experiments | complexity justified vs simple baseline | M3-M8 | deferred | — |

## Status semantics
- `implemented` ≠ `experimentally_verified`
- A deliverable may be technically complete but remain only `implemented` until evidence supports its learning objective.
