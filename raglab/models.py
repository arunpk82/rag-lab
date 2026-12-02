from __future__ import annotations
from pydantic import BaseModel, Field
from typing import Any, Literal

class Document(BaseModel):
    document_id: str
    title: str
    text: str
    metadata: dict[str, Any] = Field(default_factory=dict)

class Chunk(BaseModel):
    chunk_id: str
    document_id: str
    text: str
    start_char: int
    end_char: int
    token_count: int
    metadata: dict[str, Any] = Field(default_factory=dict)

class Question(BaseModel):
    question_id: str
    text: str
    split: Literal['dev','test','attack']='dev'
    answerable: bool = True

class Label(BaseModel):
    question_id: str
    reference_answers: list[str] = Field(default_factory=list)
    evidence_document_ids: list[str] = Field(default_factory=list)
    evidence_texts: list[str] = Field(default_factory=list)
    accepted_answer_forms: list[str] = Field(default_factory=list)

class RetrievalCandidate(BaseModel):
    chunk: Chunk
    score: float
    rank: int
    retriever: str
    rerank_score: float | None = None

class ContextItem(BaseModel):
    candidate: RetrievalCandidate
    selected: bool = True
    order: int = 0
    exclusion_reason: str | None = None

class Citation(BaseModel):
    citation_id: str
    chunk_id: str
    document_id: str
    quote: str

class Generation(BaseModel):
    answer: str
    abstained: bool
    citations: list[Citation] = Field(default_factory=list)
    model_id: str
    usage: dict[str, Any] = Field(default_factory=dict)
    latency_ms: float = 0.0

class PipelineConfig(BaseModel):
    retriever: Literal['bm25','tfidf','hybrid']='bm25'
    k: int = 5
    chunk_size_words: int = 90
    chunk_overlap_words: int = 20
    rerank: bool = False
    query_rewrite: bool = False
    context_budget_words: int = 350
    context_order: Literal['rank','reverse_rank']='rank'
    deduplicate: bool = True
    compress: bool = False
    abstain_threshold: float = Field(default=0.0, ge=0, le=1.15)
    generator: str = 'extractive-local'

class RunManifest(BaseModel):
    run_id: str
    experiment_id: str
    corpus_version: str
    question_set_version: str
    config: PipelineConfig
    code_version: str='local'
    prompt_version: str='grounded-v1'
    status: Literal['implemented','experimentally_verified']='implemented'
