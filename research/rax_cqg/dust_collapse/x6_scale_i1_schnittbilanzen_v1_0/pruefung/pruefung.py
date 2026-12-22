# SPDX-License-Identifier: Apache-2.0
"""Prüfung von I1.13 ohne das vollständige Referenzprotokoll."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys
if not __debug__:
    raise SystemExit('Ohne -O starten.')
def run(name):
    p=subprocess.run([sys.executable,'-IBS',name],cwd=Path(__file__).resolve().parent,stdout=subprocess.PIPE,check=True)
    return '--- '+name+'\n'+p.stdout.decode('utf-8').strip()
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=3) as pool:
        for s in pool.map(run,['lauf/probe.py','schluss/schluss.py','grenzen/grenzen.py','lauf/band.py','rang/rang.py']):
            print(s,flush=True)
    print('PASS | I1.13. Bedingte Bilanz, keine autonome Auswahl. P3 HOLD.')
