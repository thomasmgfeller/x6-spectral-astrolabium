"""Verify the package and reproduce all controls and registers without network access."""
from pathlib import Path
from hashlib import sha256
import os
import subprocess
import sys

root=Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Python ohne -O aufrufen.')
for row in (root/'SHA256SUMS').read_text().splitlines():
    digest,name=row.split(maxsplit=1)
    if sha256((root/name).read_bytes()).hexdigest()!=digest:
        raise SystemExit('Abweichende Datei '+name)
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
for script in ('eichen.py','auswerten.py','diagnose.py','richtung.py','folgetest.py','aufloesung.py'):
    subprocess.run([sys.executable,'-B',script],cwd=root,env=env,check=True)
print('Alle sechs Rechenschritte und alle Ergebnisregister reproduziert.')
