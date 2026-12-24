# SPDX-License-Identifier: Apache-2.0
"""Nachrechnung von X6-SCALE I1.20 mit reinem Python 3.12."""
import sys,hashlib,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
if not __debug__:raise SystemExit("Ohne Optimierung ausführen.")
ROOT=Path(__file__).resolve().parent
def check():
    files={}
    for line in (ROOT/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        h,k=line.split('  ',1)
        p=(ROOT/k).resolve()
        assert p.is_relative_to(ROOT) and k not in files and p.is_file(),k
        assert hashlib.sha256(p.read_bytes()).hexdigest()==h,k
        files[k]=h
    assert files['ref/SHA256SUMS']=='40480b749056e43bf58f3f645e402b5032683159cae5a11094b43c31a8f17209'
    assert set(files)=={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
          if p.is_file() and p!=ROOT/'SHA256SUMS' and not any(v.startswith('.') or v=='__pycache__' for v in p.relative_to(ROOT).parts)}
    print('PASS | SHA-256',len(files),'Dateien',flush=True)
def replay(base,name,log):
    raw=subprocess.check_output([sys.executable,'-IBS',name],cwd=base)
    lines=raw.decode('utf-8').splitlines()
    assert lines==(ROOT/log).read_text(encoding='utf-8').splitlines(),log
    return lines[-1]
if __name__=='__main__':
    if sys.argv[1:] not in ([],['--kurz']):raise SystemExit('verify.py [--kurz]')
    check()
    with ThreadPoolExecutor(max_workers=2) as pool:
        neu=pool.submit(replay,ROOT,'pruefung.py','Lauf.txt')
        if len(sys.argv)==1:alt=pool.submit(replay,ROOT/'ref','verify.py','Referenzlauf.txt')
        print(neu.result(),flush=True)
        if len(sys.argv)==1:print('Referenz:',alt.result(),flush=True)
        else:print('Kurzlauf ohne Neuberechnung der früheren Studien.')
    print('PASS | I1.20 abgeschlossen. P3 HOLD.')
