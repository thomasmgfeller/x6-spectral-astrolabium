# SPDX-License-Identifier: Apache-2.0
"""Prüft das entpackte Paket ohne Schreibzugriff und ohne externe Pakete."""
from pathlib import Path
import argparse,hashlib,sys,subprocess
from concurrent.futures import ThreadPoolExecutor
H=Path(__file__).resolve().parent
def check():
    files={}
    for line in (H/'SHA256SUMS').read_text().splitlines():
        sha,f=line.split('  ',1)
        assert not Path(f).is_absolute()and '..' not in Path(f).parts and f not in files
        files[f]=sha
    assert set(files)=={f.relative_to(H).as_posix() for f in H.rglob('*')if f.is_file()and f!=H/'SHA256SUMS'and '__pycache__'not in f.parts}
    for f,v in files.items():assert hashlib.sha256((H/f).read_bytes()).hexdigest()==v,f
    print('PASS SHA-256',len(files),flush=True)
def call(f,*args):
    subprocess.run([sys.executable,'-I','-B','-S',str(H/f),*args],cwd=H,check=True)
def main():
    if not __debug__:raise SystemExit("Assertions erforderlich.")
    pa=argparse.ArgumentParser()
    pa.add_argument('--jobs',type=int,choices=range(1,9),default=4)
    options=pa.add_mutually_exclusive_group()
    options.add_argument('--hash-only',action='store_true')
    options.add_argument('--with-base',action='store_true')
    a=pa.parse_args()
    check()
    if a.hash_only:return
    if a.with_base:call('vorstudie/verify.py','--with-base','--jobs',str(a.jobs))
    else:call('vorstudie/verify.py','--hash-only')
    files=['grenzen.py','anpassung.py','versuch.py','transfer.py','grenztest.py']
    def execute(f):
        return subprocess.run([sys.executable,'-I','-B','-S',str(H/f)],cwd=H,
            stdout=subprocess.PIPE,check=True,text=True).stdout
    with ThreadPoolExecutor(max_workers=a.jobs) as pool:
        for log in pool.map(execute,files):print(log,end='',flush=True)
    for key in ('Eichung','Prognose','Aufloesung'):
        inp=(H/'daten'/(key+'.json')).read_bytes()
        res=subprocess.run([sys.executable,'-I','-B','-S',str(H/'auslesen.py')],input=inp,
            stdout=subprocess.PIPE,cwd=H,check=True)
        import json
        full=json.loads((H/'daten/Ergebnis.json').read_bytes())
        expected={k:full[k] for k in ['Eichung','Test','Vergleich'][:len(json.loads(inp))-1]}
        assert json.loads(res.stdout)==expected
    call('aussagen.py')
    print('PASS interne Reproduktion · X6-Federauslöser · P3 HOLD')
if __name__=='__main__':main()
