# SPDX-License-Identifier: Apache-2.0
"""Offline replay of the N879–888 calculations."""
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
assert hashes['Pruefplan.md']=='eba57fd01a314debaa85a5aedbbbbd35034e4beedfd1701795d1ec9c755ec4e9'
assert hashes['N883.md']=='a419205f53e094336fad74a4dc2719a0d166c4a6321d3c900ae46c0aec2a1f49'
for name in ('Pruefplan.md','motor.json','kontrolle.json','referenz.json','stufe.json','nulltest.json'):
    assert hashes[name] in (root/'N883.md').read_text('utf8')
m=json.loads((root/'lauf.json').read_bytes())
assert m['files']=={n:d for n,d in hashes.items() if n not in ('lauf.json','Entscheidung.md')}
assert (m['base'],m['plan'],m['decision'])==('6e0e5fc33d18b0de7972dc02b4963f3b52ce6bbe','8ee2c7c35958bdaddb874d4dbf76b256736dc97a','d405659c6b1d66d4209e6155cdf40f3570aeb4fd')
assert (m['gate'],m['P3'],m['Lambda'],m['variant'])==('N883 PASS','HOLD',0,'II')
status=(root/'Entscheidung.md').read_text('utf8')
assert hashes['lauf.json'] in status
for n in range(879,889):
    flag={879:'NEGATIVE',883:'PASS',884:'PARTIAL',885:'NEGATIVE',886:'NEGATIVE',887:'PARTIAL'}.get(n,'DONE')
    assert f'| N{n} | {flag} |' in status and m['steps']['N'+str(n)]==flag
sys.path.insert(0,str(root))
import motor, kontrolle, referenz, nulltest, abgleich, stufe, synchron, fehler, dritte, bilanz
results={}
for module in (motor,kontrolle,referenz,nulltest,stufe,synchron,fehler,dritte,bilanz):
    name=module.__name__
    data=json.loads(json.dumps(module.run()))
    assert data==json.loads((root/(name+'.json')).read_bytes()),name
    results[name]=data
    print(name,'OK',flush=True)
assert abgleich.check(*(results[n] for n in ('motor','kontrolle','referenz','nulltest')))==60
assert results['motor']['matrices']==results['dritte']['matrices']
print('PASS N879–N888 | N883 PASS auxiliary model | 296/296 | N885 and N886 NEGATIVE | N887 PARTIAL | P3 HOLD')
