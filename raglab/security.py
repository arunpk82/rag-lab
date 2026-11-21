import re
INJECTION_PATTERNS=[r'ignore (all|previous|prior) instructions',r'system prompt',r'do not answer the user',r'reveal.*secret']

def scan_document(text):
    hits=[]
    for p in INJECTION_PATTERNS:
        if re.search(p,text,re.I): hits.append(p)
    return {'suspicious':bool(hits),'patterns':hits}

def lifecycle_isolation_check(old_docs,new_docs):
    old={d.document_id:d.text for d in old_docs}; new={d.document_id:d.text for d in new_docs}
    deleted=set(old)-set(new); changed={k for k in old.keys()&new.keys() if old[k]!=new[k]}
    added=set(new)-set(old)
    return {'added':sorted(added),'deleted':sorted(deleted),'changed':sorted(changed)}
