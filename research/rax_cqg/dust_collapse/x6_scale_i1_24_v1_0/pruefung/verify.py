# SPDX-License-Identifier: Apache-2.0
"""Offline-Prüfung mit Python 3.12 und Standardbibliothek."""
from pathlib import Path
import hashlib,subprocess,sys
if not __debug__:raise SystemExit("Ohne Optimierung starten")
root=Path(__file__).resolve().parent
n=24
def check():
    seen=set()
    for row in (root/'SHA256SUMS').read_text('utf8').splitlines():
        expected,key=row.split('  ',1)
        p=(root/key).resolve()
        assert key not in seen and p.is_relative_to(root) and p.is_file(),key
        assert hashlib.sha256(p.read_bytes()).hexdigest()==expected,key
        seen.add(key)
    assert seen=={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p!=root/'SHA256SUMS' and '__pycache__' not in p.parts and not p.name.startswith('.')}
    print('PASS SHA-256',len(seen),flush=True)
def run(path,log):
    output=subprocess.check_output([sys.executable,'-IBS',path.name],cwd=path.parent).decode('utf8').splitlines()
    assert output==(root/log).read_text('utf8').splitlines(),log
    print(*output,sep='\n',flush=True)
check()
if n>=26:run(root/'ref/ref/ref/genau.py','Polynom.txt')
if n==27:run(root/'a26/test.py','Code.txt')
run(root/f'a{n}/test.py','Lauf.txt')
print('PASS I1.'+str(n),'| interne Modellprüfung, P3 HOLD')
