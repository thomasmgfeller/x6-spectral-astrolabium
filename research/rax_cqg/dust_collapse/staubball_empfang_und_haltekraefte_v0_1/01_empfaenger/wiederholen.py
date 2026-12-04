"""Repeat the exact receiver calculation and both Poisson controls plus diagnostic."""
import csv
from hashlib import sha256
import json
from math import isclose
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parent


def vergleichen(a,b):
    if isinstance(a,dict):
        assert set(a)==set(b)
        for k in a:
            vergleichen(a[k],b[k])
    elif isinstance(a,list):
        for va,vb in zip(a,b,strict=True):
            vergleichen(va,vb)
    elif isinstance(a,float):
        assert isclose(a,b,rel_tol=1.e-9,abs_tol=1.e-9), (a,b)
    else:
        assert a==b


def pruefen():
    assert __debug__, "Ohne -O starten"
    for liste in ("SHA256SUMS","PLAN.sha256","KONTROLLPLAN.sha256","DIAGNOSEPLAN.sha256"):
        for zeile in (ROOT/liste).read_text().splitlines():
            h,name=zeile.split("  ",1)
            assert sha256((ROOT/name).read_bytes()).hexdigest()==h,name
    env=dict(os.environ, OPENBLAS_NUM_THREADS="1")
    with TemporaryDirectory() as tmp:
        ziel=Path(tmp)
        neu=subprocess.check_output([sys.executable,"-B",str(ROOT/"empfaenger.py")],env=env)
        assert neu==(ROOT/"Empfaenger-Ergebnisse.json").read_bytes()
        for skript,gruppe in [("poisson_uhr","Poisson"),("poisson_kontrolle","Kontrolle"),("poisson_diagnose","Diagnose")]:
            subprocess.run([sys.executable,"-B",str(ROOT/(skript+".py")),str(ziel)],check=True,env=env)
            name=gruppe+"-Ergebnisse.json"
            vergleichen(json.loads((ROOT/name).read_bytes()),json.loads((ziel/name).read_bytes()))
            name=gruppe+"-Einzellaeufe.csv"
            with (ROOT/name).open() as f1,(ziel/name).open() as f2:
                r1,r2=csv.reader(f1),csv.reader(f2)
                assert next(r1)==next(r2)
                for zeile1,zeile2 in zip(r1,r2,strict=True):
                    for x,y in zip(zeile1,zeile2,strict=True):
                        assert isclose(float(x),float(y),rel_tol=1.e-9,abs_tol=1.e-9)
    print("Archiv und Empfänger bytegenau bestätigt. Alle Poisson-Einzelwerte und Register reproduziert.")


if __name__=="__main__":
    pruefen()
