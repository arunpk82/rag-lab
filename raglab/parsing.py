from __future__ import annotations
from pathlib import Path
from .models import Document
from .util import stable_id

class ParseError(RuntimeError): pass

def parse_path(path: str|Path) -> Document:
    p=Path(path); ext=p.suffix.lower(); text=''; meta={'source_path':str(p),'format':ext.lstrip('.') or 'text'}
    if ext in {'.txt','.md'}:
        text=p.read_text(encoding='utf-8',errors='replace')
    elif ext=='.pdf':
        try:
            import pdfplumber
            pages=[]; tables=[]
            with pdfplumber.open(p) as pdf:
                for i,page in enumerate(pdf.pages,1):
                    pages.append(page.extract_text() or '')
                    for t in page.extract_tables() or []:
                        rows=[' | '.join('' if c is None else str(c) for c in row) for row in t]
                        tables.append(f'[Table page={i}]\n'+'\n'.join(rows))
            text='\n\n'.join(pages+tables);meta['page_count']=len(pages);meta['table_count']=len(tables)
        except Exception as e: raise ParseError(f'PDF parse failed: {e}') from e
    elif ext in {'.html','.htm'}:
        try:
            from bs4 import BeautifulSoup
            soup=BeautifulSoup(p.read_text(encoding='utf-8',errors='replace'),'html.parser')
            for tag in soup(['script','style']): tag.decompose()
            text='\n'.join(x.strip() for x in soup.stripped_strings)
        except Exception as e: raise ParseError(f'HTML parse failed: {e}') from e
    elif ext=='.csv':
        import csv
        with p.open(newline='',encoding='utf-8-sig') as f:
            rows=list(csv.reader(f))
        text='\n'.join(' | '.join(r) for r in rows);meta['table_count']=1
    else: raise ParseError(f'Unsupported extension: {ext}')
    did=stable_id('doc',str(p.resolve())+'|'+text)
    return Document(document_id=did,title=p.stem,text=text,metadata=meta)
