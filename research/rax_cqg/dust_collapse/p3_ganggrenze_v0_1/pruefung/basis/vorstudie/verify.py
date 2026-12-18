# SPDX-License-Identifier: Apache-2.0
"""Vollständigkeit, Herkunft und Rechenprüfung. Kein Netz, keine Änderungen."""
from pathlib import Path
import hashlib,sys,subprocess,argparse
R=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def files(d):
    return {f.relative_to(d).as_posix()for f in d.rglob('*') if f.is_file()and '__pycache__'not in f.parts}
def manifest(d):
    m={}
    for line in (d/'SHA256SUMS').read_text().splitlines():
        k,name=line.split('  ',1)
        assert name not in m and '..' not in Path(name).parts and not Path(name).is_absolute()
        m[name]=k
    return m
def integrity():
    m=manifest(R)
    assert set(m)==files(R)-{'SHA256SUMS'}
    for n,k in m.items():assert digest(R/n)==k,n
    print('PASS SHA-256',len(m),'Dateien',flush=True)
def source():
    d=R/'basis'
    assert digest(d/'SHA256SUMS')=='1aba20d813503d9c101bea774cf5215d70b80f49dd1b686a1d5e0aa90415a564'
    orig=manifest(d)
    assert len(orig)==655 and len(files(d))==102
    for n in files(d)-{'SHA256SUMS'}:assert digest(d/n)==orig[n],n
    assert digest(R/'intervall.py')==digest(next(d.rglob('intervall.py')))
    print('PASS #563, 102 unveränderte Quelldateien einschliesslich Verzeichnis',flush=True)
def call(name,*args):
    subprocess.run([sys.executable,'-I','-B','-S',name+'.py',*args],cwd=R,check=True)
def run(jobs):
    source()
    for name in ('reihen','anschluss'):call(name,'--jobs',str(jobs))
    call('kontrolle');call('bilanz')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions müssen aktiv sein.')
    p=argparse.ArgumentParser()
    p.add_argument('--hash-only',action='store_true')
    p.add_argument('--jobs',type=int,choices=range(1,9),default=4)
    opt=p.parse_args()
    integrity()
    if opt.hash_only:source()
    else:
        run(opt.jobs)
        call('bericht')
        print('PASS Radbilanz und Zeigergrenze. P3 bleibt offen.')
