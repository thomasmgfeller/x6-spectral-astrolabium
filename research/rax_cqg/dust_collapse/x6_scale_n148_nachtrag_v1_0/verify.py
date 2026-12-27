# SPDX-License-Identifier: Apache-2.0
"""Inventar, Prüfsummen und alle Rechnungen des Nachtrags prüfen."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise SystemExit("Bitte ohne -O ausführen.")

root = Path(__file__).resolve().parent
names = set()
for line in (root/'SHA256SUMS').read_text('utf8').splitlines():
    digest, name = line.split('  ', 1)
    assert Path(name).name == name and name not in names
    names.add(name)
    assert sha256((root/name).read_bytes()).hexdigest() == digest, name
assert names == {p.name for p in root.iterdir() if p.is_file() and p.name != 'SHA256SUMS'}
print('PASS SHA-256', len(names))
log = ''.join(check_output([sys.executable, '-IBS', script], cwd=root).decode('utf8')
              for script in ('polynom.py', 'marken.py', 'kontrolle.py'))
assert log.splitlines() == (root/'Lauf.txt').read_text('utf8').splitlines()
print(log, end='')
print('PASS N148 Nachtrag | P3 HOLD | physisches Wachstum NOT_RUN')
