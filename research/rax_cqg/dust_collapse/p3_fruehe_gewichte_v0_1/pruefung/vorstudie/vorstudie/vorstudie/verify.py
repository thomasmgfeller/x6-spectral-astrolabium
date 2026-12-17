# SPDX-License-Identifier: Apache-2.0
"""Lokale Reproduktion unter CPython 3.12, Standardbibliothek."""
from pathlib import Path
import hashlib,sys,subprocess,argparse
from multiprocessing import Pool
HERE=Path(__file__).resolve().parent
def check():
    files={}
    for line in (HERE/'SHA256SUMS').read_text().splitlines():
        h,f=line.split('  ',1)
        assert not Path(f).is_absolute() and '..' not in Path(f).parts and f not in files
        files[f]=h
    assert set(files)=={f.relative_to(HERE).as_posix()for f in HERE.rglob('*')if f.is_file()and f!=HERE/'SHA256SUMS' and '__pycache__'not in f.parts}
    for f,h in files.items():
        assert hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h,f
    print('PASS SHA-256',len(files),flush=True)
def call(f,*args):
    p=subprocess.run([sys.executable,'-I','-B','-S',str(HERE/f),*args],cwd=HERE,text=True,stdout=subprocess.PIPE)
    if p.returncode:print(p.stdout);p.check_returncode()
    print(p.stdout.strip().splitlines()[-1],flush=True)
def equal(name,txt):
    assert (HERE/'t3'/name).read_bytes()==txt.encode('utf8'),name
    print(name,'bytegleich',flush=True)
def main():
    if not __debug__:raise SystemExit('Python-Optimierung deaktivieren.')
    ap=argparse.ArgumentParser()
    ap.add_argument('--jobs',type=int,choices=range(1,9),default=4)
    ap.add_argument('--hash-only',action='store_true')
    ap.add_argument('--with-base',action='store_true')
    o=ap.parse_args()
    check()
    if o.hash_only:return
    if o.with_base:call('basis/verify.py','--full','--jobs',str(o.jobs))
    else:call('basis/verify.py','--hash-only')
    for f in ('t3hold/grenze.py','t3pair/t3.py','t3pair/tight.py','t3pair/edge.py','t3pair/review.py'):
        call(f)
    sys.path.insert(0,str(HERE/'t3'))
    import path,interval,clocks
    with Pool(o.jobs) as pool:
        equal('antwort.json',path.raw(path.run(pool)))
        equal('vergleich.json',path.raw(clocks.run()))
        equal('messungen.json',path.raw(interval.generate()))
        out=interval.run(pool)
        equal('intervalle.json',path.raw(out))
        print('Entscheidungen', {i:sum(v.values())for i,v in out['totals'].items()})
    print('PASS 51 Geschichten · 102 Lastpfade · 204 Endpunkte · P3 HOLD')
if __name__=='__main__':main()
