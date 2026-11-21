from __future__ import annotations
from .models import RetrievalCandidate, ContextItem
from .util import words

def assemble_context(candidates:list[RetrievalCandidate],budget_words=350,order='rank',deduplicate=True,compress=False):
    xs=list(candidates)
    if order=='reverse_rank': xs=list(reversed(xs))
    seen=set(); used=0; out=[]
    for c in xs:
        key=' '.join(words(c.chunk.text)[:30])
        if deduplicate and key in seen:
            out.append(ContextItem(candidate=c,selected=False,order=len(out),exclusion_reason='duplicate')); continue
        seen.add(key)
        text=c.chunk.text
        toks=text.split()
        if used>=budget_words:
            out.append(ContextItem(candidate=c,selected=False,order=len(out),exclusion_reason='budget')); continue
        if compress and len(toks)>80: text=' '.join(toks[:80])
        take=min(len(text.split()),budget_words-used)
        if take<=0:
            out.append(ContextItem(candidate=c,selected=False,order=len(out),exclusion_reason='budget')); continue
        # mutate copy text only through chunk clone
        c2=c.model_copy(deep=True); c2.chunk.text=' '.join(text.split()[:take])
        out.append(ContextItem(candidate=c2,selected=True,order=len(out)))
        used+=take
    return out
