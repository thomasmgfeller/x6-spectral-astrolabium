# SPDX-License-Identifier: Apache-2.0
"""Vollständigen Paketinhalt und protokollierte Berechnungen offline prüfen."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise SystemExit('Ohne Optimierung starten')
root = Path(__file__).resolve().parent
step = 40
expected = set()
for row in (root/'SHA256SUMS').read_text('utf-8').splitlines():
    digest, name = row.split('  ', 1)
    path = (root/name).resolve()
    assert path.is_relative_to(root) and name not in expected and path.is_file(), name
    assert sha256(path.read_bytes()).hexdigest() == digest, name
    expected.add(name)
actual = {p.relative_to(root).as_posix() for p in root.rglob('*')
          if p.is_file() and p!=root/'SHA256SUMS' and '__pycache__' not in p.parts
          and not any(x.startswith('.') for x in p.relative_to(root).parts)}
assert expected == actual, expected ^ actual
print('PASS SHA-256', len(actual), flush=True)
subprocess.run([sys.executable, '-IBS', 'verify.py'], cwd=root/'ref', check=True)

reports=[]
for module in ['a36', 'a36check', 'a37', 'a37rank', 'a38', 'a39', 'a40']:
    out = subprocess.check_output([sys.executable,'-IBS','test.py'], cwd=root/module)
    lines = out.decode('utf-8').splitlines()
    assert lines == (root/module/'Lauf.txt').read_text('utf-8').splitlines(), module
    reports.extend(lines)
    print(*lines, sep='\n', flush=True)
assert reports == (root/'Lauf.txt').read_text('utf-8').splitlines()
print(f'PASS I1.{step} | Reproduktion, P3 HOLD')
