# SPDX-License-Identifier: Apache-2.0
"""Check inventory, four runs, time brackets, loads and curvature."""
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
for name in ('last','moden','geraet','kontrolle'):
    wd=base/name
    out=check_output([sys.executable,'-IBS','test.py'],cwd=wd).decode('utf8').splitlines()
    assert out==(wd/'Lauf.txt').read_text('utf8').splitlines(),name
    logs[name]=[s.split() for s in out]
    print('PASS',name,len(out))
from fractions import Fraction as Q
def pair(token):
    values, power=token.split('/10^')
    return [Q(int(x),10**int(power)) for x in values[1:-1].split(',')]
def contains(bounds, target):
    assert bounds[0]<=target[0]<=target[1]<=bounds[1],(bounds,target)
a,b,c=logs['last'],logs['moden'],logs['kontrolle']
def local(key):
    return [(Q(r[0]),Q(r[4])) for r in a if len(r)==5 and r[2]==key]
for key,tag,idx,num in [('y','A7',3,1),('H','H',1,1),('v','v',1,2),('w','w',1,1),
                        ('E','R',2,1),('K','v',3,2),('L','w',3,1)]:
    direct=[pair(r[idx]) for r in c if r[0]==tag and
            (tag!='R' or (r[1].startswith('e') and pair(r[2])[0]>1))]
    assert len(direct)==len(local(key))==num
    for bounds,target in zip(local(key),direct):
        contains(bounds,target)
modes=[r for r in b if r[0] in ('77','78','79')]
direct=[r for r in c if r[0]=='gleich']
assert len(direct)==5 and len(modes)==7
for i,row in enumerate([modes[0]]+modes):
    contains([Q(int(row[j]),10**9) for j in (3,5)],pair(direct[i//2][1+2*(i%2)]))
assert direct[-1]==direct[2]
j=Q(logs['geraet'][0][-1].split('=')[1])
contains((j-Q(1,10**10),j+Q(1,10**10)),pair(next(r[2] for r in c if r[:2]==['R','e770'] and pair(r[2])[0]>1)))
print('PASS N188 | Zeiten, Gewichte, Zusatzlast und Eigenwerte')
print('PASS N179–N188 | intern | physische Kopplung NOT_RUN | P3 HOLD')
