# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise SystemExit("Use Python without -O")
base = Path(__file__).resolve().parent
names = set()
for row in (base/'SHA256SUMS').read_text('utf8').splitlines():
    digest,name = row.split('  ',1)
    path = (base/name).resolve()
    assert path.is_relative_to(base) and name not in names
    assert sha256(path.read_bytes()).hexdigest()==digest,name
    names.add(name)
actual = {p.relative_to(base).as_posix() for p in base.rglob('*')
          if p.is_file() and p!=base/'SHA256SUMS' and '__pycache__' not in p.parts}
assert names==actual,names^actual
print('PASS SHA-256',len(names))
logs={}
for folder in ('rand','stabil','quer','kontrolle','skala','probe'):
    out=check_output([sys.executable,'-IBS','test.py'],cwd=base/folder).decode().splitlines()
    assert out==(base/folder/'Lauf.txt').read_text('utf8').splitlines(),folder
    logs[folder]=out
    print(folder,out[-1])
def values(folder,col):
    return {r.split()[0]:Q(r.split()[col]) for r in logs[folder][1:44]}
a,b=values('rand',2),values('kontrolle',2)
assert len(a)==43 and a=={i:-v for i,v in b.items()}
u=next(x for x in logs['stabil'] if x.startswith('nonlinear')).split()[-9:]
assert u==logs['kontrolle'][-1].split()[-9:]
print('PASS 43 time loads and 9 nonlinear loads | N109–118 | autonomous forecast NOT_RUN | P3 HOLD')
