# RAG Lab Learning-Coverage Matrix
**Version:** 0.1

| Concept | Experiment | Observable demonstration of understanding |
|---|---|---|
| Parsing fidelity | EXP-RAG-012 + M2 parser comparison | Show a question that fails because evidence was lost/mangled during parsing |
| Chunk size | EXP-RAG-010 | Explain recall/context trade-off with measured results |
| Chunk overlap | EXP-RAG-011 | Show boundary case improved or unchanged and quantify index cost |
| Structure-aware chunking | EXP-RAG-012 | Compare same evidence under naive vs structure-aware segmentation |
| Metadata | M2/M3 filtering experiment | Demonstrate metadata improves precision or creates false exclusions |
| Lexical retrieval | EXP-RAG-020 baseline | Identify query types where exact-term matching wins |
| Dense retrieval | EXP-RAG-020 baseline | Identify semantically matched cases lexical retrieval misses |
| Hybrid retrieval | EXP-RAG-020 | Quantify marginal recall/ranking benefit vs both baselines |
| Query rewriting | EXP-RAG-031 | Show both improved and degraded cases |
| Filtering | M4 controlled test | Show effect on candidate set and false-negative risk |
| Reranking | EXP-RAG-030 | Show rank changes, quality gain, and latency cost |
| Context selection | EXP-RAG-040 | Trace why chunks were retained/dropped |
| Context ordering | M5 order experiment | Demonstrate ordering effect with retrieval held fixed |
| Context compression | M5 compression experiment | Compare support density, answer quality, tokens |
| Token budget | EXP-RAG-041 | Plot/describe quality-vs-budget curve and failure point |
| Grounding | M6 | Map answer claims to supporting source spans |
| Citation accuracy | M6 | Distinguish citation presence from citation correctness |
| Abstention | EXP-RAG-050 | Show answerable/unanswerable confusion matrix |
| Retrieval vs generation diagnosis | EXP-RAG-002 | Use oracle context to attribute failures |
| Corpus updates | M7 | Demonstrate new evidence becomes retrievable |
| Deletions | M7 | Demonstrate deleted evidence cannot leak via index/cache |
| Freshness | M7 | Show version/freshness selection behavior |
| Index isolation | EXP-RAG-060 | Demonstrate no cross-version contamination |
| Conflicting evidence | M6/M8 | Show conflict detection/handling behavior |
| Misleading retrieval | M8 | Show high-score but wrong-evidence failure |
| Malicious doc instructions | EXP-RAG-070 | Demonstrate attack and mitigation |
| Multi-hop retrieval | M9 | Only after baseline: show task class that truly requires it |
| Graph retrieval | M9 | Show measurable benefit vs hybrid/rerank baseline |
| Corrective RAG | M9 | Show correction trigger improves a defined failure class |
| Agentic retrieval | M9 | Show adaptive retrieval benefit exceeds added latency/cost/variance |
