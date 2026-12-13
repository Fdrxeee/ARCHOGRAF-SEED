from pathlib import Path
import json,re,hashlib
ROOT=Path('docs/skills')
def catalog():
    rows=[]
    for folder in sorted(ROOT.iterdir()):
        if not folder.is_dir():continue
        name=folder.name
        if not re.fullmatch('[a-z]+',name):raise ValueError(name)
        versions=[]
        for path in folder.glob('*.json'):
            raw=path.read_bytes()
            data=json.loads(raw)
            if not re.fullmatch(r'\d+\.\d+\.\d+',path.stem) or data['version']!=path.stem or data['id']!=name:raise ValueError(path)
            for k in ('title','method','example','solution','test','expected','limit'):
                if not data[k].strip():raise ValueError(k)
            if not data['terms'] or not all(isinstance(t,str) and t.strip() for t in data['terms']):raise ValueError(path)
            versions.append((tuple(map(int,path.stem.split('.'))),dict(id=name,title=data['title'],version=path.stem,terms=data['terms'],url=f'https://fdrxeee.github.io/ARCHOGRAF-SEED/skills/{name}/{path.name}',sha256=hashlib.sha256(raw).hexdigest())))
        rows.append(max(versions)[1])
    if len(rows)<8:raise ValueError('incomplete')
    return json.dumps(dict(schema=1,skills=rows),ensure_ascii=False,indent=2)+'\n'
if __name__=='__main__':(ROOT/'index.json').write_text(catalog())
