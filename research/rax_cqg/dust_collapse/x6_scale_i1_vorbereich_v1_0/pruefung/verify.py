# SPDX-License-Identifier: Apache-2.0
"""Offline-Prüfung des Gesamtpakets. Python 3.12 ohne -O."""
import sys, subprocess
from hashlib import sha256
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
if not __debug__:raise RuntimeError("Bitte ohne -O starten.")
here=Path(__file__).resolve().parent
def sha(p):return sha256(p.read_bytes()).hexdigest()
def manifest():
    d={}
    for line in (here/'SHA256SUMS').read_text().splitlines():
        h,n=line.split('  ',1)
        assert n not in d and (here/n).resolve().is_relative_to(here)
        assert sha(here/n)==h,n
        d[n]=h
    assert d['old/SHA256SUMS']=='cb6f29082c313e096938ccb1a6f87a61102f63fa4004c1e4ef4baa1aad94f4cd'
    assert set(d)=={p.relative_to(here).as_posix() for p in here.rglob('*')
        if p.is_file() and p!=here/'SHA256SUMS' and not any(
            part.startswith('.') or part=='__pycache__' for part in p.relative_to(here).parts)}
    print('PASS SHA-256',len(d),'Dateien, unverändertes Verzeichnis aus #600.',flush=True)
def lauf(base,prog):
    text=subprocess.run([sys.executable,'-IBS',prog],cwd=base,check=True,stdout=subprocess.PIPE).stdout
    assert text.decode('utf-8').splitlines()==(base/'Lauf.txt').read_text(encoding='utf-8').splitlines()
    return text
if __name__=='__main__':
    manifest()
    with ThreadPoolExecutor(max_workers=2) as pool:
        alt=pool.submit(lauf,here/'old','verify.py')
        neu=pool.submit(lauf,here,'kontrolllauf.py')
        print(neu.result().decode('utf-8').strip(),flush=True)
        print('PASS Vollständiger Referenzlauf #600, SHA-256',sha256(alt.result()).hexdigest())
    print('PASS I1.4. Sechs Familien. Stationarität und Kanalgrenzen. P3 HOLD.')
