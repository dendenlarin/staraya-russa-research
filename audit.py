"""python3 audit.py PATH_TO_UD [private-output.json]"""
import csv, json, re, sys
from pathlib import Path

docs = {}
for path in sorted(Path(sys.argv[1]).glob('*.conllu')):
    for doc in path.read_text().split('# newdoc id = texts/birchbark/St_R_')[1:]:
        doc = doc.split('# newdoc')[0]
        n = int(doc.splitlines()[0])
        if n in docs:
            raise ValueError(f"Дубль № {n}")
        def fields(key):
            return [s.strip() for s in re.findall('^# '+key+' = (.*)$',doc,re.M) if s.strip()]
        docs[n] = dict(date=fields('date_created'), ru=fields('transl_ru(?:-\\d+)?'), text=fields('text'))
if set(docs) != set(range(1,60)) - {27}:
    raise ValueError("Изменился состав корпуса")
with open('coverage.csv','w',newline='') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['id','gramoty','ud','ru_fields'])
    for n in range(1,60):
        out.writerow([n,f'https://gramoty.ru/birchbark/document/show/staraya-russa/{n}/',int(n in docs),len(docs.get(n,{}).get('ru',[]))])
if len(sys.argv)>2:
    Path(sys.argv[2]).write_text(json.dumps(docs,ensure_ascii=False,indent=2))
