# SPDX-License-Identifier: Apache-2.0
"""Check inventory, four runs, intervals and curvature."""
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
for name in ('seite','ausgleich','struktur','kontrolle'):
    wd=base/name
    out=check_output([sys.executable,'-IBS','test.py'],cwd=wd).decode('utf8').splitlines()
    assert out==(wd/'Lauf.txt').read_text('utf8').splitlines(),name
    logs[name]=[s.split() for s in out]
    print('PASS',name,len(out))
from fractions import Fraction as Q
def pair(s, power=12):
    a,b=s.split('/')[0][1:-1].split(',')
    return Q(int(a),10**power),Q(int(b),10**power)

def covers(big,small):
    assert big[0]<=small[0]<=small[1]<=big[1],(big,small)

def row(section,*keys):
    r,=[x for x in logs[section] if x[:len(keys)]==list(keys)]
    return r

def sm(tag):
    _,a,b,_,scale=row('ausgleich',tag)
    return tuple(Q(int(t),10**int(scale[4:])) for t in (a,b))

for i,tag in enumerate('EFG'):
    covers(pair(row('seite','78')[i+1],10),sm(tag+'78'))
    for arm in ['e770','e771']:
        assert pair(row('kontrolle','78',arm)[i+2])==sm(tag+'78')
        covers(pair(row('seite','D','gg')[2],10),pair(row('kontrolle','79','gg',arm)[6]))
for i,(tag,key) in enumerate([('y',None),('v','k'),('u','p'),('w','l')]):
    q=int(row('struktur','Box')[3+i])
    region=(Q(q,10**12),Q(q+1,10**12))
    covers(region,sm(tag))
    if key is None:
        assert region==pair(row('kontrolle','y','7','7')[3])
        continue
    a=row('kontrolle',key)
    assert region==pair(a[1]) and pair(a[3])==sm(key.upper())
    center=Q(int(row('kontrolle','Mitte',key)[2]),10**44)
    covers((center-Q(1,10**32),center+Q(1,10**32)),sm(tag))
for key,other in [('ee','ee'),('0f','f0'),('fg','fg')]:
    a=row('seite',key)
    b=row('kontrolle',other)
    for i in (1,2):
        covers(pair(a[i],10),pair(b[2*i-1]))
for sign in ('1','-1'):
    a=row('struktur','Block',sign)
    covers((int(a[-2][1:-1]),int(a[-1][:-1])),pair(row('kontrolle','Hff',sign)[2]))
print('PASS N198 | Ausgangswerte, Seitentyp, Zeiten, Gewichte, Krümmungen')
print('PASS N189–N198 | intern | autonome Dynamik NOT_RUN | P3 HOLD')
