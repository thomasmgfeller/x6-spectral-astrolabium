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
for folder in ('antrieb','geburt','rand','kontrolle'):
    out=check_output([sys.executable,'-IBS','test.py'],cwd=base/folder).decode().splitlines()
    assert out==(base/folder/'Lauf.txt').read_text('utf8').splitlines(),folder
    logs[folder]=out
    print(folder,out[-1])
# Compare the first local rejection, regardless of the delayed remote stop.
import ast
import re
def first(pair):
    failed=[s[0] for s in pair if s and s[1]!='remote']
    if not failed:
        return (32,'ok')
    j=min(failed)
    return (j,''.join(x for x,s in zip('AB',pair) if s and s[0]==j and s[1]=='tank'))
cases={}
for row in logs['antrieb']:
    if row[0] in '+-':
        direction,p,bits,rest=row.split(' ',3)
        pair=re.findall(r"end|\(\d+, '[a-z]+'\)",rest)
        assert len(pair)==2
        cases[direction,p,int(bits)]=first([None if t=='end' else ast.literal_eval(t) for t in pair])
compared=0
for row in logs['kontrolle']:
    if row[0] in '+-':
        direction,p,rest=row.split(' ',2)
        for bits,value in zip((0,20), re.findall(r"\(\d+, '[A-Za-z]+'\)",rest)):
            key=(direction,p,bits)
            if key in cases:
                assert cases[key]==ast.literal_eval(value),key
                compared+=1
assert compared==12
delta=next(row.split()[3] for row in logs['rand'] if row.startswith('L 7 '))
assert [r.split('deltaS ')[1].split()[0] for r in logs['geburt'] if 'deltaS' in r]==[delta]*2
assert 'N137 0 (6, 2)' in logs['kontrolle'] and 'N145/147 return 0 marks 6 2' in logs['geburt']
print('PASS N139–148 | 12 shared runs, small fork and marks | physical growth NOT_RUN | P3 HOLD')
