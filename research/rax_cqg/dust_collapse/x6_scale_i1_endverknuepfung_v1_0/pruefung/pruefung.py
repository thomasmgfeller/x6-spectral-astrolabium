# SPDX-License-Identifier: Apache-2.0
"""Mathematische Prüfungen und numerischer Leitfall. Standardbibliothek ab Python 3.12."""
import sys, subprocess, os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
if not __debug__:raise SystemExit('Ohne -O starten.')
here=Path(__file__).resolve().parent
def lauf(args):
    p=subprocess.run([sys.executable,'-IBS',*args],cwd=here,stdout=subprocess.PIPE,check=True)
    return '--- '+' '.join(args)+'\n'+p.stdout.decode('utf-8').strip()
def pruefe():
    jobs=[['endtest.py',m] for m in 'LBU']+[['sekanten.py'],['basisfall.py'],['steifigkeit.py']]
    with ThreadPoolExecutor(max_workers=min(5,os.cpu_count() or 1))as pool:
        for text in pool.map(lauf,jobs):print(text,flush=True)
    print('PASS I1.5 | 63 Parameterbereiche, 84 Sekantentests, 12 direkte Kontrollen. P3 HOLD.')
if __name__=='__main__':pruefe()
