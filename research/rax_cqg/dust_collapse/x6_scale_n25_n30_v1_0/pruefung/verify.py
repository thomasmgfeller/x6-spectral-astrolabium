# SPDX-License-Identifier: Apache-2.0
"""Reproduce the new tests, including the archived chain when unpacked."""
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
if (root/'ref').exists():
    run(cmd+['verify.py'],cwd=root/'ref',check=True)
else:
    print('Source checkout without archived chain')
for name in ['vorpruefung','n25','n26','gegenprobe','n27','n28','n29','n30']:
    path=root/name
    lines=check_output(cmd+['test.py'],cwd=path).decode('utf8').splitlines()
    assert lines==(path/'Lauf.txt').read_text('utf8').splitlines(),name
    print('PASS',name,lines[-1][:150],flush=True)
print('PASS N25–N30 | internal replay only | P3 HOLD')
