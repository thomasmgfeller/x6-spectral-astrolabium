# SPDX-License-Identifier: Apache-2.0
"""Offline-Reproduktion. Python 3.12.16, Standardbibliothek."""
import sys,hashlib,argparse,subprocess
from multiprocessing import Pool
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def check():
    if not __debug__:raise SystemExit("Keine Optimierung verwenden")
    seen=set()
    for ln in (ROOT/'SHA256SUMS').read_text().splitlines():
        h,f=ln.split('  ',1)
        assert not Path(f).is_absolute() and '..' not in Path(f).parts and f not in seen
        assert hashlib.sha256((ROOT/f).read_bytes()).hexdigest()==h, f
        seen.add(f)
    assert seen=={str(p.relative_to(ROOT).as_posix())for p in ROOT.rglob('*') if p.is_file() and p!=ROOT/'SHA256SUMS' and '__pycache__' not in p.parts}
    print(f"SHA-256 PASS · {len(seen)} Dateien",flush=True)
def call(f,*args):
    subprocess.run([sys.executable,'-I','-B','-S',str(ROOT/f),*args],cwd=ROOT,check=True)
def compare(f,s):
    assert (ROOT/f).read_bytes()==s.encode('utf-8'),f
    print(f,'bytegleich',flush=True)
def main():
    a=argparse.ArgumentParser()
    a.add_argument('--jobs',default=3,type=int,choices=range(1,9))
    a.add_argument('--full',action='store_true',help='auch sämtliche Versuche aus #541 neu rechnen')
    a.add_argument('--hash-only',action='store_true')
    opts=a.parse_args()
    check()
    if opts.hash_only:return
    if opts.full:call('old/verify.py','--jobs',str(opts.jobs))
    else:call('old/verify.py','--hash-only')
    call('pair/construct.py');call('pair/certify.py');call('caltest/eichung.py')
    sys.path.insert(0,str(ROOT))
    import cells,fixed,audit
    with Pool(opts.jobs) as pool:
        compare('fixed.json',cells.raw(fixed.run(pool)))
        for f,s in cells.run(pool).items():compare(f,s)
        compare('audit.json',audit.run(pool))
    print('PASS · 39 Geschichten · 47 Messmeldungen · 66 Boxen · 262 Richtungen · P3 HOLD')
if __name__=='__main__':main()
