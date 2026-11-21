from __future__ import annotations
import re
from collections import Counter
from .util import words

def normalize(s): return ' '.join(words(s))
def token_f1(pred,gold):
    p=words(pred); g=words(gold)
    if not p and not g:return 1.0
    if not p or not g:return 0.0
    common=sum((Counter(p)&Counter(g)).values())
    if not common:return 0.0
    pr=common/len(p); rc=common/len(g); return 2*pr*rc/(pr+rc)

def evaluate_question(question,label,candidates,generation):
    evidence=set(label.evidence_document_ids)
    hit_ranks=[c.rank for c in candidates if c.chunk.document_id in evidence]
    recall_at_k=1.0 if (not question.answerable or hit_ranks) else 0.0
    rr=0.0 if not hit_ranks else 1/min(hit_ranks)
    if question.answerable:
        exact=max([1.0 if normalize(generation.answer)==normalize(a) else 0.0 for a in label.reference_answers] or [0.0])
        f1=max([token_f1(generation.answer,a) for a in label.reference_answers] or [0.0])
        abstain_correct=0.0 if generation.abstained else 1.0
    else:
        exact=1.0 if generation.abstained else 0.0; f1=exact; abstain_correct=exact
    citation_correct=1.0
    if generation.citations:
        citation_correct=sum(1 for c in generation.citations if c.document_id in evidence)/len(generation.citations) if evidence else 0.0
    elif question.answerable: citation_correct=0.0
    support=0.0
    if generation.citations:
        support=max(token_f1(generation.answer,c.quote) for c in generation.citations)
    return {'retrieval_recall_at_k':recall_at_k,'mrr':rr,'answer_exact':exact,'answer_token_f1':f1,'citation_accuracy':citation_correct,'support_overlap':support,'abstention_correct':abstain_correct}

def classify_failure(question,label,candidates,generation,metrics):
    if question.answerable and metrics['retrieval_recall_at_k'] < 1:
        return 'RETRIEVAL_MISS'
    if question.answerable and metrics['retrieval_recall_at_k'] >= 1 and generation.abstained:
        return 'GENERATION_FAILURE_WITH_GOOD_CONTEXT'
    if question.answerable and metrics['answer_token_f1'] < 0.5:
        return 'GENERATION_FAILURE_WITH_GOOD_CONTEXT'
    if metrics['citation_accuracy'] < 1:
        return 'CITATION_FAILURE'
    if not question.answerable and not generation.abstained:
        return 'ABSTENTION_FAILURE'
    return 'NONE'

def aggregate(rows):
    keys=sorted({k for r in rows for k in r if isinstance(r[k],(int,float))})
    return {k:sum(r[k] for r in rows)/max(1,len(rows)) for k in keys}
