"""Offline integrity and reproduction check of the X6-QGC review."""
from pathlib import Path
import hashlib, subprocess, sys
if not __debug__:
    raise SystemExit('Bitte ohne -O starten')
root=Path(__file__).resolve().parent
wanted={}
for line in (root/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
    h,name=line.split('  ',1)
    assert name not in wanted and len(h)==64, name
    wanted[name]=h
actual={p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
        for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts
        and p!=root/'SHA256SUMS' and p.name!='.DS_Store'}
assert actual==wanted, sorted(k for k in set(actual)|set(wanted) if actual.get(k)!=wanted.get(k))
print('PASS |',len(actual),'Dateien nach SHA-256 geprüft.',flush=True)
proc=subprocess.run([sys.executable,'-IBS','testlauf.py'],cwd=root,check=True,stdout=subprocess.PIPE)
assert proc.stdout.decode('utf8').splitlines()==(root/'Lauf.txt').read_text(encoding='utf8').splitlines(), 'Lauf.txt'
print('PASS | Nachrechnung stimmt mit Lauf.txt überein. Modell und Software geprüft. Hardware NOT_RUN. P3 HOLD.')
