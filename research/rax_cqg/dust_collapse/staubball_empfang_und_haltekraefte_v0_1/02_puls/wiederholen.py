"""Verify the complete package and replay exact and floating-point registers."""
from hashlib import sha256
import json
from math import isclose
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parent

def gleich(a,b):
    if isinstance(a,dict):
        assert set(a)==set(b)
        for k in a:
            gleich(a[k],b[k])
    elif isinstance(a,list):
        for x,y in zip(a,b,strict=True):
            gleich(x,y)
    elif isinstance(a,float):
        assert isclose(a,b,abs_tol=1e-16,rel_tol=1e-9)
    else:
        assert a==b

def check():
    if not __debug__:
        raise SystemExit("Python ohne -O ausführen")
    for name in ("SHA256SUMS","PLAN.sha256","ANSCHLUSSPLAN.sha256","VARIANTENPLAN.sha256"):
        for zeile in (ROOT/name).read_text().splitlines():
            h,pfad=zeile.split("  ",1)
            assert sha256((ROOT/pfad).read_bytes()).hexdigest()==h,pfad
    with TemporaryDirectory() as tmp:
        p=Path(tmp)
        env=dict(os.environ,OPENBLAS_NUM_THREADS="1")
        subprocess.run([sys.executable,"-B",str(ROOT/"versuch.py"),tmp],check=True,env=env)
        for name in ("Ergebnisse.json","Blinddaten_haupt.json","Blinddaten_leicht.json","Blinddaten_puls_aus.json"):
            gleich(json.loads((p/name).read_bytes()),json.loads((ROOT/name).read_bytes()))
        raw=subprocess.check_output([sys.executable,"-B",str(ROOT/"anschluss.py")],env=env)
        assert raw==(ROOT/"Anschluss-Ergebnisse.json").read_bytes()
        print("Pulsintervalle, unabhängige Trajektorien, Blindantworten und alle 374 Anschlussfälle bestätigt.")

if __name__=="__main__":
    check()
