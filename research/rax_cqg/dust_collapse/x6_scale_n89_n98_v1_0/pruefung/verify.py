# SPDX-License-Identifier: Apache-2.0
"""Check membership, SHA-256 and deterministic output. Python 3.12."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise SystemExit("Run without optimization")
root = Path(__file__).resolve().parent
expected = set()
for row in (root/'SHA256SUMS').read_text('utf8').splitlines():
    digest,name = row.split('  ',1)
    path = (root/name).resolve()
    assert path.is_relative_to(root) and name not in expected
    assert sha256(path.read_bytes()).hexdigest()==digest,name
    expected.add(name)
actual = {p.relative_to(root).as_posix() for p in root.rglob('*')
          if p.is_file() and p!=root/'SHA256SUMS' and '__pycache__' not in p.parts}
assert actual==expected,actual^expected
print('PASS SHA-256',len(expected),flush=True)
for name in ['wachstum','kontrolle','signal','ablesung','quelle','geometrie']:
    folder=root/name
    lines=check_output([sys.executable,'-IBS','test.py'],cwd=folder).decode('utf8').splitlines()
    assert lines==(folder/'Lauf.txt').read_text('utf8').splitlines(),name
    print(name,lines[-1],flush=True)
print('PASS N89–N98 | astronomical fit NOT_RUN | internal only | P3 HOLD')
