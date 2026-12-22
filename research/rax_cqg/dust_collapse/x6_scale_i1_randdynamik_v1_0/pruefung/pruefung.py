# SPDX-License-Identifier: Apache-2.0
"""Getrennte Prüfläufe, feste Reihenfolge."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess,sys
if not __debug__:raise SystemExit('Ohne -O starten.')
ROOT=Path(__file__).resolve().parent
def lauf(name):
    p=subprocess.run([sys.executable,'-IBS',name+'.py'],cwd=ROOT,check=True,stdout=subprocess.PIPE)
    return '--- '+name+'.py\n'+p.stdout.decode('utf8').strip()
if __name__=='__main__':
    with ThreadPoolExecutor(3) as pool:
        for v in pool.map(lauf,('orte/schalterorte','antwortkanal','vier','teiler','leser/leser','mass/endmass')):
            print(v,flush=True)
    print('PASS I1.11. Erhaltung im erweiterten Modell. Aus S1 allein nicht erzwungen. P3 HOLD.')
