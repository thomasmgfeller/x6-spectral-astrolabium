# SPDX-License-Identifier: Apache-2.0
"""I1.8. Vorbereich, Ordnungspraefixe, Uhren und Trennbarkeit in D1 bis D7."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Ohne -O ausführen.")
ROOT = Path(__file__).resolve().parent
REF = ROOT/'ref'


def basis():
    raw = (REF/'SHA256SUMS').read_bytes()
    assert sha256(raw).hexdigest() == '01b1481b0be365c0efcab946ad54d348365e1e5126b8a9959992bd5ef7691f5c'
    links = raw.decode('utf-8').splitlines()
    assert len(links) == 181
    for line in links:
        h, name = line.split('  ', 1)
        assert sha256((REF/name).read_bytes()).hexdigest() == h, name


basis()
sys.path.insert(0, str(REF))
from teilung import teilen
from sekante_d import mittel
from drittes import zeiten
from wachstum import ALPHA, BETA, ELL, TAU, quelle, wachse
from schalter import schalte
from modell import S, EPS, graph
from entwurf import aufbau, eingabe

P = frozenset((0, 1, 2, 15))
ZEIT = {0: Q(), 1: Q(1), 2: 2+Q(32, S), 15: Q(196609, 65536)}
GEW = {i: Q(int(i != 15), 8) for i in P}
KERN = {0: {}, 1: {0: 1}, 2: {0: -9, 1: 1}, 15: {0: 16, 1: -9, 2: 1},
        16: {0: -8, 1: 16, 2: -9, 15: 1-EPS}}
assert S == 2**21 and EPS == Q('1e-11') and ZEIT[15] == TAU[15]


def ordnung(n, j):
    """Eigene Konstruktion aus Stamm und Vorgängeridealen, Abgleich mit I1.7."""
    src, c, _ = graph(n)
    T = n-1
    kinder = set(range(23, T))
    alt = kinder | ({11, 13} if n == 26 else set())
    neu = [alt, kinder, kinder | {11}, kinder | {13}, {23}, {21}, {16}][j-1]
    p = {v: frozenset(src[v]) for v in range(T)}
    for v, parents in ((T, alt), (n, neu)):
        p[v] = frozenset(parents).union(*(p[i] for i in parents))
        assert p[v] - frozenset().union(*(p[i] for i in p[v])) == parents
    E = {(i, k) for k in p for i in p[k]}
    assert E == teilen(n, j)[1] and all(p[i] < p[k] and k not in p[k] for i, k in E)
    assert 16 in p[T] and 16 in p[n] and T not in p[n] and n not in p[T]
    assert p[16] == P and 16 not in p[13] and 13 not in p[16]
    for k in P | {16}:
        row = {i: (1, -9, 16, -8, 0)[min(4, sum(i in p[h] for h in p[k]))]
               - EPS*int((i, k) == (15, 16)) for i in p[k]}
        assert row == KERN[k] == c[k]
    # Gleichbleibende ausgehende Kopplungen auf den Vorbereich sind für
    # den Satz nicht nötig. Insbesondere dürfen unzugängliche Beiträge variieren.
    return p, frozenset(neu)


def uhren(n, j):
    c, _ = mittel(n, j)
    t = zeiten(c)
    assert Q('4.81242') < t[13].l <= t[13].h < Q('4.81247')
    assert Q('4.00025') < t[16].l <= t[16].h < Q('4.00027')
    assert t[13].l-t[16].h > Q('.81215')
    assert (1-EPS)*(t[16].l-ZEIT[15]) > 1
    # F16 ist auf der angeforderten Halbgeraden streng fallend.
    f = lambda x: 19+sum(a*(x-ZEIT[i])**2 for i, a in c[16].items())
    assert sum(c[16].values()) == -EPS
    assert sum(a*(ZEIT[15]-ZEIT[i]) for i, a in c[16].items()) < 0
    assert f(Q('4.00025')) > 0 > f(Q('4.00027'))


def reihenfolge(p):
    """Jede zulässige Geburtsreihenfolge der bezeichneten Ordnung zählt einmal."""
    V = frozenset(p)
    cuts = {}

    @cache
    def prefix(I):
        if not I:
            return 1
        return sum(prefix(I-{i}) for i in I if all(i not in p[k] for k in I))

    @cache
    def suffix(I):
        if I == V:
            return 1
        total = 0
        for v in V-I:
            if p[v] <= I:
                rest = suffix(I | {v})
                if v == 16:
                    cuts[I] = (prefix(I), rest)
                total += rest
        return total

    anzahl = suffix(frozenset())
    assert sum(a*b for a, b in cuts.values()) == anzahl
    mit13 = sum(a*b for I, (a, b) in cuts.items() if 13 in I)
    assert 0 < mit13 < anzahl
    assert len(cuts) == 80 and sum(13 in i for i in cuts) == 20
    assert sum(a for a, _ in cuts.values()) == 452058
    assert sum(a for I, (a, _) in cuts.items() if 13 in I) == 378680
    # Das gesamte induzierte Poset an jedem Schnitt wird verglichen.
    signatur = {I: (a, tuple((i, p[i]) for i in sorted(I))) for I, (a, _) in cuts.items()}
    return signatur, anzahl, mit13


def daten(info):
    m, D, a, s, W = info
    j0, j1, j2, impuls, reserve, w0 = schalte(m, D, s, 0)
    assert (j0, j1, j2) == eingabe(m, s, D) and w0 == 2049
    assert quelle(15, D, a) == sum(quelle(i, D, a) for i in (15, 17, 20, 22)) == 0
    J = dict(zip((0, 1, 2, 15), (j0, j1, j2, Q()), strict=True))
    # Berechnung der Schnittlast aus festen Eingaben, ohne Zukunftsdaten.
    innen = {(i, k): c*GEW[k]*(ZEIT[k]-ZEIT[i]) for k in P for i, c in KERN[k].items()}
    last = {i: J[i]+sum(f for (u, v), f in innen.items() if v == i)
            -sum(f for (u, v), f in innen.items() if u == i) for i in P}
    assert last[15] == 0 and sum(last.values()) == sum(J.values())
    return tuple(J[i] for i in sorted(P)), impuls, reserve, tuple(last[i] for i in sorted(P))


def rasterpruefung(eltern):
    """Die Rasteraussagen verwenden die im Referenzlauf erneut berechneten Daten."""
    prog = json.loads((REF/'Prognosen.json').read_bytes())['Prognosen']
    tafel = json.loads((REF/'Transfer.json').read_bytes())
    rows = {(x['N'], x['m'], x['k'], x['j']): x for x in tafel}
    assert len(rows) == len(tafel) == 1176
    gruppen = defaultdict(set)
    eingaben = set()
    for i, r in enumerate(prog):
        n, m, k, s = r['N'], r['Modus'], r['k'], r['s']
        D, a, W = [Q(r[z]) for z in ('D', 'a', 'W')]
        info = m, D, a, s, W
        assert info not in eingaben and n == 25+int(s > 0)
        eingaben.add(info)
        sig = daten(info)
        # Einzelner Aufruf des alten Kanals, ohne Zugang zu einem zweiten Ausgang.
        p, felder, kanal = wachse(*info, seed=i)
        assert p[16] == P
        assert all(felder[u] == (ZEIT[u], GEW[u]) for u in P)
        assert kanal[0] == kanal[1] == (m, D, a) and kanal[2][3] == info
        assert kanal[2][15] == kanal[15] == (ALPHA*Q(r['x']), (BETA+ELL)*Q(r['y']))
        for j in range(1, 8):
            x = rows[n, m, k, j]
            frueh = (m, Q(x['D']), Q(x['a']), 2*x['N']-51, Q(x['W']))
            assert frueh == info and daten(frueh) == sig
            assert (x['x'], x['y']) == (r['w16'], r['w19'])
            if x['ok']:
                gruppen[n, m, k].add(j)
        assert 1 in gruppen[n, m, k]
    assert len(gruppen) == len(eingaben) == 168
    for n, soll in [(25, {(1, 2, 5): 77, (1, 2, 4, 5): 7}),
                    (26, {(1, 2, 3, 4): 67, (1, 2, 3): 9, (1, 2, 4): 8})]:
        assert Counter(tuple(sorted(js)) for (N, m, k), js in gruppen.items() if n == N) == soll

    def bilanz(nur_neu):
        faelle = gruppenzahl = mehrdeutig = fehler = enthaltung = 0
        for (n, m, k), js in gruppen.items():
            mengen = {eltern[n, j] for j in js}
            if nur_neu:
                mengen.discard(eltern[n, 1])
            if not mengen:
                continue
            ja = sum(13 in a for a in mengen)
            nein = len(mengen)-ja
            faelle += len(mengen)
            gruppenzahl += 1
            fehler += min(ja, nein)
            if ja and nein:
                mehrdeutig += 1
                enthaltung += len(mengen)
        return faelle, gruppenzahl, mehrdeutig, fehler, enthaltung

    assert bilanz(False) == (410, 168, 91, 158, 333)
    assert bilanz(True) == (242, 91, 75, 75, 217)
    print('Fälle, Eingaben, mehrdeutig, Mindestfehler, nötige Enthaltungen')
    print('Mit Kontrollen', *bilanz(False))
    print('Nur Änderungen', *bilanz(True))
    print('D3 und D4 gemeinsam zulässig in N26 bei 67 Eingaben.')


def main():
    signatur = None
    eltern = {}
    print('Stamm Variante lineare_Erweiterungen davon_13_vor_16')
    for n in (25, 26):
        _, b, free, _ = aufbau(2*n-51)
        for i in P:
            assert i not in free and n+i not in free
            assert b[i] == ZEIT[i] and b[n+i] == GEW[i]
        for j in range(1, 8):
            p, eltern[n, j] = ordnung(n, j)
            uhren(n, j)
            sig, total, vorher = reihenfolge(p)
            if signatur is None:
                signatur = sig
            assert signatur == sig
            print(n, 'D'+str(j), total, vorher)
        p2 = ordnung(n, 2)[0]
        p3 = ordnung(n, 3)[0]
        p4 = ordnung(n, 4)[0]
        assert p3[n] == p2[n] | {11} and p4[n] == p2[n] | {13}
        assert 13 not in p2[n] and len(p3[n]) == len(p4[n])
        assert len(eltern[n, 3]) == len(eltern[n, 4])
    print('Alle 14 Fälle teilen 80 Schnitte und 452058 Präfixe. Mit 13 jeweils 20 und 378680.')
    print('Uhrschranken bei Zulässigkeit: t13 - t16 > 0.81215. Vorfaktor an 15 nach 16 > 1.')
    rasterpruefung(eltern)
    print('PASS Vorbereich von 16, Schnittlasten, Kanäle und Entscheidungsgrenzen.')


if __name__ == '__main__':
    main()
