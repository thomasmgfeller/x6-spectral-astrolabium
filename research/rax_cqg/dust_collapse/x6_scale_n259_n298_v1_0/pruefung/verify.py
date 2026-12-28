# SPDX-License-Identifier: Apache-2.0
"""Offline-Reproduktion N259–298. Ausschliesslich interne Evidenz."""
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
assert sha256((base/'grad/kern.py').read_bytes()).hexdigest()=='a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
print("PASS SHA-256",len(inventory))
logs={}
for section in ['basis','grad','transport','dynamik','kontrolle','auswahl']:
    start=section=='basis'
    wd=base/('grad' if start else section)
    cmd='kern.py' if start else 'test.py'
    run=subprocess.check_output([sys.executable,'-IBS','-X','utf8',cmd],cwd=wd)
    records=run.decode('utf8').splitlines()
    assert records==(wd/('Basis.txt' if start else 'Lauf.txt')).read_text('utf8').splitlines(),section
    logs[section]=records
    print('PASS',section,len(records))
a={}
for row in logs['basis']:
    s=row.split()
    if row.startswith('Pfad '):
        a['Pfad',s[1]]=(s[3],s[5],s[7],s[-1],s[10])
for row in logs['grad']:
    s=row.split()
    if row.startswith('Staffel ') and s[-1]=='0':
        a['Sammlung',s[1]]=tuple(s[2:7])
b={}
for row in logs['kontrolle']:
    s=row.split()
    if s[0] in ('Pfad','Sammlung') and s[1]!='6':
        b[s[0],s[1]]=tuple(s[2:7])
assert a==b and len(a)==15,(a,b)
print("PASS 15 gemeinsame Ordnungen mit N, Zielen, Vergleichszahl, S und maximalem Betrag")
print("PASS interne Reproduktion N259–N298 | P3 HOLD | keine physikalische Freigabe")
