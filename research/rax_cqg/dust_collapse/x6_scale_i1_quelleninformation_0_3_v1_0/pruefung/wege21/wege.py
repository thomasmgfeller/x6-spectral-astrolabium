# SPDX-License-Identifier: Apache-2.0
"""I1.21. Direkte Wege, Rollentausch und alle linearen Erweiterungen von I1.20."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne -O starten.')
R = Path(__file__).resolve().parent.parent / 'ref'
sys.path.insert(0, str(R / 'ref' / 'lokal19'))
from lokal import TAU, H, S, Poly, quelle, schalte, sym, system
from auswahl import EPS, EXTRA

QUELLEN = {17, 20, 22}
WORT = QUELLEN | {2, 3}
# Je Zweig: Ideale, Schritte, Folgen und die vier Positionen des Schalters.
# Je Position: Ideale bei festgelegter Reihenfolge, Folgen fuer EINE Quellreihenfolge.
SOLL = {
    -1: (1402, 5343, 807683506104,
         ((1267, 222804111420), (1205, 135565390752), (1079, 41853845880), (696, 3618405000))),
     1: (1546, 5919, 4930101576576,
         ((1411, 1350448228800), (1349, 829708374528), (1223, 261134375040), (840, 23759809920))),
}


def ordnung(s):
    # Wie I1.20. D, a und Z symbolisch, die Sollwerte sind fuer die Ordnung ohne Einfluss.
    D, a, Z = sym(-1), sym(-2), sym(-3)
    e, c, _, t, w, _, _, _ = system(s, schalte('L', 1941, s, 0)[:3], D, a, Q(2049), Z)
    assert e == (24 if s == -1 else 25) and set(t) == set(range(e+3))
    P = {j: {i for i, k in c if k == j} for j in t}  # auch c_ij = 0
    assert all(j not in P[j] and all(P[i] < P[j] for i in P[j]) for j in P)
    L = {j: B - set().union(*(P[i] for i in B)) for j, B in P.items()}
    assert all(P[j] == L[j].union(*(P[i] for i in L[j])) for j in P)
    assert [L[j] for j in (e, e+1, e+2)] == [set(range(23, e)), {2, 17}, {2, 20}]
    assert [w[j] for j in (e, e+1, e+2)] == [Poly(H/2), Poly(H/4), Poly(H/4)]
    assert len(c) == (198 if s < 0 else 213) and sum(map(len, L.values())) == (44 if s < 0 else 49)
    # Alle Schichten aus der Ordnung und sechs unveraenderte Sonderkorrekturen.
    assert len(EXTRA) == 6
    assert c == {(i, j): (1, -9, 16, -8, 0)[min(4, sum(i in P[k] for k in B))]
                 + EXTRA.get((i, j), Q()) for j, B in P.items() for i in B}
    assert [L[j] for j in (0, 1, 2, 3, 15, 17, 20, 22)] == [
        set(), {0}, {1}, {2}, {2}, {0}, {0}, {1, 17, 20}]
    assert P[3] == P[15] == {0, 1, 2} and P[22] == {0, 1, 17, 20}
    assert all(i not in P[j] and j not in P[i] for i in QUELLEN for j in (2, 3))
    assert set.intersection(*(P[i] for i in QUELLEN | {3})) == {0}
    assert all(3 not in P[i] and i not in P[3] for i in (e+1, e+2))
    assert [c[i, j] for i, j in ((0, 1), (1, 2), (2, 3), (0, 2), (1, 3), (0, 3))] == [1, 1, 1, -9, -9, 16]
    assert [t[i] for i in range(4)] == [Poly(), Poly(1), Poly(2+Q(32, S)), Q(19, 6)+Z/S]
    assert all(w[i] == Poly(Q(1, 8)) for i in range(4))
    def beitrag(i, j):
        return c[i, j]*w[j]*(t[j]-t[i])
    assert beitrag(0, 1) == Poly(Q(1, 8)) and beitrag(1, 2) == Poly((1+Q(32, S))/8)
    assert beitrag(2, 3) == (t[3]-t[2])/8
    assert all(beitrag(0, i) == Poly() for i in (17, 20))
    p = {i: quelle(i, D, a) for i in QUELLEN}
    assert p[17]+p[20] == a == -p[22] and p[20]-p[17] == D*EPS/10**6
    assert all(t[i] == TAU[i]+p[i]/(2*S) and w[i] == Poly() for i in QUELLEN)
    assert TAU[17] == TAU[20] == Q(39, 8) and EPS > 0
    assert 2+Q(32, S) < Q(19, 6)-Q(32, S)
    # Die linearen Ausdruecke fuer die Uhrdifferenzen genuegen an den Eckpunkten.
    for d, v in product((Q(1941), Q('1942.75')), (Q('-1.5e-9'), Q('1.5e-9'))):
        u = {i: TAU[i]+quelle(i, d, v)/(2*S) for i in QUELLEN}
        assert Q(19, 6)+Q(34, S) < u[17] < u[20] < u[22]
    gemeinsame = {j for j in P if QUELLEN | {3} <= P[j]}
    assert {j for j in gemeinsame if not P[j] & gemeinsame} == {7, *range(23, e)}
    return e, P, L, c


def automorphismen(e, P, L, c):
    # Invarianten begrenzen die Kandidatenmenge. Jeder Kandidat wird komplett getestet.
    gruppen = defaultdict(list)
    for i in P:
        gruppen[len(P[i]), sum(i in B for B in P.values()),
                len(L[i]), sum(i in B for B in L.values())].append(i)
    klassen = sorted(tuple(sorted(v)) for v in gruppen.values() if len(v) > 1)
    assert klassen == [(4, 5), (17, 20)] + ([(23, 24)] if e == 25 else []) + [(e+1, e+2)]
    n = k = 0
    for bild in product(*(permutations(v) for v in klassen)):
        pi = {i: i for i in P}
        for v, b in zip(klassen, bild, strict=True):
            pi.update(zip(v, b, strict=True))
        ok = all({pi[i] for i in L[j]} == L[pi[j]] for j in L)
        assert ok == ((pi[17] == 20) == (pi[e+1] == e+2))
        if not ok:
            continue
        n += 1
        assert all(pi[i] == i for i in (0, 1, 2, 3, 22))
        assert all({pi[i] for i in P[j]} == P[pi[j]] for j in P)
        diff = {(i, j) for (i, j), z in c.items() if c[pi[i], pi[j]] != z}
        assert diff == ({(17, 18), (20, 18)} if pi[17] == 20 else set())
        k += not diff
    assert (n, k) == ((4, 2) if e == 24 else (8, 4))
    return n, k


def folgen(L):
    """Vorwaerts ueber Ideale mit Zaehlern fuer die Projektion auf fuenf Ereignisse."""
    schritte = 0
    muster = Counter()
    rand = {0: Counter({(): 1})}
    links = [(i, 1 << i, sum(1 << j for j in a)) for i, a in L.items()]
    while rand:
        neu = {}
        for I, zahlen in rand.items():
            muster[tuple(i for i in sorted(WORT) if I >> i & 1)] += 1
            for j, bit, maske in links:
                if I & bit or maske & ~I:
                    continue
                schritte += 1
                ziel = neu.setdefault(I | bit, Counter())
                anhang = (j,) if j in WORT else ()
                for w, v in zahlen.items():
                    ziel[w+anhang] += v
        if not neu:
            assert set(rand) == {(1 << len(L))-1}
            return muster, schritte, zahlen
        rand = neu
    raise AssertionError('Kein vollstaendiger Weg')


def rueckwaerts(P, reihe):
    """Kontrolle durch Entfernen maximaler Ereignisse mit einer zusaetzlichen Rangvorgabe."""
    nach = {i: {j for j in P if i in P[j]} for i in P}
    for i, j in zip(reihe, reihe[1:]):
        nach[i].add(j)
    voll = frozenset(P)
    rand = Counter({voll: 1})
    anzahl = 0
    for _ in P:
        anzahl += len(rand)
        neu = Counter()
        for I, v in rand.items():
            for i in I:
                if nach[i].isdisjoint(I):
                    neu[I-{i}] += v
        rand = neu
    assert set(rand) == {frozenset()}
    return anzahl+1, rand[frozenset()]


def pruefe(s):
    e, P, L, c = ordnung(s)
    aut, kopplung = automorphismen(e, P, L, c)
    muster, schritte, zahl = folgen(L)
    n, k, m, ziel = SOLL[s]
    assert (sum(muster.values()), schritte, sum(zahl.values())) == (n, k, m)
    assert rueckwaerts(P, ()) == (n, m)
    assert set(zahl) == {w for w in permutations(sorted(WORT))
                         if w.index(2) < w.index(3) and max(w.index(17), w.index(20)) < w.index(22)}
    assert len(zahl) == 20 and all(zahl[w] == zahl[tuple({17:20, 20:17}.get(i, i) for i in w)] for w in zahl)
    for i in range(4):
        for a, b in ((17, 20), (20, 17)):
            q = (a, b, 22)
            reihe = q[:i]+(2,)+q[i:]
            z = sum(v for w, v in zahl.items() if tuple(j for j in w if j != 3) == reihe)
            assert z == ziel[i][1] and rueckwaerts(P, reihe) == ziel[i]
    print('N%d | Ereignisse, Relationen, Links, Aut, Aut mit c:' % (e+1), len(P), len(c),
          sum(map(len, L.values())), aut, kopplung)
    print('Ideale, Schritte, Folgen:', n, k, m)
    for i in (2, 3):
        summen = [sum(v for w, v in zahl.items() if w.index(i) == r+(i == 3)) for r in range(4)]
        assert sum(summen) == m and min(summen) > 0
        print('Quellen vor', i, '| 0,1,2,3:', *summen)
    print('Ideale bei fester Reihenfolge 17 vor 20 und Schalterrang 1,2,3,4:', *(v[0] for v in ziel))
    for A in ((), (17,), (20,), (17, 20), (17, 20, 22)):
        print('Ideale', A, '| vor 2, ab 2 ohne 3, ab 3:', *(muster[B+A] for B in ((), (2,), (2, 3))))


if __name__ == '__main__':
    for s in (-1, 1):
        pruefe(s)
    print('PASS | I1.21 | direkter Weg 0-1-2-3, je 20 Reihenfolgen, zwei Zaehrichtungen')
