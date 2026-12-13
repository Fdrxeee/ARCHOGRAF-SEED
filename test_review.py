import json,shutil,tempfile,os,hashlib
from pathlib import Path
from catalog import catalog
base=Path.cwd()
with tempfile.TemporaryDirectory() as tmp:
    shutil.copytree('docs/skills',Path(tmp)/'docs/skills')
    shutil.copy('reviews.json',tmp)
    os.chdir(tmp)
    assert len(json.loads(catalog())['skills'])==8
    path=Path('docs/skills/pdf/1.1.0.json')
    path.write_text(path.with_name('1.0.0.json').read_text().replace('1.0.0','1.1.0'))
    def reject():
        try:catalog()
        except ValueError:return
        raise AssertionError('unreviewed')
    reject()
    reviews=Path('reviews.json')
    data=json.loads(reviews.read_text())
    row=data[str(path)]=dict(source='community',sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    reviews.write_text(json.dumps(data))
    reject()
    row.update(approved=True,privacy_checked=True,independent_test='synthetic task',counterexample='synthetic exception',duplicate_check='compared to baseline',improvement='one fewer error')
    reviews.write_text(json.dumps(data))
    assert '1.1.0' in catalog()
    path.write_text(path.read_text()+' ')
    reject()
    os.chdir(base)
print('PASS review controls')
