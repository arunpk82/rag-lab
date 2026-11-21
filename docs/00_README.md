# Personal RAG Lab — Phase 1 Plan

## Purpose
Build a personal, reproducible laboratory for understanding retrieval-augmented generation by controlled experimentation.

**Central question:** Which retrieval and grounding choices produce reliable, well-supported answers, under what conditions, and at what cost?

## Design principles
1. Learn through controlled experiments, not feature accumulation.
2. Separate pipeline stages so failures can be attributed to parsing, retrieval, context assembly, or generation.
3. Keep one authoritative project tracker.
4. Distinguish `implemented` from `experimentally_verified`.
5. Preserve negative results.
6. Keep benchmark answer keys and evaluation annotations outside the retrieval index.
7. Establish simple baselines before graph, corrective, multi-hop, or agentic retrieval.
8. M1 must run without depending on the Memory, Metric Eval, Agent Harness, or SLM labs.

## Files
- `01_PRD.md` — product/research requirements
- `02_ARCHITECTURE.md` — inspectable system architecture
- `03_MILESTONES.md` — milestone plan
- `04_PROJECT_TRACKER.md` — authoritative status tracker
- `05_EXPERIMENT_TRACKER.md` — experiment registry
- `06_LEARNING_COVERAGE.md` — concept → experiment → observable learning
- `07_DECISIONS_RISKS_BUDGET.md` — decision log, risk register, compute budget

## Status vocabulary
- `planned`
- `in_progress`
- `implemented`
- `experimentally_verified`
- `blocked`
- `deferred`

`implemented` means the capability exists and passes engineering checks.
`experimentally_verified` means a controlled experiment produced interpretable evidence supporting or rejecting the intended claim.

## M1 in one sentence
A versioned corpus + labeled QA set + one simple retriever + one fixed generator + citations + abstention + stage-separated evaluation report, all reproducible from a clean checkout.
