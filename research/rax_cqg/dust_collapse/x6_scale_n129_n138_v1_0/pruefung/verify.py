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
for folder in ('energie','stabil','bilanz','kontrolle'):
    out=check_output([sys.executable,'-IBS','test.py'],cwd=base/folder).decode().splitlines()
    assert out==(base/folder/'Lauf.txt').read_text('utf8').splitlines(),folder
    logs[folder]=out
    print(folder,out[-1])
def values(lines,tag,col):
    return [Q(s.split()[col]) for s in lines if s.startswith(tag)]
def pair(tag,col):
    return [values(logs['kontrolle'],sign+' '+tag,col)[0] for sign in '+-']
first=logs['energie']
assert values(first,'local_limit_sq ',1)==pair('lokal² ',2)
assert [v*v for v in values(first,'force_limit ',1)]==pair('Kraft² ',2)
assert values(first,'cost_per_arm ',1)==pair('Kosten je Arm ',-1)
a=[(s.split()[1],s.split()[3]) for s in first if s.startswith('amplitude ')]
b=[(s.split()[1],s.split()[3].replace('keiner','32')) for s in logs['kontrolle'] if ' Stopp ' in s]
assert len(a)==10 and a==b
assert values(logs['bilanz'],'total_pair_work_floor_1e12 0 ',2)==[int(2*pair('Kosten je Arm ',-1)[0]*10**12/16384**2)]
print('PASS N129–138 | 10 outcomes, 2 exact thresholds per sector | physical closure HOLD')
