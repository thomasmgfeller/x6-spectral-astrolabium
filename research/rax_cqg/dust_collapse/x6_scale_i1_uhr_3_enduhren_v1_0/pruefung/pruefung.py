# SPDX-License-Identifier: Apache-2.0
"""Neue Beweise isoliert ausführen."""
import sys,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
if not __debug__: raise SystemExit("Ohne Optimierung ausführen.")
ROOT=Path(__file__).resolve().parent
PROGRAMME=('kontrolle.py','grenze19/zeiten.py','original.py','lokal19/lokal.py','lokal19/transfer.py','tausch.py')
def lauf(name):
    return subprocess.check_output([sys.executable,'-IBS',name],cwd=ROOT).decode('utf-8')
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=3)as pool:
        for name,aus in zip(PROGRAMME,pool.map(lauf,PROGRAMME),strict=True):
            print('---',name,flush=True)
            print(aus,end='',flush=True)
    print('PASS I1.19 | Lokale Zusatzregel in Teilbereich L, Grenzen und Gegenbeispiele. P3 HOLD.')
