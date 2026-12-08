"""Verify the complete offline package and reconcile its independent snapshots."""
from hashlib import sha256
import gzip
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def closure(rows):
    relation = set(map(tuple, rows))
    while True:
        enlarged = relation | {(a, d) for a, b in relation for c, d in relation if b == c}
        if enlarged == relation:
            return relation
        relation = enlarged


def main():
    if not __debug__:
        raise SystemExit('Bitte ohne -O starten.')
    for line in (ROOT / 'SHA256SUMS').read_text().splitlines():
        digest, filename = line.split(maxsplit=1)
        assert sha256((ROOT / filename).read_bytes()).hexdigest() == digest, filename
    snapshot = json.loads(gzip.decompress((ROOT / 'stationaer' / 'Stationaritaetsdaten.json.gz').read_bytes()))
    for k in (1, 2, 3):
        doc = json.loads((ROOT / 'daten' / f'Fruehideal_{k}.json').read_bytes())
        assert closure(doc['edges']) == set(map(tuple, snapshot['prefixes'][str(k)]))
    for n in (23, 25, 26):
        doc = json.loads((ROOT / 'daten' / f'N{n}.json').read_bytes())
        assert closure(doc['edges']) == set(map(tuple, snapshot['old_orders'][str(n)]))
        assert doc['sites'] == snapshot['sites']
    assert len(snapshot['states']) == 34
    for name in ('pruefen.py', 'unabhaengig_pruefen.py', 'record_pruefen.py',
                 'stationaer/stationaritaet_pruefen.py'):
        subprocess.run([sys.executable, '-B', str(ROOT / name)], check=True, cwd=ROOT)
    print('Gesamtprüfung PASS: identische Eingaben, unabhängige Kanäle, Record-Leser und exakte Feldzertifikate.', flush=True)


if __name__ == '__main__':
    main()
