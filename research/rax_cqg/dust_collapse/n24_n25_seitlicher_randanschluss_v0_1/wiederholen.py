"""Verify the package and recompute the three archived registers without writing changes."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
for line in (ROOT/"SHA256SUMS").read_text().splitlines():
    expected,name=line.split("  ",1)
    if sha256((ROOT/name).read_bytes()).hexdigest()!=expected:
        raise SystemExit(f"Abweichende Prüfsumme für {name}")
for script,register in [("ordnungspruefung.py","Ordnungsregister.json"),
                        ("pruefen.py","Fallregister.json"),("feldnullstellen.py","Nullstellen.json")]:
    result=subprocess.check_output([sys.executable,"-B",script],cwd=ROOT)
    if result!=(ROOT/register).read_bytes():
        raise SystemExit(f"Abweichendes Ergebnis für {register}")
    print(f"{register} bytegleich.")
