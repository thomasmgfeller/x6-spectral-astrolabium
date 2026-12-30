# SPDX-License-Identifier: Apache-2.0
"""Offline replay of the N869–878 calculations."""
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
assert hashes['Pruefplan.md']=='fdf501f42bc390b4a89dac58a509e06f0ebcebc381e8eb2faf84c0ae53be2aeb'
assert hashes['N873.md']=='fcb1dce010ed6b1cf19bf3f7c2e989c8dd64aadd7c3708ceef2dfab573d68787'
for name in ('Pruefplan.md','schieber.json','gegen.json','referenz.json'):
    assert hashes[name] in (root/'N873.md').read_text('utf8')
m=json.loads((root/'lauf.json').read_bytes())
assert m['files']=={n:d for n,d in hashes.items() if n not in ('lauf.json','Entscheidung.md')}
assert (m['base'],m['plan'],m['decision'])==('19b1e1b200cceef20650647357866e2fc1251440','2f4095615655df7038f1c75ca06dd46ec08bd5df','5bcd386576f9926dabde59cf9e4a8bfdce571da0')
assert (m['gate'],m['P3'],m['Lambda'],m['variant'])==('N873 PASS','HOLD',0,'II')
status=(root/'Entscheidung.md').read_text('utf8')
assert hashes['lauf.json'] in status
for n in range(869,879):
    flag={873:'PASS',874:'PARTIAL',876:'NEGATIVE',877:'PARTIAL'}.get(n,'DONE')
    assert f'| N{n} | {flag} |' in status and m['steps']['N'+str(n)]==flag
sys.path.insert(0,str(root))
import schieber, gegen, referenz, abgleich, lesen, stufe, bilanz
a,b,c=schieber.run(),gegen.run(),referenz.run()
abgleich.check(a,b,c)
for name,result in [('referenz',c),('schieber',a),('gegen',b),('lesen',lesen.run()),('stufe',stufe.run()),('bilanz',bilanz.run())]:
    assert json.loads(json.dumps(result))==json.loads((root/(name+'.json')).read_bytes()), name
print('PASS N869–N878 | N873 PASS in split auxiliary model | 296/296 | N874 PARTIAL | N876 NEGATIVE | N877 PARTIAL | P3 HOLD')
