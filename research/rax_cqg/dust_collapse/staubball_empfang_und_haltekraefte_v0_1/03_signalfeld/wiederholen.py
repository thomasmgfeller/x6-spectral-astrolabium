from hashlib import sha256
import json
from math import isclose
import os
from pathlib import Path
import subprocess,sys
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parent

def gleich(a,b):
    if isinstance(a,dict):
        assert set(a)==set(b)
        for k in a:
            gleich(a[k],b[k])
    elif isinstance(a,list):
        for u,v in zip(a,b,strict=True):
            gleich(u,v)
    elif isinstance(a,float):
        assert isclose(a,b,abs_tol=1.e-16,rel_tol=1.e-9)
    else:
        assert a==b

def pruefen():
    assert __debug__,"Python ohne -O ausführen"
    for name in ("SHA256SUMS","PLAN.sha256","SONDENPLAN.sha256"):
        for line in (ROOT/name).read_text().splitlines():
            h,p=line.split("  ",1)
            assert sha256((ROOT/p).read_bytes()).hexdigest()==h,p
    with TemporaryDirectory() as tmp:
        ziel=Path(tmp)
        env=dict(os.environ,OPENBLAS_NUM_THREADS="1")
        for script in ("versuch.py","sonde.py"):
            subprocess.run([sys.executable,"-B",str(ROOT/script),str(ziel)],env=env,check=True)
        for name in ("Ergebnisse.json","Blinddaten.json","Sonden-Ergebnisse.json","Sonden-Blinddaten.json"):
            gleich(json.loads((ROOT/name).read_bytes()),json.loads((ziel/name).read_bytes()))
    print("60 Senderläufe, 40 exakte Feldantwortzeilen, 240 verdeckte Uhrmeldungen und 80 Polaritätsproben bestätigt.")

if __name__=="__main__":
    pruefen()
