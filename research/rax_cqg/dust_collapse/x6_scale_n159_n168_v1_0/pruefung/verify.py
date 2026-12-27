# SPDX-License-Identifier: Apache-2.0
"""N168. Rechne alle Teilversuche nach und prüfe gemeinsame, exakte Resultate."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise SystemExit("Bitte ohne -O starten.")
base = Path(__file__).resolve().parent
names = set()
for row in (base/'SHA256SUMS').read_text('utf8').splitlines():
    digest, name = row.split('  ',1)
    path = (base/name).resolve()
    assert path.is_relative_to(base) and name not in names
    assert sha256(path.read_bytes()).hexdigest() == digest, name
    names.add(name)
actual = {p.relative_to(base).as_posix() for p in base.rglob('*')
          if p.is_file() and p != base/'SHA256SUMS' and '__pycache__' not in p.parts}
assert names == actual, names ^ actual
print('PASS SHA-256',len(names))
logs = {}
for folder in ('reaktion','dynamik','code','wachstum','statistik','kontrolle','gegenprobe'):
    rows = check_output([sys.executable,'-IBS','test.py'],cwd=base/folder).decode().splitlines()
    assert rows == (base/folder/'Lauf.txt').read_text('utf8').splitlines(),folder
    logs[folder] = rows
    print('PASS',folder,len(rows),'Zeilen')

# Vergleich der jeweils separat berechneten Resultate.
from math import factorial, prod, gcd
direct = [list(map(int,r.split()[-2:])) for r in logs['reaktion'] if r.startswith('N160 ') and '77 Orte' in r]
audit = [list(map(int,r.split()[-2:])) for r in logs['kontrolle'] if 'A8 Unter-' in r]
classes = ('I','II','III')
assert len(direct)==len(audit)==3
for (a,b),(lo,hi) in zip(direct,audit):
    assert a*10**12<lo<hi<b*10**12
sums = [int(r.split()[1]) for r in logs['gegenprobe'] if r.startswith('Folgen ')]
assert len(sums)==3
moments=[]
for k,name in enumerate(classes):
    label,row=logs['code'][k].split()
    assert label==name
    M=list(map(int,row.replace('/','')))
    assert sum(M)==18 and len(M)==25
    assert sums[k]*prod(factorial(v) for v in M)==factorial(18)
    g=[4*(j//5+j%5)+29 for j,n in enumerate(M) for _ in range(n)]
    assert sum(g)==810
    assert logs['reaktion'][15+k*2].startswith('N159 '+label+' ')
    assert Q(logs['reaktion'][15+k*2].split()[-1])==sum(g)*Q(1062,137)**2/4096
    moments.append(Q(sum((v-45)**4 for v in g),18))
    assert moments[-1]==Q(logs['statistik'][k].split()[2])
assert moments==[1024,1024,Q(4096,3)]
for j,t in ((0,1),(14,7340033)):
    growth, = [r for r in logs['wachstum'] if r.startswith(f'N166 x,y = 0 {j} |')]
    counted, = [r for r in logs['gegenprobe'] if r.startswith(f't21 = {t} |')]
    ratio = list(map(int,growth.split('|')[1].split('=')[1].split()))
    assert [n//gcd(*ratio) for n in ratio]==list(map(int,counted.split()[-3:]))
print('PASS N168 | A8, Elternfolgen, Spitzenlasten, vierte Momente, zwei Chancenverhältnisse')
print('PASS N159–N168 | interne Nachrechnung | physische Kopplung NOT_RUN | P3 HOLD')
