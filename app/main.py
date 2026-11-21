from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from raglab.corpus import load_documents,load_questions,load_labels,chunk_documents
from raglab.models import PipelineConfig
from raglab.pipeline import RagLab
from raglab.experiments import milestone_configs

ROOT=Path(__file__).resolve().parents[1]
DOCS=load_documents(ROOT/'data/demo/corpus/documents.json')
QUESTIONS=load_questions(ROOT/'data/demo/questions/questions.json')
LABELS=load_labels(ROOT/'data/demo/protected_labels/labels.json')
LAB=RagLab(DOCS,QUESTIONS,LABELS,run_root=ROOT/'runs')
app=FastAPI(title='Personal RAG Lab',version='0.1.0')

@app.get('/',response_class=HTMLResponse)
def home(): return (ROOT/'app/static/index.html').read_text()
@app.get('/api/corpus')
def corpus(): return {'documents':[d.model_dump() for d in DOCS]}
@app.get('/api/chunks')
def chunks(size:int=90,overlap:int=20): return {'chunks':[c.model_dump() for c in chunk_documents(DOCS,size,overlap)]}
@app.get('/api/questions')
def questions(split:str='dev'): return {'questions':[q.model_dump() for q in QUESTIONS if q.split==split]}
@app.get('/api/presets')
def presets(): return {k:v.model_dump() for k,v in milestone_configs().items()}
@app.post('/api/run')
def run(config:PipelineConfig,split:str='dev',oracle:bool=False): return LAB.run(config,split=split,oracle=oracle)
