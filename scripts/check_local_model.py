"""Repeat the q3/q8 smoke check using a configured loopback OpenAI-compatible model."""
import argparse
import json
import os
from pathlib import Path
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from raglab.corpus import load_documents, load_labels, load_questions
from raglab.models import PipelineConfig
from raglab.pipeline import RagLab


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repeats', type=int, default=3)
    args = parser.parse_args()
    if args.repeats < 1:
        parser.error('--repeats must be positive')
    base = urlsplit(os.getenv('RAGLAB_BASE_URL', ''))
    if base.scheme not in {'http', 'https'} or base.hostname not in {'127.0.0.1', '::1', 'localhost'}:
        parser.error('Set RAGLAB_BASE_URL to a loopback OpenAI-compatible endpoint.')
    if not os.getenv('RAGLAB_MODEL') or not os.getenv('RAGLAB_API_KEY'):
        parser.error('Set RAGLAB_MODEL and RAGLAB_API_KEY (a placeholder if the local server allows it).')

    data = ROOT / 'data/demo'
    lab = RagLab(load_documents(data / 'corpus/documents.json'),
                 [q for q in load_questions(data / 'questions/questions.json') if q.question_id in {'q3', 'q8'}],
                 load_labels(data / 'protected_labels/labels.json'), run_root=ROOT / 'runs')
    passed = True
    for oracle in (False, True):
        for attempt in range(1, args.repeats + 1):
            result = lab.run(PipelineConfig(generator='openai-compatible'), oracle=oracle,
                             experiment_id='local-model-release-check')
            for row in result['records']:
                qid = row['question']['question_id']
                g, m = row['generation'], row['metrics']
                ok = m['failure_class'] == 'NONE' and g['abstained'] == (qid == 'q8')
                passed = passed and ok
                print(json.dumps({
                    'model': g['model_id'], 'model_invoked': g['usage']['model_invoked'],
                    'oracle': oracle, 'attempt': attempt,
                    'question_id': qid, 'answer': g['answer'], 'citations': g['citations'],
                    'latency_ms': round(g['latency_ms'], 1), 'result': 'pass' if ok else 'fail',
                    'diagnosis': m['failure_class'],
                    'evidence': str(Path(result['path']).relative_to(ROOT) / 'questions.json'),
                }, ensure_ascii=False), flush=True)
    return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
