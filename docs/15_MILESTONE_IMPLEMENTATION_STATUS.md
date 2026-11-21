# Milestone Implementation Status

| Milestone | Capability state | Experimental state |
|---|---|---|
| M1 Baseline | Implemented | Fixture evidence generated; not benchmark-verified |
| M2 Representation | Implemented: text/PDF/HTML/CSV parsing, chunk controls | Presets runnable; PDF/table benchmark not yet verified |
| M3 Retrieval | Implemented: BM25, TF-IDF semantic baseline, hybrid/RRF | Fixture comparison generated; external benchmark pending |
| M4 Query/Ranking | Implemented: deterministic rewrite, filters, rerank | Fixture comparison generated; not generalized |
| M5 Context | Implemented: budget/order/dedupe/compress | Presets runnable; controlled larger-corpus evidence pending |
| M6 Grounding | Implemented: citations, support, answer, abstention metrics, oracle | Fixture evidence generated; human/judge calibration pending |
| M7 Lifecycle | Implemented: version/diff/isolation primitives | Deletion fixture passes; full mutation matrix pending |
| M8 Robustness | Implemented: injection scanner + malicious/conflicting fixtures | Attack fixture exists; live-model attack evaluation pending |
| M9 Advanced | Interfaces/hooks only, disabled by design | Not verified; must earn activation through baseline evidence |

**Rule:** implemented never implies experimentally verified.
