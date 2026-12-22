# SPDX-License-Identifier: Apache-2.0
"""Schnittbilanzen. Ganzes Archiv prüfen und beide Protokolle neu erzeugen und vergleichen."""
import sys,subprocess
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
if not __debug__:raise SystemExit('Ohne -O ausführen.')
ROOT=Path(__file__).resolve().parent
def manifest():
    hashes={}
    for line in (ROOT/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        h,f=line.split('  ',1)
        assert f not in hashes and (ROOT/f).resolve().is_relative_to(ROOT)
        assert sha256((ROOT/f).read_bytes()).hexdigest()==h,f
        hashes[f]=h
    assert hashes['ref/SHA256SUMS']=='7b671e2a757105ba2330331e5ed3efea319a82f0a80df9cea9274ee5505b56bf'
    assert set(hashes)=={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')if p.is_file()
        and p!=ROOT/'SHA256SUMS' and not any(part.startswith('.') or part=='__pycache__' for part in p.relative_to(ROOT).parts)}
    print('PASS SHA-256',len(hashes),'Dateien.',flush=True)
def lauf(ordner,programm,protokoll):
    r=subprocess.run([sys.executable,'-IBS',programm],cwd=ordner,check=True,stdout=subprocess.PIPE)
    lines=r.stdout.decode('utf-8').splitlines()
    assert lines==(ROOT/protokoll).read_text(encoding='utf-8').splitlines(),protokoll
    return lines
if __name__=='__main__':
    manifest()
    with ThreadPoolExecutor(max_workers=2)as pool:
        ref=pool.submit(lauf,ROOT/'ref','verify.py','Referenzlauf.txt')
        neu=pool.submit(lauf,ROOT,'pruefung.py','Lauf.txt')
        print('\n'.join(neu.result()),flush=True)
        print('Referenz #609',ref.result()[-1])
    print('PASS Schnittbilanzen. Beide Protokolle bestätigt. P3 HOLD.')
