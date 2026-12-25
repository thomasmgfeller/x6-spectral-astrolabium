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
stages=sorted(root.glob('n[1-6]'))
assert [p.name for p in stages] in (['n5','n6'],['n1','n2','n3','n4','n5','n6'])
cmd=[sys.executable,'-IBS']
if len(stages)==6:
    run(cmd+['verify.py'],cwd=root/'ref',check=True)
for path in stages:
    cases=[('test.py','Lauf.txt')]
    if path.name=='n5':
        cases.append(('kontrolle.py','Kontrolle.txt'))
    if path.name=='n6':
        cases.append(('bewegung.py','Bewegung.txt'))
    for file,log in cases:
        actual=check_output(cmd+[file],cwd=path).decode('utf8').splitlines()
        assert actual==(path/log).read_text('utf8').splitlines(),(path,file)
        print('PASS',path.name,file,actual[-1],flush=True)
print('PASS | Reproduktion einschliesslich Gegenbeispielen | P3 HOLD')
