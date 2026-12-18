# SPDX-License-Identifier: Apache-2.0
"""Prüft das entpackte Paket ohne Änderungen am Paket und ohne externe Pakete."""
from pathlib import Path
import argparse,hashlib,sys,subprocess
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
    run_core(a.jobs)
    call("bericht.py")
    print("PASS Randzustand und Reichweite · P3 bleibt offen")
def run_core(jobs):
    from concurrent.futures import ThreadPoolExecutor
    tasks=[('rechnung.py',p) for p in ('Anker','Quelle','Start','Transfer','X','Beweis')]
    tasks.extend([('horizont.py',),('ohnequelle.py',)])
    def go(args):
        return subprocess.run([sys.executable,'-IBS',*args],cwd=H,check=True,stdout=subprocess.PIPE).stdout
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        for result in pool.map(go,tasks):
            print(result.decode('utf-8'),end='',flush=True)
if __name__=='__main__':main()
