# SPDX-License-Identifier: Apache-2.0
"""Nachrechnung der Schnitte und Gegenbeispiele ohne das vollständige Referenzprotokoll."""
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
        for s in pool.map(run,['schnitt.py','rand/rand.py','bilanz/bilanz.py','impuls/impuls.py']):
            print(s,flush=True)
    print('PASS | Schnittbilanzen. Keine Identifikation mit Energie. P3 HOLD.')
