# SPDX-License-Identifier: Apache-2.0
"""Offline replay of the two independent N829–832 calculations."""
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
assert hashes['kern.py'] == 'a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
assert hashes['N833.md'] == '680459b5fa72d3b801934d555772e1f92f87d714be485b45762c0b796fd3af0d'
for name in ('Pruefplan.md','messung.json','kontrolle.json'):
    assert hashes[name] in (root/'N833.md').read_text('utf8')
m = json.loads((root/'lauf.json').read_bytes())
assert m['files']=={n:d for n,d in hashes.items() if n not in ('lauf.json','Entscheidung.md')}
assert m['base']=='0c13c10eab4a9b863689522af3cc6ce1678b412e'
assert (m['gate'],m['P3'],m['Lambda'],m['variant'])==('N833 STOP','HOLD',0,'II')
assert m['dependent']=={f'N{i}':'NOT_RUN' for i in range(834,838)}
status=(root/'Entscheidung.md').read_text('utf8')
assert hashes['lauf.json'] in status
for n in range(829,839):
    flag='DONE' if n<833 or n==838 else ('STOP' if n==833 else 'NOT_RUN')
    assert f'| N{n} | {flag} |' in status
sys.path.insert(0,str(root))
import messung
import kontrolle
a,b=messung.run(),kontrolle.run()
messung.check(a,b)
for name,result in [('messung',a),('kontrolle',b)]:
    assert json.loads(json.dumps(result))==json.loads((root/(name+'.json')).read_bytes())
assert a['admissible']==0 and a['stationary_peak'] is None
print('PASS N829–N838 | 5940 cases | N833 STOP | N834–837 NOT_RUN | P3 HOLD')
