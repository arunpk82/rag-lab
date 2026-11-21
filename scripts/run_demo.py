from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from raglab.corpus import load_documents,load_questions,load_labels
from raglab.pipeline import RagLab
from raglab.experiments import milestone_configs

lab=RagLab(load_documents(ROOT/'data/demo/corpus/documents.json'),load_questions(ROOT/'data/demo/questions/questions.json'),load_labels(ROOT/'data/demo/protected_labels/labels.json'),run_root=ROOT/'runs')
for name,cfg in milestone_configs().items():
    r=lab.run(cfg,experiment_id=name,split='dev')
    print(name,r['run_id'],r['aggregate'])
r=lab.run(milestone_configs()['M1-baseline'],experiment_id='EXP-RAG-002-oracle',split='dev',oracle=True)
print('oracle',r['run_id'],r['aggregate'])
