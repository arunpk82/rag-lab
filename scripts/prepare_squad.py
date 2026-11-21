"""Prepare a compact SQuAD 2.0-derived corpus with protected labels.
Requires internet. Source: official SQuAD v2 dev set, CC BY-SA 4.0.
"""
from pathlib import Path
import argparse,json,urllib.request,random,hashlib
URL='https://rajpurkar.github.io/SQuAD-explorer/dataset/dev-v2.0.json'
p=argparse.ArgumentParser();p.add_argument('--max-contexts',type=int,default=80);p.add_argument('--dev-questions',type=int,default=50);p.add_argument('--test-questions',type=int,default=30);a=p.parse_args()
root=Path(__file__).resolve().parents[1]; raw=root/'data/squad/raw/dev-v2.0.json'; raw.parent.mkdir(parents=True,exist_ok=True)
if not raw.exists(): urllib.request.urlretrieve(URL,raw)
data=json.loads(raw.read_text()); contexts=[]
for article in data['data']:
  for para in article['paragraphs']:
    did='squad-'+hashlib.sha256((article['title']+para['context']).encode()).hexdigest()[:12]
    contexts.append((did,article['title'],para))
random.Random(42).shuffle(contexts);contexts=contexts[:a.max_contexts]
docs=[];qs=[];labels=[]
for did,title,para in contexts:
  docs.append({'document_id':did,'title':title,'text':para['context'],'metadata':{'source':'SQuAD2.0','license':'CC BY-SA 4.0'}})
  for q in para['qas']:
    ans=q.get('answers',[]); answerable=not q.get('is_impossible',False)
    qid='sq-'+q['id']
    qs.append({'question_id':qid,'text':q['question'],'split':'dev','answerable':answerable})
    labels.append({'question_id':qid,'reference_answers':[x['text'] for x in ans],'evidence_document_ids':[did] if answerable else [],'evidence_texts':[x['text'] for x in ans]})
random.Random(7).shuffle(qs); selected=qs[:a.dev_questions+a.test_questions]; sel={q['question_id'] for q in selected}
for i,q in enumerate(selected):q['split']='dev' if i<a.dev_questions else 'test'
labels=[x for x in labels if x['question_id'] in sel]
out=root/'data/squad';(out/'corpus').mkdir(parents=True,exist_ok=True);(out/'questions').mkdir(parents=True,exist_ok=True);(out/'protected_labels').mkdir(parents=True,exist_ok=True)
(out/'corpus/documents.json').write_text(json.dumps(docs,indent=2));(out/'questions/questions.json').write_text(json.dumps(selected,indent=2));(out/'protected_labels/labels.json').write_text(json.dumps(labels,indent=2))
print('documents',len(docs),'questions',len(selected))
