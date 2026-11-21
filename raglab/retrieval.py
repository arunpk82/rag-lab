from __future__ import annotations
import math
import numpy as np
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .models import Chunk, RetrievalCandidate
from .util import words

class BM25Retriever:
    name='bm25'
    def __init__(self,chunks,k1=1.5,b=0.75):
        self.chunks=chunks; self.k1=k1; self.b=b
        self.docs=[words(c.text) for c in chunks]; self.avgdl=sum(map(len,self.docs))/max(1,len(self.docs))
        df=Counter()
        for d in self.docs:
            for t in set(d): df[t]+=1
        n=len(self.docs); self.idf={t:math.log(1+(n-f+.5)/(f+.5)) for t,f in df.items()}
    def score(self,q,doc):
        tf=Counter(doc); dl=len(doc); s=0.0
        for t in words(q):
            f=tf.get(t,0)
            if not f: continue
            denom=f+self.k1*(1-self.b+self.b*dl/max(self.avgdl,1e-9))
            s+=self.idf.get(t,0)*f*(self.k1+1)/denom
        return s
    def search(self,q,k=5,filters=None):
        scored=[]
        for c,d in zip(self.chunks,self.docs):
            if filters and any(c.metadata.get(x)!=v for x,v in filters.items()): continue
            scored.append((self.score(q,d),c))
        scored.sort(key=lambda x:x[0],reverse=True)
        return [RetrievalCandidate(chunk=c,score=float(s),rank=i+1,retriever=self.name) for i,(s,c) in enumerate(scored[:k])]

class TfidfRetriever:
    name='tfidf'
    def __init__(self,chunks):
        self.chunks=chunks
        self.vectorizer=TfidfVectorizer(ngram_range=(1,2),stop_words='english')
        self.X=self.vectorizer.fit_transform([c.text for c in chunks])
    def search(self,q,k=5,filters=None):
        qv=self.vectorizer.transform([q]); sims=cosine_similarity(qv,self.X).ravel()
        idx=np.argsort(-sims)
        out=[]
        for j in idx:
            c=self.chunks[int(j)]
            if filters and any(c.metadata.get(x)!=v for x,v in filters.items()): continue
            out.append(RetrievalCandidate(chunk=c,score=float(sims[j]),rank=len(out)+1,retriever=self.name))
            if len(out)>=k: break
        return out

class HybridRetriever:
    name='hybrid'
    def __init__(self,chunks): self.bm=BM25Retriever(chunks); self.tf=TfidfRetriever(chunks)
    def search(self,q,k=5,filters=None):
        a=self.bm.search(q,k=max(k*3,10),filters=filters); b=self.tf.search(q,k=max(k*3,10),filters=filters)
        # reciprocal rank fusion
        scores={}; chunks={}
        for result in (a,b):
            for x in result:
                chunks[x.chunk.chunk_id]=x.chunk
                scores[x.chunk.chunk_id]=scores.get(x.chunk.chunk_id,0)+1/(60+x.rank)
        ranked=sorted(scores.items(),key=lambda x:x[1],reverse=True)[:k]
        return [RetrievalCandidate(chunk=chunks[cid],score=float(s),rank=i+1,retriever=self.name) for i,(cid,s) in enumerate(ranked)]

def build_retriever(kind,chunks):
    return {'bm25':BM25Retriever,'tfidf':TfidfRetriever,'hybrid':HybridRetriever}[kind](chunks)

def rewrite_query(q:str)->str:
    # deterministic baseline; later swap with model-based rewriter
    return q.strip().replace('What is','').replace('Who is','').strip(' ?') if len(q.split())>5 else q

def rerank(query,candidates):
    q=set(words(query))
    for c in candidates:
        d=set(words(c.chunk.text)); overlap=len(q & d)/max(1,len(q))
        c.rerank_score=0.65*c.score+0.35*overlap
    candidates.sort(key=lambda x:x.rerank_score or 0,reverse=True)
    for i,c in enumerate(candidates): c.rank=i+1
    return candidates
