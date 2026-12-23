# SPDX-License-Identifier: Apache-2.0
"""I1.15. Ausführung in getrennten Prozessen, geordnete Ausgabe."""
import sys,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
if not __debug__:raise SystemExit('Ohne -O starten.')
ROOT=Path(__file__).resolve().parent
def run(name):
    r=subprocess.check_output([sys.executable,'-IBS',name],cwd=ROOT)
    return '--- '+name+'\n'+r.decode('utf-8').strip()
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=3) as pool:
        for text in pool.map(run,['monoton.py','positiv.py','zweifrei.py','informationsgrenze.py']):
            print(text,flush=True)
    print('PASS I1.15 | Gewichte bei 16 und 19 mit fester Paarregel. Lokale Unterbestimmung. P3 HOLD.')
