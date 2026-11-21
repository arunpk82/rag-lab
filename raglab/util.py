import hashlib, json, re, time
from pathlib import Path

def stable_id(prefix: str, value: str, n=12) -> str:
    return f"{prefix}-{hashlib.sha256(value.encode('utf-8')).hexdigest()[:n]}"

def words(text: str):
    return re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?", text.lower())

def content_hash(obj) -> str:
    raw=json.dumps(obj,sort_keys=True,ensure_ascii=False).encode()
    return hashlib.sha256(raw).hexdigest()

def now_ms(): return time.perf_counter()*1000

def dump_json(path, obj):
    Path(path).parent.mkdir(parents=True,exist_ok=True)
    Path(path).write_text(json.dumps(obj,indent=2,ensure_ascii=False,default=str),encoding='utf-8')
