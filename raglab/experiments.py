from __future__ import annotations
from .models import PipelineConfig

def milestone_configs():
    return {
      'M1-baseline': PipelineConfig(retriever='bm25',k=5),
      'M2-small-chunks': PipelineConfig(retriever='bm25',k=5,chunk_size_words=45,chunk_overlap_words=10),
      'M2-large-chunks': PipelineConfig(retriever='bm25',k=5,chunk_size_words=150,chunk_overlap_words=30),
      'M3-tfidf': PipelineConfig(retriever='tfidf',k=5),
      'M3-hybrid': PipelineConfig(retriever='hybrid',k=5),
      'M4-rerank': PipelineConfig(retriever='hybrid',k=10,rerank=True),
      'M4-rewrite': PipelineConfig(retriever='hybrid',k=10,query_rewrite=True,rerank=True),
      'M5-tight-context': PipelineConfig(retriever='hybrid',k=8,rerank=True,context_budget_words=100),
      'M5-wide-context': PipelineConfig(retriever='hybrid',k=8,rerank=True,context_budget_words=600),
      'M6-abstain': PipelineConfig(retriever='hybrid',k=8,rerank=True,abstain_threshold=.20),
    }

ADVANCED_RETRIEVAL={'graph':False,'multi_hop':False,'corrective':False,'agentic':False}
