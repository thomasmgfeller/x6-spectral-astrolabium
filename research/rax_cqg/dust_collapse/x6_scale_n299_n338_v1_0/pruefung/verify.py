# SPDX-License-Identifier: Apache-2.0
"""Offline-Reproduktion N299–338. Ausschliesslich interne Evidenz."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import re
if not __debug__: raise SystemExit("Ohne -O ausführen.")
base=Path(__file__).resolve().parent
inventory=set()
for record in (base/'SHA256SUMS').read_text('utf8').splitlines():
    digest,rel=record.split('  ',1)
    f=(base/rel).resolve()
    assert f.is_relative_to(base) and f not in inventory and not (base/rel).is_symlink()
    assert sha256(f.read_bytes()).hexdigest()==digest, rel
    inventory.add(f)
assert inventory=={f for f in base.rglob('*') if f.is_file() and f!=base/'SHA256SUMS' and '__pycache__' not in f.parts}
assert sha256((base/'kern.py').read_bytes()).hexdigest()=='a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
print("PASS SHA-256",len(inventory))
assert sorted(int(i) for doc in base.glob('*/Herleitung.md') for i in re.findall(r'^## N(\d+)\b',doc.read_text('utf8'),re.M))==list(range(299,339))
logs={}
for section,cmd,filename in [(k,'test','Lauf') for k in ['sym','wahl','takt','netz']]+[('netz','schnitt','Schnitt'),('netz','kopplung','Kopplung')]:
    wd=base/section
    data=subprocess.check_output([sys.executable,'-IBS','-X','utf8',cmd+'.py'],cwd=wd).decode('utf8').splitlines()
    assert data==(wd/(filename+'.txt')).read_text('utf8').splitlines(),section
    logs[section if cmd=='test' else cmd]=[row.split() for row in data if row]
    print('PASS',section,cmd,len(data))
a={r[1]:(r[4],r[5]) for r in logs['sym'] if r[0]=='words' and r[2]=='pass,'}
b={r[0]:(r[2],r[1]) for r in logs['wahl'] if r[0] in a}
assert a==b and len(a)==5
assert [(r[2],r[-1]) for r in logs['wahl'] if r[0]=='iid-pair']==[(r[1],r[-1]) for r in logs['schnitt'] if r[0]=='N318']
assert any(r[0]=='classes' and r[-1]=='66)]' for r in logs['netz'])
assert any(r[:3]==['128','13689','10795'] for r in logs['kopplung'])
print('PASS N299–N338 | interne Gegenrechnung | P3 HOLD')
