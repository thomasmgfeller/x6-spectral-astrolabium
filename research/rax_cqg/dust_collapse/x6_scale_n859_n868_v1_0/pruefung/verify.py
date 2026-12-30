# SPDX-License-Identifier: Apache-2.0
"""Offline replay of the N859–868 calculations."""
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
assert hashes['Pruefplan.md']=='46a8aca28a21aaad19e451493a8892ad36018e54f97b671d21cd66754712ac99'
assert hashes['N863.md']=='7e2569f8ae383f038dfbaaf9dbdba73cf7cfeb409152923579730828d99e0477'
for name in ('Pruefplan.md','kanal.json','gegen.json','referenz.json'):
    assert hashes[name] in (root/'N863.md').read_text('utf8')
m=json.loads((root/'lauf.json').read_bytes())
assert m['files']=={n:d for n,d in hashes.items() if n not in ('lauf.json','Entscheidung.md')}
assert (m['base'],m['plan'],m['decision'])==('984bccf4a0d797012e48e79ab456247ff304f860','7309a170551d31cc3f823bff45be1cf20931ed30','d403dcee14951afc55870838f7b14090eb550c04')
assert (m['gate'],m['P3'],m['Lambda'],m['variant'])==('N863 PASS','HOLD',0,'II')
status=(root/'Entscheidung.md').read_text('utf8')
assert hashes['lauf.json'] in status
for n in range(859,869):
    flag={863:'PASS',866:'NEGATIVE',867:'PARTIAL'}.get(n,'DONE')
    assert f'| N{n} | {flag} |' in status
sys.path.insert(0,str(root))
import referenz, kanal, gegen, abgleich, lesen, bilanz
a,b=kanal.run(),gegen.run()
c=referenz.run()
abgleich.check(a,b,c)
for name,result in [('referenz',c),('kanal',a),('gegen',b),('lesen',lesen.run(a)),('bilanz',bilanz.run())]:
    assert json.loads(json.dumps(result))==json.loads((root/(name+'.json')).read_bytes()), name
print('PASS N859–N868 | N863 PASS in auxiliary model | 296/296 | N866 NEGATIVE | N867 PARTIAL | P3 HOLD')
