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
def call(name,*args):
    subprocess.run([sys.executable,'-I','-B','-S',name+'.py',*args],cwd=R,check=True)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions müssen aktiv sein.')
    p=argparse.ArgumentParser()
    p.add_argument('--hash-only',action='store_true')
    p.add_argument('--jobs',type=int,choices=range(1,9),default=4)
    opt=p.parse_args()
    integrity()
    assert digest(R/'vorstudie/SHA256SUMS')=='1d2c77b5a2ea3a3a3dcd5b4272a12cca612e9185a3264849712f1f4c66a345bf'
    assert len(files(R/'vorstudie'))==134
    call('vorstudie/verify','--hash-only')
    if not opt.hash_only:
        for module in ('winkeltest','wechsel'):call(module,'--jobs',str(opt.jobs))
        call('pruefung')
        call('bericht')
        print('PASS Winkelregel und Radwechsel. Modellvergleich, P3 bleibt offen.')
