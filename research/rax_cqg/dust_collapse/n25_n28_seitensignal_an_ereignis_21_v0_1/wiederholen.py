"""Verify every distributed file and rerun the two independent entry points."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from fractions import Fraction as F
from auslese import read_packet,ERROR

root=Path(__file__).resolve().parent
for line in (root/"SHA256SUMS").read_text().splitlines():
    expected,filename=line.split("  ",1)
    if sha256((root/filename).read_bytes()).hexdigest()!=expected:
        raise SystemExit("Abweichende Prüfsumme für "+filename)
raw=subprocess.check_output([sys.executable,"-B",str(root/'seitentest.py')],cwd=root)
if raw!=(root/'Ergebnisse.json').read_bytes():
    raise SystemExit("Das Rechenregister weicht ab.")
packet=json.loads((root/'Messmeldung.json').read_bytes())
if read_packet(packet)!=["unter_Schwelle","detektiert"] or read_packet({"Summe":packet["Summe"]}) is not None:
    raise SystemExit("Abweichende Geräteauslese.")
observations=json.loads(raw)['Faelle']['N25_light_20']['Wirkungsantwort']['Strom_aus_zwei_Wirkungen']
if max(abs(F(value)-F(packet['Summe'])) for value in observations)>ERROR or F(packet['Differenz'])!=-F(packet['Summe']):
    raise SystemExit("Messmeldung ausserhalb der erlaubten Fehlerhülle.")
print("Zehn Präparationen und zwanzig Anregungsendpunkte reproduziert. Ergebnisregister bytegleich. Messmeldung gelesen.")
