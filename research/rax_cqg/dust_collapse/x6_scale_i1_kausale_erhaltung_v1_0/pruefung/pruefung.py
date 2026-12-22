# SPDX-License-Identifier: Apache-2.0
"""I1.10. Getrennte Kontrollläufe in fester Ausgabereihenfolge."""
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
        for v in pool.map(lauf,('antwort','versuch','grund','zeugen','uhr','fluss')):
            print(v,flush=True)
    print('PASS I1.10. Erhaltung bei später Wahl und fester Einzelreferenz. Stationarität allein mehrdeutig. P3 HOLD.')
