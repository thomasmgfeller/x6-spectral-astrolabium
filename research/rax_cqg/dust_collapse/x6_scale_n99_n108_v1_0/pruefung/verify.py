# SPDX-License-Identifier: Apache-2.0
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys
if not __debug__:
    raise SystemExit('Use standard Python without -O')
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
for folder in ('uhr','kontrolle','bilanz','dichte','probe'):
    jobs = [('test.py','Lauf.txt')]
    if folder=='probe':
        jobs.append(('diagnose.py','Diagnose.txt'))
    for script,log in jobs:
        out=check_output([sys.executable,'-IBS',script],cwd=base/folder).decode().splitlines()
        assert out==(base/folder/log).read_text('utf8').splitlines(),folder
        print(folder,out[-1])
print('PASS N99–N108 | conditional control only | astronomical test NOT_RUN | P3 HOLD')
