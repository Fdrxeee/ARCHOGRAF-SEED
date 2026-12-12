from pathlib import Path
import base64, re, subprocess, sys
source = Path('ARCHOGRAF_SEED.txt')
raw = source.read_bytes()
text = raw.decode()
version = text.split(' | ')[1]
marker = Path('docs/seed-version.txt')
previous = marker.read_text().strip()
def numbers(v):
    if not re.fullmatch(r'\d+\.\d+\.\d+',v):
        raise ValueError(v)
    return tuple(map(int,v.split('.')))
if numbers(version)<numbers(previous) or not text.startswith(f'ARCHOGRAF SEED | {version} | stable | ') or not text.rstrip().endswith('END ARCHOGRAF SEED '+version):
    raise ValueError('Invalid stable SEED')
payload = base64.b64encode(raw).decode()
outputs = {}
for path in map(Path,['docs/index.html','docs/seed02.html']):
    page = path.read_text()
    page, count = re.subn(r'QVJDSE9HUkFGIFNFRUQgfC[A-Za-z0-9+/=]+',payload,page)
    if count!=1:
        raise ValueError(path)
    page = page.replace(previous,version).replace('current=['+previous.replace('.',',')+']','current=['+version.replace('.',',')+']')
    outputs[path]=page
outputs[Path('docs/ARCHOGRAF_SEED.txt')]=text
outputs[marker]=version+'\n'
for path,content in outputs.items():
    path.write_text(content,encoding='utf-8',newline='\n')
print(version,flush=True)
if sys.argv[1:]==['--release']:
    def run(*cmd):
        subprocess.run(cmd,check=True)
    run('git','diff','--exit-code','HEAD','--',str(source),*map(str,outputs))
    if subprocess.check_output(['git','status','--porcelain']):
        raise RuntimeError('Commit generated files first')
    sha=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
    run('git','push','origin',sha+':refs/heads/main')
    run('gh','release','create','v'+version,str(source),'--target',sha,'--title','ARCHOGRAF SEED '+version,'--generate-notes')
