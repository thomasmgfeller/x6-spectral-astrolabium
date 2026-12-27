# SPDX-License-Identifier: Apache-2.0
"""N158. Rechne alle Teilversuche nach und prüfe gemeinsame, exakte Resultate."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise SystemExit("Bitte ohne -O starten.")
base = Path(__file__).resolve().parent
names = set()
for row in (base/'SHA256SUMS').read_text('utf8').splitlines():
    digest, name = row.split('  ',1)
    path = (base/name).resolve()
    assert path.is_relative_to(base) and name not in names
    assert sha256(path.read_bytes()).hexdigest() == digest, name
    names.add(name)
actual = {p.relative_to(base).as_posix() for p in base.rglob('*')
          if p.is_file() and p != base/'SHA256SUMS' and '__pycache__' not in p.parts}
assert names == actual, names ^ actual
print('PASS SHA-256',len(names))
logs = {}
for folder in ('variation','auswahl','wachstum','kontrolle','profil'):
    rows = check_output([sys.executable,'-IBS','test.py'],cwd=base/folder).decode().splitlines()
    assert rows == (base/folder/'Lauf.txt').read_text('utf8').splitlines(),folder
    logs[folder] = rows
    print('PASS',folder,len(rows),'Zeilen')

def values(folder, key):
    return [s[len(key)+1:] for s in logs[folder] if s.startswith(key+' ')]

for first, second in [('A3','fix'),('K','nach'),('Hf','frei'),('A','41'),
                      ('H78','78'),('H82','82'),('E','41nach')]:
    x = values('variation', first)
    y = [s for s in values('kontrolle', second) if s.startswith('(')]
    assert len(x) == 2 and x == y, (first,second)
for first, second in [('H','voll'),('A','fix'),('E','nach')]:
    x, = values('variation','trace differences '+first)
    y, = values('kontrolle',second+' deltaSpur')
    assert list(map(Q,x.split())) == list(map(Q,y.split()[:3]))
assert values('variation','response 14') == values('kontrolle','s14') == ['2 74/45','0 0']
mat = {s.split()[0]:s.split()[1] for s in values('auswahl','Matrix')}
profiles = {s.split()[-1]:int(s.split()[0]) for s in values('profil','M88')}
assert len(mat)==len(profiles)==3 and set(mat.values())==set(profiles)
probe, = values('kontrolle','Zusatz A8 B8')
for k,v in zip(('I','II','III'),map(int,probe.split()),strict=True):
    assert values('auswahl',k+' A8 B8 normiert') == ['0 '+str(v)]
    assert v == -4*profiles[mat[k]]
    if k != 'III':
        assert values('wachstum', k)[0].split()[-1] == values('auswahl',k+' Gewichte')[0].split()[-3]
print('PASS 14 Matrixvergleiche | 9 Spurmomente | s14 | 3 Elternmatrizen | A8/B8')
print('PASS N149–N158 | interne Reproduktion | physisches Wachstum NOT_RUN | P3 HOLD')
