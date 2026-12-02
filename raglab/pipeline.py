from __future__ import annotations
import json, uuid, time
from pathlib import Path
from .models import PipelineConfig, RunManifest
from .corpus import chunk_documents
from .retrieval import build_retriever, rewrite_query, rerank
from .context import assemble_context
from .generation import build_generator
from .evaluation import evaluate_question, aggregate, classify_failure
from .util import dump_json

class RagLab:
    def __init__(self,documents,questions,labels,run_root='runs',corpus_version='demo-v1',question_version='demo-q-v1'):
        self.documents=documents; self.questions=questions; self.labels=labels; self.run_root=Path(run_root); self.corpus_version=corpus_version; self.question_version=question_version
    def run(self,config:PipelineConfig,experiment_id='EXP-RAG-001',split='dev',oracle=False,filters=None):
        run_id='run-'+uuid.uuid4().hex[:10]; path=self.run_root/run_id; path.mkdir(parents=True,exist_ok=True)
        chunks=chunk_documents(self.documents,config.chunk_size_words,config.chunk_overlap_words)
        retriever=build_retriever(config.retriever,chunks); generator=build_generator(config.generator)
        manifest=RunManifest(run_id=run_id,experiment_id=experiment_id,corpus_version=self.corpus_version,question_set_version=self.question_version,config=config,
                             prompt_version=getattr(generator, "prompt_version", "extractive-local-v1"))
        dump_json(path/'manifest.json',manifest.model_dump())
        records=[]; metrics=[]
        qs=[q for q in self.questions if q.split==split]
        for q in qs:
            label=self.labels[q.question_id]
            query=rewrite_query(q.text) if config.query_rewrite else q.text
            if oracle:
                candidates=[]
                for d in self.documents:
                    if d.document_id in label.evidence_document_ids:
                        for c in chunks:
                            if c.document_id==d.document_id:
                                from .models import RetrievalCandidate
                                candidates.append(RetrievalCandidate(chunk=c,score=1.0,rank=len(candidates)+1,retriever='oracle'))
                candidates=candidates[:config.k]
            else:
                candidates=retriever.search(query,k=config.k,filters=filters)
            if config.rerank: candidates=rerank(query,candidates)
            context=assemble_context(candidates,config.context_budget_words,config.context_order,config.deduplicate,config.compress)
            gen=generator.generate(q.text,context,config.abstain_threshold)
            m=evaluate_question(q,label,candidates,gen,context=context); m['failure_class']=classify_failure(q,label,candidates,gen,m); metrics.append(m)
            records.append({'question':q.model_dump(),'query':query,'candidates':[x.model_dump() for x in candidates],'context':[x.model_dump() for x in context],'generation':gen.model_dump(),'metrics':m,'oracle':oracle})
        agg=aggregate(metrics)
        dump_json(path/'questions.json',records); dump_json(path/'metrics.json',{'aggregate':agg,'count':len(records)})
        # human-readable report
        lines=[f'# Run {run_id}', '', f'- Experiment: {experiment_id}',f'- Oracle: {oracle}',f'- Config: `{config.model_dump_json()}`','', '## Aggregate']
        lines += [f'- {k}: {v:.4f}' for k,v in agg.items()]
        lines += ['', '[Per-question answers, passages and citations](questions.json) · [Metrics JSON](metrics.json)',
                  '', 'Fixture fact match uses curated whole-answer forms, not semantic judging.',
                  'Fact and evidence averages exclude inapplicable cases. Exact match and token F1 measure wording overlap.',
                  '', '## Per-question diagnoses']
        for r in records:
            q, g, m = r['question'], r['generation'], r['metrics']
            lines += [f"### {q['question_id']} · {m['failure_class']}", f"Q: {q['text']}", f"A: {g['answer']}", '']
        (path/'report.md').write_text('\n'.join(lines),encoding='utf-8')
        return {'run_id':run_id,'path':str(path),'aggregate':agg,'records':records}
