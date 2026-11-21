from __future__ import annotations
from .util import content_hash

def index_manifest(chunks,retriever_type,embedding_model=None,config=None):
    payload={'chunks':[c.chunk_id for c in chunks],'retriever_type':retriever_type,'embedding_model':embedding_model,'config':config or {}}
    return {'index_id':'idx-'+content_hash(payload)[:12],'retriever_type':retriever_type,'embedding_model':embedding_model,'chunk_count':len(chunks),'chunk_set_hash':content_hash(payload['chunks']),'config':config or {}}
