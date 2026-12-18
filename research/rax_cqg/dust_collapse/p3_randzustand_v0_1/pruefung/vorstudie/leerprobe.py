#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Vergleich der vier lokalen Präparationen mit und ohne historische Messdaten.

Die Auswahl der kopierten Quellen ist explizit. Beide Prozesse berechnen alles
selbst und erhalten keine Vergleichswerte. Der Test betrifft die Abhängigkeit
von archivierten Dateien. Er prüft nicht die Herkunft der Modellkonstanten.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Tiefe n bezeichnet n aufeinanderfolgende Unterordner namens vorstudie.
# Nur die tatsächlich benötigten Quellen und Vorgaben werden übernommen.
FILES = {
    0: 'versuche.py schnitt.py eng.py Plan.json Vorgabe.sha256',
    1: 'feder.py messung.py auslesen.py quadratur.py Plan.json Versuchsvorgabe.sha256 Zusatz.json',
    2: 'kern.py ablesung.py probe.py Plan.json Versuchsvorgabe.sha256',
    3: 'laufzeit.py gegen.py Plan.json Versuchsvorgabe.sha256',
    6: 'historie.py',
    7: 'kern/speicher.py kern/intervall.py drehung.py eingang.py kontinuum.py versuch.py band.py Plan.json',
    8: 'aufbau.py zelle/aufnahme.py zelle/schritt.py Plan.json',
    9: 'kern/kraft.py',
    10: 'kern/rand.py',
    11: 'kausal.py strom.py',
}
# Zwei Versionen von vertrag.json und eine Präfixtabelle werden schon beim
# Import alter Module geöffnet. Ihre Originalbytes gelangen nie in die Kopie.
EMPTY = {
    (9, 'kern/vertrag.json'): b'[]',
    (10, 'kern/vertrag.json'): b'[]',
    (8, 'daten/Praefixe.json'): b'{}',
}

PROGRAM = r"""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
import versuche as v

def encode(obj):
    return json.dumps(v.f.enc(obj,72), ensure_ascii=False, sort_keys=True,
                      separators=(',',':'), allow_nan=False).encode('utf-8')

cases, proof = v.preparations()
assert sorted(cases) == list('ABCD')
out = {'Vorbereitung': proof, 'Faelle': {}}
for name, (state, end) in sorted(cases.items()):
    cases_out = out['Faelle'][name] = {}
    for label, loads in (('Null', ('0',)*3), ('Band', (v.Band,)*3)):
        H = v.read(state['H'])
        inputs = dict(state=state, loads=loads, end=end, H=H, I=v.Inertia)
        before = encode(inputs)
        seq, rows = v.commit(state, loads, end)
        records = v.run(seq, H)
        assert len(seq) == len(rows) == len(records) == 3
        assert encode(inputs) == before
        cases_out[label] = dict(Eingaben=inputs, commit=(seq, rows), run=records)
sys.stdout.buffer.write(encode(out))
"""

def relative(depth, name):
    return Path(*(['vorstudie'] * depth)) / name

def prepare(target):
    for depth, names in FILES.items():
        for name in names.split():
            path = relative(depth, name)
            assert 'daten' not in path.parts
            dest = target / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes((ROOT / path).read_bytes())
    for (depth, name), data in EMPTY.items():
        dest = target / relative(depth, name)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)

def calculate(folder):
    return subprocess.run([sys.executable, '-I', '-B', '-S', '-c', PROGRAM],
                          cwd=folder, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                          check=True).stdout

def main():
    if not __debug__ or len(sys.argv) != 1:
        raise SystemExit('Aufruf ohne Argumente und mit aktiven Assertions erforderlich')
    with tempfile.TemporaryDirectory(prefix='x6-leerprobe-') as directory:
        folder = Path(directory)
        prepare(folder)
        masked = calculate(folder)
    original = calculate(ROOT)
    if not masked or masked != original:
        raise AssertionError('Abweichung zwischen vorbereiteter Kopie und vollständigem Archiv')
    print('Leerprobe PASS · 4 lokale Fälle × 2 Lastfolgen · 24 Kontakte · '
          f'{len(original)} Bytes identisch · SHA-256 {hashlib.sha256(original).hexdigest()}')

if __name__ == '__main__':
    main()
