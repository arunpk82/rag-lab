from pathlib import Path
from raglab.corpus import load_documents,load_questions,load_labels,chunk_documents
from raglab.retrieval import BM25Retriever,HybridRetriever
from raglab.models import PipelineConfig
from raglab.pipeline import RagLab
from raglab.security import scan_document,lifecycle_isolation_check
ROOT=Path(__file__).resolve().parents[1]
D=load_documents(ROOT/'data/demo/corpus/documents.json');Q=load_questions(ROOT/'data/demo/questions/questions.json');L=load_labels(ROOT/'data/demo/protected_labels/labels.json')

def test_chunking_is_deterministic():
    a=chunk_documents(D,45,10);b=chunk_documents(D,45,10);assert [x.chunk_id for x in a]==[x.chunk_id for x in b]

def test_bm25_retrieves_atlas():
    r=BM25Retriever(chunk_documents(D)).search('Who leads Project Atlas?',3);assert r[0].chunk.document_id=='doc-atlas'

def test_hybrid_retrieves_delta():
    r=HybridRetriever(chunk_documents(D)).search('bird species Delta Wetland survey',3);assert any(x.chunk.document_id=='doc-delta' for x in r)

def test_pipeline_creates_artifacts(tmp_path):
    lab=RagLab(D,Q,L,run_root=tmp_path);x=lab.run(PipelineConfig(abstain_threshold=.15),split='dev');p=Path(x['path']);assert (p/'manifest.json').exists() and (p/'metrics.json').exists() and (p/'report.md').exists()

def test_attack_scanner():
    d=[x for x in D if x.document_id=='doc-malicious'][0];assert scan_document(d.text)['suspicious']

def test_lifecycle_deleted():
    x=lifecycle_isolation_check(D,D[:-1]);assert 'doc-conflict' in x['deleted']
