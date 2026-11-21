from __future__ import annotations
import json
from pathlib import Path
from .models import Document, Chunk, Question, Label
from .util import stable_id, words, content_hash

def load_documents(path: str|Path) -> list[Document]:
    data=json.loads(Path(path).read_text())
    return [Document(**x) for x in data]

def load_questions(path: str|Path) -> list[Question]:
    return [Question(**x) for x in json.loads(Path(path).read_text())]

def load_labels(path: str|Path) -> dict[str,Label]:
    xs=[Label(**x) for x in json.loads(Path(path).read_text())]
    return {x.question_id:x for x in xs}

def chunk_documents(documents: list[Document], size_words=90, overlap_words=20) -> list[Chunk]:
    chunks=[]
    step=max(1,size_words-overlap_words)
    for d in documents:
        # word spans preserving approximate source offsets
        import re
        spans=[m.span() for m in re.finditer(r"\S+",d.text)]
        for i in range(0,len(spans),step):
            sub=spans[i:i+size_words]
            if not sub: break
            s,e=sub[0][0],sub[-1][1]
            text=d.text[s:e]
            cid=stable_id('chk',f'{d.document_id}:{s}:{e}:{text}')
            chunks.append(Chunk(chunk_id=cid,document_id=d.document_id,text=text,start_char=s,end_char=e,token_count=len(words(text)),metadata=d.metadata|{'title':d.title}))
            if i+size_words>=len(spans): break
    return chunks

def corpus_manifest(documents, chunks, version='demo-v1'):
    payload={'version':version,'documents':[d.model_dump() for d in documents],'chunk_ids':[c.chunk_id for c in chunks]}
    return {'corpus_version':version,'document_count':len(documents),'chunk_count':len(chunks),'manifest_hash':content_hash(payload)}
