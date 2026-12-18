# SPDX-License-Identifier: Apache-2.0
"""Rationale Gegenrechnung für X6_Retardierte_Uhr_21_Pruefpaket.zip.

Python 3.10+, Standardbibliothek. Die Datei liest nur das angegebene ZIP.
Sie startet keine fremden Programme und schreibt keine Dateien. Die frühere
Existenzzertifizierung der stationären Lösungen wird vorausgesetzt.
"""
import argparse
import csv
import hashlib
import io
import itertools
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction as Q
from pathlib import Path
from zipfile import ZipFile

K = 2**21
R = Q(1, 10**49)
WORDS = (1152, 1920, 2176, 2944)
ZIP_HASH = '6e2aaea0969724c0014f1c9be5c8b5a0b61d1ec351ad3c16a4ebe1130788b172'
OLD_HASH = '86775140329f156d7445932b44b58b99913dbe6306ce41f0932607c9081d1466'
ROOT = 'X6_Retardierte_Uhr_21/'
PRE = 'X6_Praeparation_und_Empfang/'


def target(word):
    return Q(19, 6) + Q(word - 2048, K)


def root_bounds(v):
    assert v > 0
    scale = 10**90
    k = math.isqrt(v.numerator * scale**2 // v.denominator)
    return Q(k, scale), Q(k + 1, scale)


def clock(packet):
    """Zeiten aus sieben Vorgaben. Für 16 wird die stabile Wurzelform benutzt."""
    y, u, a, b, c, z, sign = packet
    assert sign in (-1, 1) and 1 < y < a and min(b, c) > 0 and z > max(b, c, 1)
    eps = Q(1, 10**11)
    # A t² − 2 B t + D = 0
    B = 16 - 9*y + (1-eps)*a
    D = 35 - 9*y*y + (1-eps)*a*a
    assert B > 0 and D > 0
    lo, hi = root_bounds(B*B + eps*D)
    l16, h16 = D/(B+hi), D/(B+lo)
    assert l16 > a
    B = -8 + 16*y - 9*a
    D = 11 + 16*y*y - 9*a*a
    assert B+l16 > 0 and D+l16*l16 > 0
    l19 = (D+l16*l16)/(2*(B+h16))
    h19 = (D+h16*h16)/(2*(B+l16))
    assert l19 > h16
    A = u - 17
    B = -8*y + 16*a - 9*b - 9*c + (1+u)*z
    D = 19 - 8*y*y + 16*a*a - 9*b*b - 9*c*c + (1+u)*z*z
    lB, hB = B - 9*h16 + l19, B - 9*l16 + h19
    lD, hD = D - 9*h16*h16 + l19*l19, D - 9*l16*l16 + h19*h19
    assert A > 0 and lB > 0
    lo = root_bounds(lB*lB - A*hD)[0]
    hi = root_bounds(hB*hB - A*lD)[1]
    if sign == -1:
        lo, hi = -hi, -lo
    l21, h21 = (lB+lo)/A, (hB+hi)/A
    assert l21 > max(h19, z) and 0 < h21-l21 < Q(1, 10**60)
    return {16: (l16, h16), 19: (l19, h19), 21: (l21, h21)}


def decide(time, word, upper):
    lo, hi = time
    x = target(word)
    a, b = x - Q(104, K), x + Q(upper, K)
    c, d = 7 - Q(4, K), 7 + Q(4, K)
    if lo*32 >= 17*b+15*d and hi*32 <= 15*a+17*c:
        return '1'
    if hi*32 < 17*a+15*c or lo*32 > 15*b+17*d:
        return '0'
    return '?'


def blind(time, upper):
    votes = {decide(time, word, upper) for word in WORDS}
    return votes.pop() if len(votes) == 1 else '?'


def analytic_bounds():
    """Monotone rationale Endpunktrechnung, unabhängig von Feldzentren."""
    assert Q(76*11, 250) < 4 and 7 + Q(4, K) < Q('7.1')
    assert 3 + Q(69*11, K) < target(min(WORDS))
    assert target(max(WORDS)) < 4 - Q(69*11, K)
    assert 24*Q('4.1') + 5 < 104 and 19*Q('4.1') < 78
    X, Y = Q('3.166'), Q('3.1672')
    L, U = Q('1.999'), Q('2.00001')
    assert X < target(min(WORDS))-Q(104, K)
    assert Y > target(max(WORDS))+Q(78, K)
    d, D = Q('1.165'), Q('1.169')
    h, H = Q('0.67'), Q('0.72')
    assert d < X-U < Y-L < D and 16-9*U+X > 0
    assert 2*h*(16-9*L+Y) < 3 + 8*(X-2)**2 - 9*(Y-L)**2
    assert 2*H*(16-9*U+X) > 3 + 8*(Y-2)**2 - 9*(X-U)**2
    assert H < d and 19-8*(d+h)**2 + 16*h*h < 0
    assert Q('4.7')**2 < 144*d*d + 32*d*h - 16*H*H - 190
    assert Q('5.2')**2 > 144*D*D + 32*D*H - 16*h*h - 190
    assert 8*d + 2*h + Q('4.7') > 15
    assert 8*D + 2*H + Q('5.2') < 16
    assert (1+Q(16, 250))*(Q('7.1')-X-Q('1.5')) < Q('0.58')*Q('4.7')
    assert 8*X + 9 - U > 32
    assert 3*H + 16*Q('0.58')*Q('1.6') - 4 < 14


def topology(model, roots, index, tag, packet):
    f, start = tag
    n = model['faelle'][f]['n']
    past = set(map(tuple, model['ordnungen'][str(n)]))
    centre = list(map(Q, roots[f]['roots'][start]['center']))
    assert len(centre) == 2*n and n in (25, 26)
    assert set(model['nullknoten']) == {15, 17, 20, 22}
    assert all((0, i) in past for i in range(1, n))
    assert {i for i in range(n) if all(j != i for j, k in past)} == {10, n-1}
    assert centre[0:2] == [-5, -4] and centre[2]+5 == packet[0]
    assert Q('1.999') < packet[0] < Q('2.00001')
    assert centre[10]+5 < 11 and centre[n-1]+5+Q(1, 16384) < Q('7.1')
    assert centre[n+3] == Q(1, 8)
    assert all(0 < centre[n+j] < Q(1, 250) for j in (7, 8, 9, 10))
    assert packet[-1] == (1 if n == 26 else -1)
    lam = Q(roots[f]['cut_lambda']) if start == 'zero' else 62+Q(2*index[f]+1, 256)
    assert packet[1] == lam
    add = {p: -Q(1, 10**11) for p in [(15, 16), (16, 18), (17, 18), (18, 7)]}
    add[22, 7], add[22, 21] = -Q(89, 8), lam
    assert set(add) <= past
    C = {}
    for i, j in past:
        layer = sum((i, k) in past and (k, j) in past for k in range(n))
        c = (1, -9, 16, -8, 0)[min(layer, 4)] + add.get((i, j), 0)
        if c:
            C[i, j] = c

    def incoming(j):
        return {a: c for (a, b), c in C.items() if b == j}

    def outgoing(i):
        return {b: c for (a, b), c in C.items() if a == i}

    assert incoming(3) == {0:16, 1:-9, 2:1}
    assert sum(abs(c) for k, c in C.items() if 3 in k) <= 69
    assert {j:c for j,c in outgoing(3).items() if c>0} == {4:1, 5:1, 6:1, 11:16}
    assert sum(-c for c in outgoing(3).values() if c < 0) <= 24
    assert all((j, 7) in past or (j, n-1) in past for j in outgoing(3))
    assert set(outgoing(7)) == {8, 9, 10}
    for sign in (-1, 1):
        assert sum(abs(c) for (i, j), c in C.items()
                   if (i == 7 and sign*c > 0) or (j == 7 and sign*c < 0)) <= 76
    assert all(incoming(j) == {0:-8, 1:16, 2:-9, 3:1} for j in (4, 5, 6))
    assert incoming(11) == {2:-8, 3:16, 4:1, 5:1}
    assert outgoing(11) == {7:16, 8:-8, 12:1, 14:-9}
    assert (12, 7) in past
    assert incoming(16) == {0:-8, 1:16, 2:-9, 15:1-Q(1, 10**11)}
    assert incoming(19) == {1:-8, 2:16, 15:-9, 16:1}
    assert incoming(21) == {2:-8, 15:16, 16:-9, 17:-9, 19:1, 20:-9, 22:1+lam}
    return n, past, centre


def run(path):
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == ZIP_HASH
    with ZipFile(io.BytesIO(data)) as archive:
        def get(name):
            return archive.read(ROOT+'Ergebnisse/'+name)
        old = archive.read(ROOT+'Eingaben/Vorarbeit.zip')
        assert hashlib.sha256(old).hexdigest() == OLD_HASH
        with ZipFile(io.BytesIO(old)) as previous:
            model, roots, index = [json.loads(previous.read(PRE+p))
                                    for p in ('Eingaben/Modelle.json', 'Eingaben/Wurzeln.json',
                                              'Frueh/Kopplung.json')]
        tags = list(map(tuple, json.loads(get('Zuordnung.json'))))
        packets = [tuple(map(Q, json.loads(x))) for x in get('Vorgaben.jsonl').splitlines()]
        assert len(set(tags)) == len(tags) == len(set(packets)) == len(packets) == 96
        assert set(tags) == set(itertools.product(roots, ('zero', 'A', 'B')))
        inputs = dict(zip(tags, packets, strict=True))
        analytic_bounds()
        context = {tag: topology(model, roots, index, tag, x) for tag, x in inputs.items()}
        # Die Vorentscheidung benutzt nur das Paket. Keine Zieleingaben.
        times = {pkg: clock(pkg) for pkg in packets}
        assert len({t[21] for t in times.values()}) == len(packets)
        predictions = {}
        for pkg, result in times.items():
            t = result[21]
            predictions[pkg] = [blind(t, 78), blind(t, 14), decide(t, 2048, 78)]
        # Erst jetzt werden die archivierten Lösungsboxen und Urteile geöffnet.
        rows = list(map(json.loads, get('fest.jsonl').splitlines()))
        ref = list(csv.DictReader(io.StringIO(get('Empfang.csv').decode())))
    assert len(ref) == len(rows) == 1152
    truth = defaultdict(dict)
    tests = {}
    for row in rows:
        tag = row['f'], row['s']
        word, terminal = 2048+256*Q(row['m']), row['t']
        assert row['status'] == 'OK' and row['modus'] == 'fest'
        assert word in WORDS and terminal in (-1, 0, 1)
        assert Q(row['delta']) + R*Q(row['lip']) < R
        n, E, centre = context[tag]
        pkg = inputs[tag]
        null = [15, 17, 20, 22]
        free = sorted(set(range(n)) - {0, 1, 2, 3, 7, 8, 9, 10, n-1, *null})
        slots = free + [j+n for j in free] + [3, 7]
        c = centre[:]
        c[n-1] += Q(terminal, 16384)
        for j, t in zip(null, pkg[2:6], strict=True):
            c[j] = t - 5
        for j, t in zip(slots, row['coords'], strict=True):
            c[j] = Q(t, 10**68)
        assert all(c[j]-c[i] > 2*R for i, j in E)
        assert all(R < c[n+j] < 1-R for j in range(n) if j not in null)
        assert all(c[n+j] == 0 for j in null)
        for j, (lo, hi) in times[pkg].items():
            assert c[j]+5-R <= lo <= hi <= c[j]+5+R
        x, b, t = (c[j]+5 for j in (3, 7, 21))
        assert target(word)-Q(104,K) < x-R < x+R < target(word)+Q(14,K)
        assert abs(b-7)+R < Q(4, K)
        assert 32*t-17*x-15*b > 64*R
        margin = 15*x+17*b-32*t
        assert abs(margin) > 64*R
        w = str(int(margin > 0))
        assert (word, terminal) not in truth[pkg]
        truth[pkg][word, terminal] = w
        tests[tag, word, terminal] = (w, predictions[pkg][0],
                                    decide(times[pkg][21], word, 78), predictions[pkg][2])
    for row in ref:
        expected = tuple(row[k] for k in ('W','verborgen','mitgeteilte_Stellung','neutral_ungeprueft'))
        assert tests.pop(((row['Fall'], row['Start']), int(row['Stellung']), int(row['T']))) == expected
    assert not tests
    counts = [Counter() for _ in range(3)]
    patterns = Counter()
    residual = []
    for tag, pkg in inputs.items():
        sample = truth[pkg]
        assert set(sample) == set(itertools.product(WORDS, (-1, 0, 1)))
        c = Counter(sample.values())
        patterns[c['0'], c['1']] += 1
        if predictions[pkg][0] != predictions[pkg][1]:
            residual.append(tag)
        for j, pred in enumerate(predictions[pkg]):
            for w in sample.values():
                counts[j]['offen' if pred == '?' else 'richtig' if pred == w else 'falsch'] += 1
    assert patterns == {(12,0):34, (0,12):32, (3,9):13, (6,6):9, (9,3):8}
    assert counts[0] == {'richtig':780, 'offen':372}
    assert counts[1] == {'richtig':792, 'offen':360}
    assert counts[2] == {'richtig':993, 'offen':84, 'falsch':75}
    assert residual == [('N25_light_24', 'zero')]
    assert sum(min(pair)*n for pair, n in patterns.items()) == 117
    pkg = inputs[residual[0]]
    gap = times[pkg][21][0] - (15*(target(max(WORDS))+Q(14,K))+17*(7+Q(4,K)))/32
    assert K*gap > Q('1.29898')
    print('PASS 96 verschiedene Pakete, 1152 Fenstervorzeichen. Gruppen (0,1)', dict(patterns))
    for name, score in zip(('Bisher', 'Engere Schranke', 'Neutral'), counts, strict=True):
        print(name, dict(score))
    print('PASS N25_light_24, zero. Abstand über der Oberkante > 1,29898 / 2^21.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ohne -O ausführen.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archiv', type=Path, nargs='?', default=Path('X6_Retardierte_Uhr_21_Pruefpaket.zip'))
    run(parser.parse_args().archiv)
