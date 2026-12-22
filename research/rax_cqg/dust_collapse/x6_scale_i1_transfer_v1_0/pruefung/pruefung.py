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
    from hashlib import sha256
    for file,h0 in [('Festlegung.sha256','1fc2090d25ba1e99900e417cd61db53c8fa9e0dc3314de192d1745f8ac98bca3'),
                    ('Zusatzplan.sha256','65c134361d615b60380fafd430b4834b10a4ee4451a2b5c4e8d26a592080a77e')]:
        b=(ROOT/file).read_bytes()
        assert sha256(b).hexdigest()==h0
        for line in b.decode().splitlines():
            h,name=line.split('  ')
            assert sha256((ROOT/name).read_bytes()).hexdigest()==h
    print(lauf('prognose'),flush=True)
    with ThreadPoolExecutor(max_workers=min(4,os.cpu_count() or 1))as pool:
        for v in pool.map(lauf,['unveraendert','eindeutig','innen','drittes','sekante_d','vergleich17']):
            print(v,flush=True)
    print('PASS I1.7. Modelltest ohne Neukalibrierung. P3 HOLD.')
