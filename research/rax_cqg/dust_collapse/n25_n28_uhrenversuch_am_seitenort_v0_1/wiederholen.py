"""Offline-Einstieg: Dateiintegrität prüfen und die Rechnung wiederholen."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

ordner = Path(__file__).resolve().parent
for zeile in (ordner / "SHA256SUMS").read_text().splitlines():
    soll, name = zeile.split("  ", 1)
    if sha256((ordner / name).read_bytes()).hexdigest() != soll:
        raise SystemExit("Abweichende Datei: " + name)
rechnung = subprocess.check_output([sys.executable, "-B", str(ordner / "versuch.py")], cwd=ordner)
if rechnung != (ordner / "Ergebnisse.json").read_bytes():
    raise SystemExit("Das Ergebnisregister weicht ab.")
print("Prüfsummen bestätigt. Alle 30 Modellfälle bytegenau reproduziert.")
