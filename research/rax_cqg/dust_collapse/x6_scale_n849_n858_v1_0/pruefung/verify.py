# SPDX-License-Identifier: Apache-2.0
"""Offline replay of the N849–858 calculations."""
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
assert hashes['Pruefplan.md']=='5a278d0472658e813bbfad355424301c76269c809d5deec68f16ceb241ac73c5'
assert hashes['N853.md']=='d3f9fc28225ee2095c55923432b698bf7cb2c17dad32230cea5ad87e4e5419a8'
for name in ('Pruefplan.md','zeit.json','gegen.json'):
    assert hashes[name] in (root/'N853.md').read_text('utf8')
m=json.loads((root/'lauf.json').read_bytes())
assert m['files']=={n:d for n,d in hashes.items() if n not in ('lauf.json','Entscheidung.md')}
assert m['base']=='5e475011e3e5facfe344539039828573497d8aeb'
assert (m['gate'],m['P3'],m['Lambda'],m['variant'])==('N853 PASS','HOLD',0,'II')
status=(root/'Entscheidung.md').read_text('utf8')
assert hashes['lauf.json'] in status
for n in range(849,859):
    flag={853:'PASS',856:'PARTIAL',857:'PARTIAL'}.get(n,'DONE')
    assert f'| N{n} | {flag} |' in status
sys.path.insert(0,str(root))
import zeit, gegen, abgleich, lesen, bilanz
a,b=zeit.run(),gegen.run()
abgleich.check(a,b)
for name,result in [('zeit',a),('gegen',b),('lesen',lesen.run(a)),('bilanz',bilanz.run())]:
    assert json.loads(json.dumps(result))==json.loads((root/(name+'.json')).read_bytes()), name
print('PASS N849–N858 | N853 PASS in auxiliary model | 296/296 | N856–857 PARTIAL | P3 HOLD')
