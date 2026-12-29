# SPDX-License-Identifier: Apache-2.0
"""Offline reproduction of N499–538."""
import hashlib
import json
import re
import subprocess
import sys
from fractions import Fraction as Q
from pathlib import Path

if not __debug__:
    raise SystemExit('Remove -O or -OO')
base = Path(__file__).resolve().parent
checks = {}
for line in (base/'SHA256SUMS').read_text('utf8').splitlines():
    digest, name = line.split('  ', 1)
    path = base/name
    assert path.parent == base and not path.is_symlink() and name not in checks
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, name
    checks[name] = digest
assert set(checks) == {p.name for p in base.iterdir() if p.name not in ('SHA256SUMS','__pycache__')}
assert checks['kern.py'] == 'a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
steps = re.findall(r'^## N(\d+)\b', (base/'Herleitung.md').read_text('utf8'), re.M)
assert list(map(int,steps)) == list(range(499,539))
data = {}
for script in ('ketten','gegenprobe','familie','bilanz','regel'):
    output = subprocess.check_output([sys.executable,'-IBS',script+'.py'],cwd=base)
    if script == 'ketten':
        print(output.decode().strip())
    else:
        data[script] = json.loads(output)
        assert data[script] == json.loads((base/(script+'.json')).read_bytes()), script
        print('PASS', script)
assert len(data['bilanz']) == 24
for row in data['bilanz']:
    n = 1+row['on']
    e = row['delta'] if row['on'] and row['mode']=='adjusted' else 0
    point = data['gegenprobe']['roots'][f'{n},4,{e}']
    def agrees(bounds,value):
        assert all(round(Q(u),8)==Q(value) for u in bounds)
    for k in ('x','y','mX','mY'):
        if k in ('x','y') or row['mode']=='adjusted':
            agrees(point[k],row[k.lower()])
    test, = [v for v in data['gegenprobe']['tests']
             if (v['n'],v['j'],v['sender'],v['E']) == (n,4,row['sender'],row['delta'])]
    agrees(test[row['mode']],row['dm'])
    if row['mode']=='fixed':
        agrees(test['held_RY'],row['ry'])
print('PASS N499–N538 | 45/360 | 24 controls | 84 proposals | P3 HOLD')
