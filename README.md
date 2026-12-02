# RAG Lab

Learn retrieval-augmented generation by running a small experiment, inspecting its evidence, and changing one setting at a time. The starter corpus is fictional. The default answerer extracts passages using lexical overlap, not a language model. The default runs need no API key and make no network calls after setup.

## Run it locally

Use Python 3.12 for the tested setup. Run these commands from the repository root:

```sh
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell (use instead of the previous line):
# .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Experiment 01: When should a RAG system decline to answer?

**Predict first:** If you raise the abstention cutoff, will you suppress only wrong answers, or some correct ones too? Write down a prediction for q3 (mirror diameter) and q8 (focal length) before running.

```sh
python scripts/compare_abstention.py
```

Both configurations use the same eight development questions, corpus, BM25 retrieval, context settings and extractive answerer. Only the abstention threshold changes. The threshold is a heuristic score cutoff, not a calibrated probability.

| Observed in this fixture | Threshold 0.00 | Threshold 0.65 |
| --- | ---: | ---: |
| Unanswerable questions answered anyway (out of 2) | 2 | 0 |
| Answerable questions withheld (out of 6) | 0 | 2 |

1. Inspect **q7** and **q8**: a quoted passage can be real and still not answer the question.
2. Inspect **q3**: the higher threshold also withholds the correct mirror diameter. In **q1**, the baseline answered but gave the wrong information. “Answerable” is not the same as “answered correctly.”
3. Run `python scripts/compare_abstention.py --thresholds 0 0.45` to try a different cutoff. The script prints both the run report and the per-question evidence file. Compare the returned answer against the cited evidence, not just the retrieval scores. Don't use these eight cases to choose a production cutoff.

The lesson grades known answer forms and labeled evidence separately. A complete sentence can match a curated fact while scoring low on token overlap; the fixture grader does not establish correctness for unlisted paraphrases or arbitrary inputs.

## Explore in the browser

```sh
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open <http://127.0.0.1:8000>. Select **M1-baseline**, run it at 0.00, then set **Abstention cutoff** to 0.65 and rerun. Expand q3 and q8 to compare the diagnosis, cited evidence and retrieved passages. Then press **Oracle-context** to see what changes when known relevant documents are supplied. The oracle uses fixture labels as a diagnostic, not as a real-world retrieval strategy. Other presets change chunking, retrieval and context; compare their configurations before attributing a result to any one variable.

Run the other bundled demo presets with `python scripts/run_demo.py`. To run the automated tests, install pytest and run `python -m pytest -q`.

## Scope and limitations

- Local teaching prototype, not a hosted service. The API is unauthenticated; keep it on loopback.
- See the [optional local-model smoke check](docs/12_TEST_EVAL_STRATEGY.md#optional-local-model-smoke-check). No external benchmark results. The SQuAD preparation script is optional, requires network access and does not change the browser app's default corpus. The optional OpenAI-compatible adapter can transmit selected evidence to the configured endpoint. Use only data you are allowed to send; do not commit credentials or generated runs.
- The original [architecture dossier](docs/ARCHITECTURE_DOSSIER_v0_2.html) documents the wider design. See the [milestone status](docs/15_MILESTONE_IMPLEMENTATION_STATUS.md) for implemented versus planned capabilities. Optional PDF/HTML ingestion dependencies and advanced retrievers are outside this tested learning path.
