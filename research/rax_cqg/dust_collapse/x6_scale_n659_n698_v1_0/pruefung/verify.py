# SPDX-License-Identifier: Apache-2.0
"""Offline audit. Run the computations on isolated temporary copies."""
from pathlib import Path
import hashlib, json, re, shutil, subprocess, sys, tempfile

if not __debug__:
    raise SystemExit("Remove -O and -OO")
root = Path(__file__).resolve().parent
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

files = {}
for line in (root/'SHA256SUMS').read_text('utf8').splitlines():
    sha, name = line.split('  ', 1)
    path = root/name
    assert name == path.name and path.is_file() and not path.is_symlink()
    assert name not in files and digest(path) == sha, name
    files[name] = sha
assert set(files) == {p.name for p in root.iterdir() if p.name not in {'SHA256SUMS','__pycache__'}}
assert files['kern.py'] == 'a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
assert files['lauf.json'] in (root/'Entscheidung.md').read_text('utf8')
spec = json.loads((root/'lauf.json').read_bytes())
assert spec['files'] == {k:v for k,v in files.items() if k not in ('lauf.json','Entscheidung.md')}
assert re.findall(r'^## N(\d+)\b',(root/'Herleitung.md').read_text('utf8'),re.M) == list(map(str,range(659,699)))
with tempfile.TemporaryDirectory() as tmp:
    for path in root.glob('*.py'):
        shutil.copyfile(path,Path(tmp)/path.name)
    for task in ['kanal','mechanik','speicher','wahl','kontrolle']:
        subprocess.run([sys.executable,'-IBS',task+'.py'],check=True,cwd=tmp)
        if task != 'kontrolle':
            name = task+'.json'
            assert digest(Path(tmp)/name)==files[name],name
            print('PASS',task,flush=True)
rows=json.loads((root/'wahl.json').read_bytes())
assert [sum(row[k] for row in rows) for k in ['orbits','blocked','delayed_loss','win','labelled']]==[66092,775,203,65114,2258074]
print('PASS N659–N698 | 704 states | 66092 classes incl. stop | P3 HOLD')
