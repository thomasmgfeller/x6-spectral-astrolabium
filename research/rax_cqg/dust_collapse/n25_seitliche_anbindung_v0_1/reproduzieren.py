"""Rebuild all reported numerical evidence and compare with the shipped files."""
import hashlib
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
for line in (root/'SHA256SUMS').read_text().splitlines():
    expected, name = line.split('  ',1)
    if hashlib.sha256((root/name).read_bytes()).hexdigest() != expected:
        raise SystemExit('Prüfsumme weicht ab: '+name)
cmd = [sys.executable,'-B',str(root/'pruefen.py')]
subprocess.run(cmd,check=True)
for denominator in (8192,1024,128,32):
    result = subprocess.check_output(cmd+['--zusatzradius','1/'+str(denominator)])
    if result != (root/f'zusatz_{denominator}.json').read_bytes():
        raise SystemExit('Zusatzregister weicht ab: 1/'+str(denominator))
subprocess.run([sys.executable,'-B',str(root/'nachpruefung.py')],check=True)
print('PASS · alle vier Zusatzregister und alle Referenzdateien reproduziert')
