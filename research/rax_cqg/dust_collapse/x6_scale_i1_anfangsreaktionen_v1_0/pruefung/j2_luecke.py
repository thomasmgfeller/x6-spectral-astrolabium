# SPDX-License-Identifier: Apache-2.0
"""Abstand der dritten Anfangsreaktion bei gleichem q, J0 und J1.

python3 -IBS j2_luecke.py
    Folgerung aus der unveränderten Grenzen.csv neben diesem Programm.
python3 -IBS j2_luecke.py --voll nachweis autonomie6
    Zusätzlich die Originalzertifikate mit dem zweiten Kontrollweg prüfen.
    Unter research/rax_cqg/dust_collapse/ stammen die ersten vier Dateien aus
    p3_anfangsreaktionen_v0_1/pruefung/, die zwei Programme aus
    p3_autonomie_6_v0_1/pruefung/. Der analytische Beweis steht im ersten
    Verzeichnis in Nachweis.md, §§ 1 bis 5. Alle Aussagen setzen voraus,
    dass beide Ordnungen zulässige stationäre Lösungen besitzen.
"""
import argparse, csv, hashlib, io, subprocess, sys
from fractions import Fraction as Q
from pathlib import Path

if not __debug__:
    raise RuntimeError('Ohne Optimierung starten.')
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument('--voll', type=Path, nargs=2, metavar=('NACHWEIS', 'AUTONOMIE6'))
args = cli.parse_args()
dateien = {
    'Grenzen.csv': '81fa9a80ffa2016bf9a49b74e3791f8a8c9fffe387cd1237c1cb49f66497e4d7',
    'Modell.json': '785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3',
    'Zertifikate.json': '3db94800f4db7176ad4349fab336831e2a3601f6183eaeb8a0509d888075a44c',
    'Bilanz.json': '40c705e81be3295639cc5a721e0af1a48ddde8010d2b783b2a4c9ed96de3e602',
    'kontrolle.py': 'fb0dc54b9218dca4bcb94adb160128f9773a5a4ae32f822e6eb96de3aa8d4dbe',
    'zeiten.py': 'f62eabbdeac922077c6766c418479b9d51c46be4642dd4265fae25d1bb73a2e7',
}
def lade(p):
    data = p.read_bytes()
    assert hashlib.sha256(data).hexdigest() == dateien[p.name], p
    return data

if args.voll:
    original, test = args.voll
    for name in dateien:
        lade((test if name.endswith('.py') else original) / name)
    subprocess.run([sys.executable, '-IBS', test/'kontrolle.py', original], check=True)
raw = lade(Path(__file__).with_name('Grenzen.csv'))
ziel = {(g, k, w, w+h) for g, r, h in [('H', 32, 256), ('G', 6, 128)]
        for k in range(-r, r+1) if k for w in range(0, 4096, h)}
abstand = {}
for row in csv.DictReader(io.StringIO(raw.decode('utf-8'))):
    z = (row['Reihe'], int(row['k']), int(row['W_links']), int(row['W_rechts']))
    assert z in ziel and z not in abstand
    c, y2 = int(row['C_min']), int(row['y2'])
    assert c > 0 and y2 < 0
    # Bei J0 und J1 gleich bleibt y2*(J2_25-J2_26)>C_min.
    # Beide Tabellenspalten haben denselben Massstab 10^18.
    abstand[z] = Q(c, -y2)
assert abstand.keys() == ziel and len(ziel) == 1408
for gruppe, minimum in [('alle', '0.00379933'), ('H', '0.01154078'), ('H32', '0.04237297')]:
    zellen = [z for z in ziel if gruppe == 'alle' or z[0] == gruppe
              or (gruppe == 'H32' and z == ('H', 32, 2048, 2304))]
    z = min(zellen, key=lambda k: (abstand[k], k))
    assert abstand[z] > Q(minimum)
    print('PASS', gruppe, len(zellen), 'Zellen, J2_26 - J2_25 >', abstand[z], '>', minimum, z)
