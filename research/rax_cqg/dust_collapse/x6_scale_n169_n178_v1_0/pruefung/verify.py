# SPDX-License-Identifier: Apache-2.0
"""Check inventory, five standalone runs, root brackets and subset histograms."""
from pathlib import Path
from hashlib import sha256
from subprocess import check_output
import sys

if not __debug__:
    raise SystemExit('Bitte ohne -O starten')
base = Path(__file__).resolve().parent
seen = set()
for row in (base/'SHA256SUMS').read_text('utf8').splitlines():
    digest, name = row.split('  ',1)
    p = (base/name).resolve()
    assert p.is_relative_to(base) and name not in seen
    assert sha256(p.read_bytes()).hexdigest()==digest,name
    seen.add(name)
assert seen=={p.relative_to(base).as_posix() for p in base.rglob('*')
              if p.is_file() and p!=base/'SHA256SUMS' and '__pycache__' not in p.parts}
print('PASS SHA-256',len(seen))
logs={}
for name in ('lokal','dynamik','folge','kontrolle','verband'):
    wd=base/name
    out=check_output([sys.executable,'-IBS','test.py'],cwd=wd).decode('utf8').splitlines()
    assert out==(wd/'Lauf.txt').read_text('utf8').splitlines(),name
    logs[name]=[s.split() for s in out]
    print('PASS',name,len(out))
roots={tuple(r[1:4]):list(map(int,r[4:])) for r in logs['lokal'] if r[0]=='y'}
assert len(roots)==44
for r in logs['kontrolle']:
    if r[0]!='N178': continue
    l,h=roots.pop(tuple(r[1:4]))
    assert l*1000<=int(r[4])<int(r[5])<=h*1000
    assert int(r[6])==int(int(r[2])+int(r[3])<=3)
assert not roots
for label in ('I','II','III'):
    a,b=logs['folge'],logs['verband']
    i,=[i for i,r in enumerate(a) if r[0]==label]
    j,=[j for j,r in enumerate(b) if r[0]==label]
    assert a[i][2]==b[j][1] and a[i+1][2:]==b[j+1][1:]
    assert int(a[i][2])+int(b[j][2])==262143
print('PASS N178 | 44 Wurzelintervalle | 3 Histogramme mit je 18 Klassen')
print('PASS N169–N178 | intern | physische Kopplung NOT_RUN | P3 HOLD')
