# SPDX-License-Identifier: Apache-2.0
"""N919–928 offline replay, no downloads."""
import json,sys,subprocess
from hashlib import sha256
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
if not __debug__:raise SystemExit('Do not use -O')
root=Path(__file__).resolve().parent
def parse(path):
    return json.loads((root/path).read_bytes())
hashes={}
for line in (root/'SHA256SUMS').read_text('utf8').splitlines():
    value,name=line.split('  ',1)
    f=root/name
    assert name==f.name and not f.is_symlink() and name not in hashes
    assert sha256(f.read_bytes()).hexdigest()==value,name
    hashes[name]=value
assert set(hashes)=={p.name for p in root.iterdir() if p.name not in ('SHA256SUMS','__pycache__')}
assert hashes['N923.md']=='87ad2c19b5426e63d6549b1d807a0ed41e099fdf0ec6dcb46626c71c76af5d33'
gate=(root/'N923.md').read_text('utf8')
for line in gate.split('```')[1].strip().splitlines():
    digest,name=line.split('  ',1)
    assert hashes[name]==digest
m=parse('lauf.json')
assert m['files']=={p:h for p,h in hashes.items() if p not in ('lauf.json','Entscheidung.md')}
assert m['decision']=='74acd2d5ea8d09ad181e7cfa3f29011814003d0f'
assert (m['gate'],m['P3'],m['Lambda'],m['variant'])==('N923 PASS','HOLD',0,'II')
doc=(root/'Entscheidung.md').read_text('utf8')
assert hashes['lauf.json'] in doc
for i,s in enumerate('DONE DONE DONE PASS PASS PARTIAL NEGATIVE NEGATIVE PARTIAL DONE'.split(),919):
    assert m['steps']['N'+str(i)]==s and f'| N{i} | {s} |' in doc

def run(name):
    data=subprocess.check_output([sys.executable,'-IBS',str(root/(name+'.py'))],cwd=root)
    assert json.loads(data)==parse(name+'.json'),name
    print(name,'OK',flush=True)
with ThreadPoolExecutor(max_workers=3) as pool:
    for group in [('taylor','integral','zeuge'),('norm','graph','spalten'),
                  ('ausloesung','messung','bilanz'),('regeneration','vorstufe','geometrie'),
                  ('vergleich','kontakt','abgleich'),('verriegelung','wiederholung','speicher')]:
        list(pool.map(run,group))
assert parse('messung.json')['direct_momentum_all_zero_possible']
assert parse('graph.json')['transported']==332640
print('PASS N919–N928 replay | N923 PASS with ideal switches | 296/296 | no recursion | P3 HOLD')
