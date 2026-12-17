# SPDX-License-Identifier: Apache-2.0
"""Lokale Reproduktion unter CPython 3.12, Standardbibliothek."""
from pathlib import Path
import hashlib,sys,subprocess,argparse,json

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
def main():
    if not __debug__:raise SystemExit("Assertions erforderlich.")
    ap=argparse.ArgumentParser()
    ap.add_argument('--jobs',type=int,choices=range(1,9),default=4)
    ap.add_argument('--hash-only',action='store_true')
    ap.add_argument('--with-base',action='store_true')
    o=ap.parse_args()
    check()
    if o.hash_only:return
    if o.with_base:call('vorstudie/verify.py','--jobs',str(o.jobs))
    else:call('vorstudie/verify.py','--hash-only')
    call('varianten.py',str(o.jobs))
    call('ergaenzung.py',str(o.jobs))
    call('vergleich.py')
    call('kandidat.py',str(o.jobs))
    call('phasen.py',str(o.jobs))
    examples()
    print("PASS Gesamtprüfung · 13 104 Gleichgewichte · 5 Einzelabfragen · 12 Negativtests · P3 HOLD")
def examples():
    for name in ('Basis','A','B','C','Kandidat'):
        src=(HERE/'beispiele'/(name+'.json')).read_bytes()
        proc=[sys.executable,'-I','-B','-S',str(HERE/'leser/zeiten.py')]
        result=json.loads(subprocess.check_output(proc,input=src))
        assert result==json.loads((HERE/'beispiele'/(name+'_Ausgabe.json')).read_text())
    for field in ('n','kappa','gewichte','kraefte','kennung','8','9','10','21','23','T','feder'):
        y=json.loads(src)
        if field=='feder':y[field]=[0,1]
        else:(y['zeiten']if field in ('8','9','10','21','23','T')else y)[field]='0'
        result=subprocess.run(proc,input=json.dumps(y).encode(),capture_output=True)
        assert result.returncode and b'ValueError' in result.stderr
if __name__=='__main__':main()
