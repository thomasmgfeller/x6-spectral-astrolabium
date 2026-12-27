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
for folder in ('speicher','stabil','robust','skala','kontrolle','aktiv'):
    out=check_output([sys.executable,'-IBS','test.py'],cwd=base/folder).decode().splitlines()
    assert out==(base/folder/'Lauf.txt').read_text('utf8').splitlines(),folder
    logs[folder]=out
    print(folder,out[-1])
# Compare convolution with independent matrix powers and geometric series.
floors=[list(map(int,line.split()[-3:])) for line in logs['stabil'] if line.startswith('pulse floors')]
matrix=[int(line.split()[-1]) for line in logs['aktiv'] if line.startswith('floor')]
kernels=[[Q(x) for x in line.split()[2:]] for line in logs['robust'] if ' B ' in line]
assert len(floors)==len(kernels)==2 and len(matrix)==4
for i,(peak,command,cost) in enumerate(floors):
    assert int(max(map(abs,kernels[i]))*10**6)==peak
    assert [command,cost]==[v//10**6 for v in matrix[2*i:2*i+2]]
print('PASS N119–128 | internal only | physical energy open | P3 HOLD')
