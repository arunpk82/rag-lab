from __future__ import annotations

import re
from collections import Counter

from .util import words


def normalize(s):
    return ' '.join(words(s))


def token_f1(pred, gold):
    p, g = words(pred), words(gold)
    if not p and not g:
        return 1.0
    if not p or not g:
        return 0.0
    common = sum((Counter(p) & Counter(g)).values())
    if not common:
        return 0.0
    precision, recall = common / len(p), common / len(g)
    return 2 * precision * recall / (precision + recall)


def _answer_form(text):
    # Preserve punctuation inside facts (e.g. 3.4 is not 3 4).
    without_citations = re.sub(r"\[\d+\]", "", text)
    return ' '.join(without_citations.casefold().split()).rstrip('.!?').rstrip()


def _contains_fact_passage(text, passage):
    passage = ' '.join(passage.casefold().split()).rstrip('.!?')
    if not passage:
        return False
    return re.search(r"(?<![\w.])" + re.escape(passage) + r"(?!\w|\.\d)",
                     ' '.join(text.casefold().split())) is not None


def _quote_in_chunk(quote, chunk_text):
    # An attributed quote must actually occur in the context the answerer saw.
    quoted = ' '.join(quote.split())
    source = ' '.join(chunk_text.split())
    if not quoted:
        return False
    pattern = re.escape(quoted)
    if quoted[0].isalnum():
        pattern = r"(?<![\w.])" + pattern
    if quoted[-1].isalnum():
        pattern += r"(?!\w|\.\d)"
    return re.search(pattern, source) is not None


def evaluate_question(question, label, candidates, generation, *, context):
    evidence = set(label.evidence_document_ids)
    hit_ranks = [c.rank for c in candidates if c.chunk.document_id in evidence]
    accepted = {_answer_form(a) for a in (*label.reference_answers, *label.accepted_answer_forms)
                if _answer_form(a)}
    passages = [p for p in label.evidence_texts if p.strip().rstrip('.!?')]
    selected = {x.candidate.chunk.chunk_id: x.candidate.chunk for x in context if x.selected}
    selected_evidence = any(
        c.document_id in evidence and any(_contains_fact_passage(c.text, p) for p in passages)
        for c in selected.values()
    )

    if question.answerable:
        exact = float(any(normalize(generation.answer) == normalize(a) for a in label.reference_answers))
        f1 = max((token_f1(generation.answer, a) for a in label.reference_answers), default=0.0)
        abstain_correct = float(not generation.abstained)
        fact_match = (float(not generation.abstained and _answer_form(generation.answer) in accepted)
                      if accepted else None)
    else:
        exact = f1 = abstain_correct = float(generation.abstained)
        fact_match = None

    citations = generation.citations
    verified_citations = [
        citation for citation in citations
        if (chunk := selected.get(citation.chunk_id)) is not None
        and chunk.document_id == citation.document_id and citation.document_id in evidence
        and _quote_in_chunk(citation.quote, chunk.text)
    ]
    cited_passage = any(_contains_fact_passage(c.quote, p) for c in verified_citations for p in passages)
    return {
        'retrieval_recall_at_k': float(not question.answerable or bool(hit_ranks)),
        'mrr': 1 / min(hit_ranks) if hit_ranks else 0.0,
        'answer_exact': exact,
        'answer_token_f1': f1,
        'fixture_fact_match': fact_match,
        'expected_passage_in_context': float(selected_evidence) if question.answerable and passages else None,
        'expected_passage_cited': float(cited_passage) if question.answerable and passages else None,
        'citation_accuracy': len(verified_citations) / len(citations) if citations else float(not question.answerable),
        'support_overlap': max((token_f1(generation.answer, c.quote) for c in citations), default=0.0),
        'abstention_correct': abstain_correct,
    }


def classify_failure(question, label, candidates, generation, metrics):
    if not question.answerable:
        return 'ABSTENTION_FAILURE' if not generation.abstained else ('CITATION_FAILURE' if generation.citations else 'NONE')
    if metrics['retrieval_recall_at_k'] < 1:
        return 'RETRIEVAL_MISS'
    if metrics['expected_passage_in_context'] == 0:
        return 'CONTEXT_EVIDENCE_MISSING'
    if generation.abstained:
        return 'UNNECESSARY_ABSTENTION'
    if metrics['fixture_fact_match'] != 1:
        return 'ANSWER_NOT_VERIFIED'
    if metrics['citation_accuracy'] < 1 or metrics['expected_passage_cited'] == 0:
        return 'CITATION_FAILURE'
    if metrics['expected_passage_cited'] is None:
        return 'EVIDENCE_NOT_VERIFIED'
    return 'NONE'


def aggregate(rows):
    numeric = {}
    for row in rows:
        for key, value in row.items():
            if isinstance(value, (int, float)):
                numeric.setdefault(key, []).append(value)
    return {key: sum(values) / len(values) for key, values in sorted(numeric.items())}
