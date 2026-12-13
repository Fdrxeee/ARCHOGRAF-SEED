from pathlib import Path
import json,re,hashlib
ROOT=Path('docs/skills')
BASELINE={'docs/skills/automation/1.0.0.json': '436241c0563a57af890b346cca702dec4ba791b6a02b6b0ae149304992872988', 'docs/skills/cost/1.0.0.json': 'dc5d470fb23deb6832092b078640ee94695d4c51d075ab7bc4a9ccdffd89e069', 'docs/skills/design/1.0.0.json': '72c5cac5d208afc6bab96deb75bd62eb49d3486924776bb66015bcea02cffcaf', 'docs/skills/docs/1.0.0.json': 'd53e4434f4f0c98bfa948387c628300b251c6944067727c6356e7cbfb9e8680e', 'docs/skills/image/1.0.0.json': 'bff88bf8fafd7ab8aefdfc259bf6b4c8ba4e6e6021f6b553c2824f30de787b6f', 'docs/skills/pdf/1.0.0.json': 'f497ba002082054f2e0cddbfc2f2387890927e79e94728320afe36d65a204cce', 'docs/skills/sheets/1.0.0.json': 'beca85cb9c7b8983e60b1b692c9952ba9c3cdedacda034c34a1bdf03d2576824', 'docs/skills/ui/1.0.0.json': 'a4bf854e2178753364318a7af7ebdefdf263ab07f1c4bf93e1e361d41bab2296'}
def catalog():
    rows=[]
    approvals=json.loads(Path('reviews.json').read_text())
    for folder in sorted(ROOT.iterdir()):
        if not folder.is_dir():continue
        name=folder.name
        if not re.fullmatch('[a-z]+',name):raise ValueError(name)
        versions=[]
        for path in folder.glob('*.json'):
            raw=path.read_bytes()
            data=json.loads(raw)
            review=approvals.get(str(path),{})
            if review.get('sha256')!=hashlib.sha256(raw).hexdigest():
                raise ValueError(f'Unreviewed version: {path}')
            if review.get('source')!='baseline' or BASELINE.get(str(path))!=review.get("sha256"):
                for key in ('independent_test','improvement','counterexample','duplicate_check'):
                    if not isinstance(review.get(key),str) or len(review[key].strip())<12:raise ValueError(key)
                if review.get('privacy_checked') is not True or review.get('approved') is not True:raise ValueError('review')
            if not re.fullmatch(r'\d+\.\d+\.\d+',path.stem) or data['version']!=path.stem or data['id']!=name:raise ValueError(path)
            for k in ('title','method','example','solution','test','expected','limit'):
                if not data[k].strip():raise ValueError(k)
            if not data['terms'] or not all(isinstance(t,str) and t.strip() for t in data['terms']):raise ValueError(path)
            versions.append((tuple(map(int,path.stem.split('.'))),dict(id=name,title=data['title'],version=path.stem,terms=data['terms'],url=f'https://fdrxeee.github.io/ARCHOGRAF-SEED/skills/{name}/{path.name}',sha256=hashlib.sha256(raw).hexdigest())))
        rows.append(max(versions)[1])
    if len(rows)<8:raise ValueError('incomplete')
    return json.dumps(dict(schema=1,skills=rows),ensure_ascii=False,indent=2)+'\n'
if __name__=='__main__':(ROOT/'index.json').write_text(catalog())
