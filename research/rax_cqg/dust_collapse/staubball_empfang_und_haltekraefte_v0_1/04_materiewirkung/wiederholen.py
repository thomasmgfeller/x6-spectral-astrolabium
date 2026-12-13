"""Offline verification of the frozen archives and three new exact registers."""
from hashlib import sha256
import os
from pathlib import Path
import subprocess,sys
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parent

def main():
    if not __debug__:
        raise SystemExit("Python ohne -O starten")
    for manifest in ("SHA256SUMS","PLAN.sha256","WACHSTUMSPLAN.sha256","EICHPLAN.sha256"):
        for line in (ROOT/manifest).read_text().splitlines():
            h,name=line.split("  ",1)
            if sha256((ROOT/name).read_bytes()).hexdigest()!=h:
                raise ValueError("Prüfsummenabweichung bei "+name)
    env=dict(os.environ,OPENBLAS_NUM_THREADS="1",PYTHONDONTWRITEBYTECODE="1")
    with TemporaryDirectory() as tmp:
        for script,name in (("pruefen.py","Ergebnisse.json"),("geburt.py","Geburtsregister.json"),("eichung.py","Eichregister.json")):
            dest=Path(tmp)/name
            subprocess.run([sys.executable,"-B",str(ROOT/script),"--ausgabe",str(dest)],check=True,env=env)
            if dest.read_bytes()!=(ROOT/name).read_bytes():
                raise ValueError("Registerabweichung bei "+name)
    print("Quellarchive und drei neue exakte Ergebnisregister vollständig reproduziert.")

if __name__=="__main__":
    main()
