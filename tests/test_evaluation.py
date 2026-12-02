import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from raglab.corpus import load_documents, load_labels, load_questions
from raglab.evaluation import aggregate, classify_failure, evaluate_question
from raglab.models import PipelineConfig
from raglab.pipeline import RagLab

DATA = Path(__file__).resolve().parents[1] / 'data' / 'demo'


@pytest.fixture
def lab(tmp_path):
    return RagLab(load_documents(DATA / 'corpus/documents.json'),
                  load_questions(DATA / 'questions/questions.json'),
                  load_labels(DATA / 'protected_labels/labels.json'), run_root=tmp_path)


def rec(result, qid):
    return next(r for r in result['records'] if r['question']['question_id'] == qid)


def test_quoted_full_fact_passes_despite_low_overlap(lab):
    result = lab.run(PipelineConfig())
    answer = rec(result, 'q3')
    m = answer['metrics']
    assert '3.4 metres' in answer['generation']['answer']
    assert m['answer_exact'] == 0 and m['answer_token_f1'] < .5
    assert m['fixture_fact_match'] == m['expected_passage_cited'] == 1
    assert m['failure_class'] == 'NONE'
    assert rec(result, 'q4')['metrics']['failure_class'] == 'NONE'
    assert rec(result, 'q1')['metrics']['failure_class'] == 'ANSWER_NOT_VERIFIED'


def test_wrong_answer_is_not_rescued_by_right_document(lab):
    r = rec(lab.run(PipelineConfig()), 'q3')
    from raglab.models import ContextItem, Generation, RetrievalCandidate
    q = next(q for q in lab.questions if q.question_id == 'q3')
    gen = Generation.model_validate(r['generation'])
    context = [ContextItem.model_validate(item) for item in r['context']]
    candidates = [RetrievalCandidate.model_validate(c) for c in r['candidates']]
    for answer in ('3.5 metres', '13.4 metres', '3 4 metres', 'not 3.4 metres',
                   '3.4 metres is the focal length', '3.4 metres or 9 metres'):
        wrong = gen.model_copy(update={'answer': answer})
        m = evaluate_question(q, lab.labels['q3'], candidates, wrong, context=context)
        assert m['fixture_fact_match'] == 0
        assert classify_failure(q, lab.labels['q3'], candidates, wrong, m) == 'ANSWER_NOT_VERIFIED'


def test_citation_must_show_the_fact_in_the_selected_chunk(lab):
    from raglab.models import ContextItem, Generation, RetrievalCandidate
    r = rec(lab.run(PipelineConfig()), 'q3')
    q = next(q for q in lab.questions if q.question_id == 'q3')
    gen = Generation.model_validate(r['generation'])
    ctx = [ContextItem.model_validate(item) for item in r['context']]
    candidates = [RetrievalCandidate.model_validate(c) for c in r['candidates']]
    citation = gen.citations[0]
    for update in (
        {'chunk_id': 'nonexistent'},
        {'quote': 'Its main mirror has a diameter of 3.4 metres. This text is made up.'},
        {'quote': 'The Borealis Observatory operates a fictional high-altitude telescope on Mount Kestrel.'},
    ):
        g = gen.model_copy(update={'citations': [citation.model_copy(update=update)]})
        m = evaluate_question(q, lab.labels['q3'], candidates, g, context=ctx)
        assert m['expected_passage_cited'] == 0
        assert classify_failure(q, lab.labels['q3'], candidates, g, m) == 'CITATION_FAILURE'

    # A retrieved gold document does not imply that the answerer saw the relevant passage.
    truncated = [i.model_copy(update={'selected': False}) if i.candidate.chunk.chunk_id == citation.chunk_id
                 else i for i in ctx]
    m = evaluate_question(q, lab.labels['q3'], candidates, gen, context=truncated)
    assert m['retrieval_recall_at_k'] == 1 and m['expected_passage_in_context'] == 0
    assert classify_failure(q, lab.labels['q3'], candidates, gen, m) == 'CONTEXT_EVIDENCE_MISSING'


def test_unanswerable_question_has_own_diagnosis_and_is_in_report(lab):
    low = lab.run(PipelineConfig())
    q8 = rec(low, 'q8')
    assert not q8['generation']['abstained']
    assert q8['metrics']['failure_class'] == 'ABSTENTION_FAILURE'
    assert q8['metrics']['fixture_fact_match'] is None

    high = lab.run(PipelineConfig(abstain_threshold=.65))
    assert rec(high, 'q8')['generation']['abstained']
    assert rec(high, 'q8')['metrics']['failure_class'] == 'NONE'
    assert rec(high, 'q3')['metrics']['failure_class'] == 'UNNECESSARY_ABSTENTION'
    root = Path(low['path'])
    report = (root / 'report.md').read_text()
    assert 'q8 · ABSTENTION_FAILURE' in report and '](questions.json)' in report
    assert len(json.loads((root / 'questions.json').read_text())) == 8


def test_missing_metrics_are_not_zeros():
    assert aggregate([{'x': 1.0}, {'x': 0.0}, {'x': None, 'y': 1.0}]) == {'x': .5, 'y': 1.}


@pytest.mark.parametrize('value', [-.01, 1.16, float('nan'), float('inf')])
def test_invalid_cutoffs_are_rejected(value):
    with pytest.raises(ValidationError):
        PipelineConfig(abstain_threshold=value)


def test_model_with_no_selected_context_abstains_without_inference(monkeypatch):
    from raglab.generation import OpenAICompatibleGenerator

    def unexpected(*args, **kwargs):
        pytest.fail("No evidence should not trigger an inference request.")

    monkeypatch.setattr('urllib.request.urlopen', unexpected)
    gen = OpenAICompatibleGenerator('http://127.0.0.1:1/v1', 'local', 'model')
    result = gen.generate('What is the focal length?', [])
    assert result.abstained and not result.citations
    assert result.usage['model_invoked'] is False
