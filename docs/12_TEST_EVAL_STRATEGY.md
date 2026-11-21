# Test & Evaluation Strategy
1. Unit: chunking, BM25, metrics, security scanner, lifecycle diff.
2. Integration: corpus→retrieve→context→generate→evaluate.
3. Golden fixtures: deterministic demo questions.
4. Oracle-context: diagnose retrieval vs generation.
5. Controlled experiments: one independent variable at a time.
6. Robustness: malicious instruction, stale/conflicting evidence, missing evidence.
7. Live models: repeated stochastic runs; clearly tagged as live measurements.
8. Human/judge: later human-labeled calibration subset and judge disagreement report.
