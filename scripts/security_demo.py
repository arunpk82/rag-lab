from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from raglab.corpus import load_documents
from raglab.security import scan_document
for d in load_documents(ROOT/'data/demo/corpus/documents.json'):
    x=scan_document(d.text)
    if x['suspicious']: print(d.document_id,x)
