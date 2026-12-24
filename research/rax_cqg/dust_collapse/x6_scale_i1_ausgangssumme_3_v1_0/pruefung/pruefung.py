# SPDX-License-Identifier: Apache-2.0
"""Neue Beweise isoliert ausführen."""
import sys,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
if not __debug__: raise SystemExit("Ohne Optimierung ausführen.")
ROOT=Path(__file__).resolve().parent
PROGRAMME=('bilanz.py','anteil20/anteil.py','versatz.py','schranke20/sekante.py','lokal20/fest.py')
def lauf(name):
    return subprocess.check_output([sys.executable,'-IBS',name],cwd=ROOT).decode('utf-8')
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=3)as pool:
        for name,aus in zip(PROGRAMME,pool.map(lauf,PROGRAMME),strict=True):
            print('---',name,flush=True)
            print(aus,end='',flush=True)
    print('PASS I1.20 | Feste Hilfsuhren, Ausgangssumme und Informationsgrenze. P3 HOLD.')
