"""X6-QGC-04. Offline-Plan der Vierergruppen, ohne Labordaten oder Gerätebefehle.

Aufrufe im entpackten Paket mit Python 3.12:
  python3 -IBS gruppen.py          prüft Gruppen.csv
  python3 -IBS gruppen.py --csv    schreibt den kompakten Plan auf stdout
  python3 -IBS gruppen.py --expand schreibt alle 9216 Planstellen auf stdout

Die fortlaufende Gruppenkennung dient nur der Zuordnung. Sie bestimmt keine
physische Reihenfolge. Eine Vierergruppe umfasst vier externe Analyseschritte
und höchstens eine zusätzliche Pilotablesung. Die Reserve enthält keine
Zuordnung von Blindwerten. Sie ist vor einem separaten Lauf zu spezifizieren.
Die Frequenzangabe ist die exakte Differenz zur Mittenfrequenz in Hz.
O0 und O1 bezeichnen die rückprojizierten Moden in der Kalibrierebene.
"""
import argparse
import csv
import hashlib
import io
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUTS = {
    'quelle/Winkel.csv': '99c9fa4f88096b14b9427169a5959365ce169ac17a8fff338a74246f39fbbb64',
    'Proben.csv': 'c230d5fe61a684ea5fb67aedebfee0535e545520c2fdbd43d81a5654fe83abc7',
}
MODES = ('REF', 'O0', 'O1')
APPROACHES = ('HIN', 'RUECK')
HALF = 1_500_000_000_000
STEP = 2 * HALF // 128
GRID = tuple(range(-HALF, HALF + 1, STEP))
RESERVE = 460
LABELS = ('role', 'phi_deg', 'sign', 'q02_ids', 'approach')
GATES = ('external_steps_each', 'max_pilot_each', 'status')


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read(name):
    data = (ROOT / name).read_bytes()
    check(hashlib.sha256(data).hexdigest() == INPUTS[name], name)
    return list(csv.DictReader(io.StringIO(data.decode('utf-8'))))


def inputs():
    ids = defaultdict(set)
    rows = read('quelle/Winkel.csv')
    for row in rows:
        check(row['status'] == 'NOT_READY' and row['B_port'] == 'B-', 'Quelle')
        sign = {'22.5': 1, '-22.5': -1}[row['Wprep_deg']]
        check(sign == 1 or row['input'] == 'mix', 'Einzelzweig')
        ids[int(row['phi_deg']), sign].add(int(row['id']))
    wanted = {(p, s) for p in (0, 45, 90, 135, 180) for s in (1, -1)} | {(270, 1)}
    check(set(ids) == wanted and ids[270, 1] == {12, 14}, 'Winkelkombinationen')
    check(set.union(*ids.values()) == set(range(15)) and len(rows) == 21, 'QGC-02')
    probes = read('Proben.csv')
    check([int(x['probe']) for x in probes] == list(range(9)) and
          all(x['role'] == 'CALIBRATION_ONLY' for x in probes), 'Proben')
    return ids, tuple('Probe_' + x['probe'] for x in probes) + MODES[1:]


def build():
    ids, spatial = inputs()
    compact, expanded = [], []
    used = set()
    counts = Counter()

    def block(labels, slots):
        start = len(expanded) + 1
        gates = (4, 1, 'NOT_READY')
        for mode, freq in slots:
            if labels[0] != 'BLIND_ZERO_RESERVED':
                key = labels + (mode, freq)
                check(key not in used, 'Doppelte Messung innerhalb eines Profils')
                used.add(key)
            counts[labels[0]] += 1
            expanded.append((len(expanded) + 1,) + labels + (mode, freq) + gates)
        step = STEP if labels[0] == 'SPECTRAL' else ''
        modes = '|'.join(dict.fromkeys(m for m, f in slots))
        compact.append((start, len(expanded), len(slots)) + labels +
                       (modes, slots[0][1], slots[-1][1], step) + gates)

    check(len(GRID) == 129 and GRID[64] == 0 and GRID[-1] == HALF, 'Raster')
    for role in ('SPECTRAL', 'SPATIAL'):
        for phi, sign in sorted(ids, key=lambda x: (x[0], -x[1])):
            source = '|'.join(map(str, sorted(ids[phi, sign])))
            for direction in APPROACHES:
                labels = (role, phi, sign, source, direction)
                if role == 'SPECTRAL':
                    for mode in MODES:
                        block(labels, [(mode, f) for f in GRID])
                else:
                    block(labels, [(mode, 0) for mode in spatial])
    block(('BLIND_ZERO_RESERVED', '', '', '', ''), [('', '')] * RESERVE)
    check(counts == {'SPECTRAL': 8514, 'SPATIAL': 242, 'BLIND_ZERO_RESERVED': 460}, 'Anteile')
    check(len(compact) == 89 and len(used) == 8756 and len(expanded) == 9216, 'Kontingent')
    check([r[0] for r in expanded] == [i for a, b, *_ in compact for i in range(a, b + 1)], 'Bereiche')
    return compact, expanded


def render(long=False):
    compact, expanded = build()
    out = io.StringIO(newline='')
    writer = csv.writer(out, lineterminator='\n')
    if long:
        writer.writerow(('group_id',) + LABELS + ('projection', 'offset_Hz') + GATES)
        writer.writerows(expanded)
    else:
        writer.writerow(('first_group', 'last_group', 'groups') + LABELS +
                        ('projections', 'first_offset_Hz', 'last_offset_Hz', 'step_Hz') + GATES)
        writer.writerows(compact)
    return out.getvalue().encode('utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--csv', action='store_true')
    mode.add_argument('--expand', action='store_true')
    args = parser.parse_args()
    if args.csv or args.expand:
        sys.stdout.buffer.write(render(args.expand))
    else:
        check((ROOT / 'Gruppen.csv').read_bytes() == render(), 'Gruppen.csv')
        print('PASS | 11 phase/sign pairs | 8514 spectral + 242 spatial + 460 reserved = 9216 | NOT_READY')
