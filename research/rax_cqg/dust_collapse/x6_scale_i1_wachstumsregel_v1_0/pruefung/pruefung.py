# SPDX-License-Identifier: Apache-2.0
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys,subprocess,os
if not __debug__:raise RuntimeError('Bitte ohne -O prüfen.')
ROOT=Path(__file__).resolve().parent
def lauf(f):
    p=subprocess.run([sys.executable,'-IBS',f+'.py'],cwd=ROOT,check=True,stdout=subprocess.PIPE)
    return '--- '+f+'.py\n'+p.stdout.decode('utf-8').strip()
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=min(4,os.cpu_count() or 1))as pool:
        for v in pool.map(lauf,['abschluss','geschwister','zertifikat','quellen','ruecklesen','uhren','kontrolllauf']):
            print(v,flush=True)
    print('PASS I1.6. Bedingte Wachstumsregel. P3 HOLD.')
