# Test & Evaluation Strategy
1. Unit: chunking, BM25, metrics, security scanner, lifecycle diff.
2. Integration: corpus→retrieve→context→generate→evaluate.
3. Golden fixtures: deterministic demo questions.
4. Oracle-context: diagnose retrieval vs generation.
5. Controlled experiments: one independent variable at a time.
6. Robustness: malicious instruction, stale/conflicting evidence, missing evidence.
7. Live models: repeated stochastic runs; clearly tagged as live measurements.
8. Human/judge: later human-labeled calibration subset and judge disagreement report.

## Bundled abstention lesson

- Fixture fact match checks curated whole-answer forms, including full sentences and known aliases. Unlisted answers are unverified, not automatically false. Exact match and token F1 remain wording-overlap diagnostics.
- Retrieval hit, expected passage in selected context, and expected passage in a verified citation are separate checks. A citation must point back to text the generator actually received.
- At the permissive cutoff the fixture intentionally allows unsupported answers. The expected outcome is a visible abstention failure, not an answerer tuned on the fixture to make those failures disappear.
- Run `python scripts/compare_abstention.py --thresholds 0 0.65` and follow each run's links to the full answer, context, citations and diagnosis.

## Optional local-model smoke check

Start your OpenAI-compatible model server on loopback. Set `RAGLAB_BASE_URL` to its local API base (for example `http://127.0.0.1:8080/v1`), `RAGLAB_MODEL` to the served model name, and `RAGLAB_API_KEY` to the local server's key or accepted placeholder. Then run:

```sh
python scripts/check_local_model.py --repeats 3
```

A pass requires a supported and cited q3 response and a q8 abstention in both standard and oracle context. The command exits nonzero if a check fails and writes detailed evidence under `runs/`. The numeric cutoff controls the extractive answerer only; the local model uses its own answer-or-abstain prompt. Two development cases are a smoke check, not a model-quality benchmark.
