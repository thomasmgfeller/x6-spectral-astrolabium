# SPDX-License-Identifier: Apache-2.0
"""Check package bytes and replay calculations. Python 3.12, no external dependencies."""
import sys
from pathlib import Path
from hashlib import sha256
from subprocess import run,check_output
if not __debug__:
    raise SystemExit("Run without optimization")
root=Path(__file__).resolve().parent
expected=set()
for row in (root/'SHA256SUMS').read_text('utf8').splitlines():
    digest,name=row.split('  ',1)
    path=(root/name).resolve()
    assert path.is_relative_to(root) and name not in expected
    assert sha256(path.read_bytes()).hexdigest()==digest,name
    expected.add(name)
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p!=root/'SHA256SUMS' and '__pycache__' not in p.parts}
assert actual==expected,actual^expected
print('PASS SHA-256',len(expected),flush=True)
cmd=[sys.executable,'-IBS']
run(cmd+['verify.py'],cwd=root/'ref',check=True)
run(cmd+['generator.py'],cwd=root/'n12',check=True)
for i in range(7,13):
    path=root/f'n{i}'
    cases=[('test.py','Lauf.txt')]
    if i==10: cases.append(('optik.py','Optik.txt'))
    if i==12: cases.append(('kontrolle12.py','Kontrolle.txt'))
    for file,log in cases:
        lines=check_output(cmd+[file],cwd=path).decode('utf8').splitlines()
        assert lines==(path/log).read_text('utf8').splitlines(),(path,file)
        print('PASS',path.name,file,lines[-1],flush=True)
print('PASS N7–N12 | internal replay only | P3 HOLD')
