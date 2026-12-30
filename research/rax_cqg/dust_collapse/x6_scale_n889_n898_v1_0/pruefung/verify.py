# SPDX-License-Identifier: Apache-2.0
"""Offline replay of the N889–898 calculations."""
from pathlib import Path
import sys
import json
from hashlib import sha256

if not __debug__:
    raise SystemExit("Run without -O")
root = Path(__file__).resolve().parent
hashes = {}
for line in (root/'SHA256SUMS').read_text('utf8').splitlines():
    digest, name = line.split('  ', 1)
    p = root/name
    assert name == p.name and name not in hashes and p.is_file() and not p.is_symlink(), name
    assert sha256(p.read_bytes()).hexdigest() == digest, name
    hashes[name] = digest
assert set(hashes) == {p.name for p in root.iterdir() if p.name not in ('SHA256SUMS','__pycache__')}
assert hashes['kern.py']=='a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
assert hashes['Pruefplan.md']=='cc64a430c183aeeee52bcd1777331d9edda77c6fea13a81406f12ec57af98dbc'
assert hashes['N893.md']=='56329f096ced66ee37b11cdb7b052986ba24f188f72bf2f935a6b925a6e408be'
modules=('motor','kontrolle','fehler','dritte','alt','paar','probe','folge','zeugen')
for name in ['Pruefplan.md']+[n+'.json' for n in modules]:
    assert hashes[name] in (root/'N893.md').read_text('utf8')
m=json.loads((root/'lauf.json').read_bytes())
assert m['files']=={n:d for n,d in hashes.items() if n not in ('lauf.json','Entscheidung.md')}
assert (m['base'],m['plan'],m['decision'])==('ede11a0331ef4ed4cf12a2391cbaf8dbcd655aae','6419c5ea8d690c8dba59824e92f66225d07dab9c','4de57c54b6c6769a62632a39567a61d38ecedda8')
assert (m['gate'],m['P3'],m['Lambda'],m['variant'])==('N893 STOP','HOLD',0,'II')
status=(root/'Entscheidung.md').read_text('utf8')
assert hashes['lauf.json'] in status
for n in range(889,899):
    flag={892:'NEGATIVE',893:'STOP'}.get(n,'NOT_RUN' if 894<=n<=897 else 'DONE')
    assert f'| N{n} | {flag} |' in status and m['steps']['N'+str(n)]==flag
sys.path.insert(0,str(root))
import abgleich
results={}
for name in modules:
    data=json.loads(json.dumps(__import__(name).run()))
    assert data==json.loads((root/(name+'.json')).read_bytes()),name
    results[name]=data
    print(name,'OK',flush=True)
assert abgleich.check(results)==48
print('PASS N889–N898 replay | N893 STOP | 296 free inputs | N894–897 NOT_RUN | P3 HOLD')
