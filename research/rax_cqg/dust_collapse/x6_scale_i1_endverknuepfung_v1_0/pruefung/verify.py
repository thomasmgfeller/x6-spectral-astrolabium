# SPDX-License-Identifier: Apache-2.0
"""Integrität und vollständige Offline-Reproduktion, einschliesslich I1.4."""
import sys, subprocess
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
if not __debug__:raise SystemExit('Ohne -O starten.')
here=Path(__file__).resolve().parent
def manifest():
    hashes={}
    for line in (here/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        h,p=line.split('  ',1)
        assert p not in hashes and (here/p).resolve().is_relative_to(here)
        assert sha256((here/p).read_bytes()).hexdigest()==h,p
        hashes[p]=h
    assert hashes['ref/SHA256SUMS']=='1ae329376200ed23739adf035f260e1fa885f6aa04072785ff30f26469b25083'
    assert set(hashes)=={p.relative_to(here).as_posix() for p in here.rglob('*') if
        p.is_file() and p!=here/'SHA256SUMS' and not any(part.startswith('.') or
        part=='__pycache__' for part in p.relative_to(here).parts)}
    print('PASS SHA-256',len(hashes),'Dateien.',flush=True)
def lauf(base,prog):
    p=subprocess.run([sys.executable,'-IBS',prog],cwd=base,stdout=subprocess.PIPE,check=True)
    actual=p.stdout.decode('utf-8').splitlines()
    expected=(base/'Lauf.txt').read_text(encoding='utf-8').splitlines()
    if base==here/'ref':
        # I1.4 speichert den Mathematiklauf ohne die drei Zeilen des äusseren Prüfers.
        old_log=(base/'old'/'Lauf.txt').read_bytes()
        expected=['PASS SHA-256 90 Dateien, unverändertes Verzeichnis aus #600.',*expected,
            'PASS Vollständiger Referenzlauf #600, SHA-256 '+sha256(old_log).hexdigest(),
            'PASS I1.4. Sechs Familien. Stationarität und Kanalgrenzen. P3 HOLD.']
    assert actual==expected,prog
    return actual
if __name__=='__main__':
    manifest()
    with ThreadPoolExecutor(max_workers=2) as pool:
        ref=pool.submit(lauf,here/'ref','verify.py')
        main=pool.submit(lauf,here,'pruefung.py')
        print('\n'.join(main.result()),flush=True)
        print('Referenz #601',ref.result()[-1])
    print('PASS I1.5. Alle Protokolle bestätigt. P3 HOLD.')
