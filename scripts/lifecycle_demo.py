from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from raglab.corpus import load_documents
from raglab.security import lifecycle_isolation_check
old=load_documents(ROOT/'data/demo/corpus/documents.json'); new=old[:-1]
print(lifecycle_isolation_check(old,new))
