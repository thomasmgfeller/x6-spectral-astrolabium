# SPDX-License-Identifier: Apache-2.0
"""Offline replay of the N839–848 calculations."""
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
assert hashes['Pruefplan.md']=='686df28376ed749e8385724f043412b96ad22644e4b1d24d846dab1cda336d84'
assert hashes['N843.md']=='f704bc44e25b460f97af10f2891dfa476eb356329b4b12d47869c891eb369b56'
for name in ('auswahl.json','dreier.json','kontrolle.json'):
    assert hashes[name] in (root/'N843.md').read_text('utf8')
m = json.loads((root/'lauf.json').read_bytes())
assert m['files']=={n:d for n,d in hashes.items() if n not in ('lauf.json','Entscheidung.md')}
assert m['base']=='163f4f9b6eaf5778fae228417d87b303484eaa43'
assert (m['gate'],m['P3'],m['Lambda'],m['variant'])==('N843 PASS_CONDITIONAL','HOLD',0,'II')
assert m['full_coverage'] is False
status=(root/'Entscheidung.md').read_text('utf8')
assert hashes['lauf.json'] in status
for n in range(839,849):
    flag={843:'PASS_CONDITIONAL',846:'PARTIAL',847:'PARTIAL'}.get(n,'DONE')
    assert f'| N{n} | {flag} |' in status
sys.path.insert(0,str(root))
import dreier, kontrolle, auswahl, abgleich, lesen, dynamik
d,b,a=dreier.run(),kontrolle.run(),auswahl.run()
abgleich.check(d,b,a)
for name,result in [('dreier',d),('kontrolle',b),('auswahl',a),
                    ('lesen',lesen.run(d)),('dynamik',dynamik.run())]:
    assert json.loads(json.dumps(result))==json.loads((root/(name+'.json')).read_bytes()), name
print('PASS N839–N848 | N843 PASS_CONDITIONAL | 280/296 | N846–847 PARTIAL | P3 HOLD')
