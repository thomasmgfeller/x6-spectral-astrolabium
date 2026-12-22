# SPDX-License-Identifier: Apache-2.0
"""I1.12. Rang der beiden gemischten Randableitungen vor erneuter Stationarität."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations_with_replacement, product
import json
from math import gcd
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Ohne -O aufrufen.")
HERE = Path(__file__).resolve().parent
REF = next(d / "ref" for d in (HERE, HERE.parent) if (d / "ref/SHA256SUMS").is_file())
assert sha256((REF / "SHA256SUMS").read_bytes()).hexdigest() == (
    "fd7f1df4f569c2f84bbfc2fca345eef75bc8bac204f657d223734d4ecaed7ba9")
ORIGINAL = (REF / ("ref/" * 7 + "old/i13/Modell.json")).read_bytes()
assert sha256(ORIGINAL).hexdigest() == (
    "785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3")
MODEL, _ = json.loads(ORIGINAL)
sys.path.insert(0, str(REF))
from antwortkanal import graph
sys.path.insert(0, str(REF / "ref"))
from grund import aufbau15, differenz

# (Ränge 0,1,2), dieselben unter Abdeckung, Anzahl stummer Ideale und Geraden
SOLL = {
    (25, "voll"): ((1, 902, 101475), (0, 36, 7947), 1, 451),
    (26, "voll"): ((1, 974, 118341), (0, 36, 8919), 1, 487),
    (25, "L"): ((465, 14224, 87689), (0, 558, 7425), 30, 129),
    (26, "L"): ((465, 15340, 103511), (0, 558, 8397), 30, 165),
}
SCHICHT = (1, -9, 16, -8, 0)


def richtung(a):
    g = gcd(*a)
    if not g:
        return ()
    d = g if next(i for i in a if i) > 0 else -g
    return tuple(i // d for i in a)


def daten(n):
    # Unabhängige Erzeugung aus der transitiven Ordnung vor einem Ersatz des Endes.
    E = set(map(tuple, MODEL[str(n)]["E"]))
    vor = {j: frozenset(i for i, k in E if k == j) for j in range(n-1)}
    ideale = [frozenset()]
    for j in sorted(vor, key=lambda i: len(vor[i])):
        assert all(vor[i] < vor[j] for i in vor[j])
        ideale += [a | {j} for a in ideale if vor[j] <= a]

    def spalte(a):
        return tuple(SCHICHT[min(4, sum(i in vor[j] for j in a))] if i in a else 0
                     for i in vor)

    def abwaerts(s):
        return frozenset(s).union(*(vor[j] for j in s))

    C = {a: spalte(a) for a in ideale}
    assert len(ideale) == len(C) == {25: 452, 26: 488}[n]
    H = frozenset(range(23, n-1))
    assert all(not any(h in s for s in vor.values()) for h in H)
    G = abwaerts(H)
    assert G == {i for i, j in E if j == n-1}
    Z = G if n == 25 else G | {11, 13}
    for a, c in C.items():
        assert abwaerts({i for i in vor if c[i]}) == a
        assert {i for i in vor if c[i] == 1} == a - frozenset().union(*(vor[j] for j in a))
        assert all(c[h] == int(h in a) for h in H)
    P, sp, z = graph(n)
    assert all(P[j] == vor[j] for j in vor) and C == sp and Z == z
    return E, C, H, G, Z, abwaerts


def pruefe(n):
    E, C, H, G, Z, abwaerts = daten(n)
    L = (4, 5, 6, 7, 11, 12, 13, 14, 16, 18, 21, *sorted(H))
    for art, achsen in (("voll", tuple(range(n-1))), ("L", L)):
        soll, teil, stumm, anz = SOLL[n, art]
        A = {a: tuple(c[i] for i in achsen) for a, c in C.items()}
        X = A[Z]
        R = {a: richtung(y) for a, y in A.items()}
        norm = {a: sum(v*v for v in y) for a, y in A.items()}
        null = {a for a in A if not R[a]}
        assert len(null) == stumm and len(set(R.values())) == anz + 1
        assert {a for a in R if R[a] == R[Z]} == {Z}
        decken = {a for a in A if H <= a}
        assert len(decken) == len({A[a] for a in decken}) == 18
        if art == "L":
            e = tuple(int(i == 16) for i in L)
            assert A[abwaerts({16})] == A[abwaerts({16, 3})] == e
            assert A[abwaerts({19})] == tuple(-9*i for i in e)
        rang, abgedeckt = [0]*3, [0]*3
        eins, rest, summe = Counter(), Counter(), Counter()
        for a, b in combinations_with_replacement(A, 2):
            u, v = A[a], A[b]
            # Bestimme den Rang einmal über die Geraden und einmal über Gram.
            r = len({R[a], R[b]} - {()})
            det = norm[a]*norm[b] - sum(i*j for i, j in zip(u, v))**2
            assert det >= 0 and r == (2 if det else int(bool(norm[a]+norm[b])))
            rang[r] += 1
            ok = H <= a | b
            if ok:
                abgedeckt[r] += 1
            if r == 1:
                typ = ("stumm" if a in null or b in null else "identisch" if a == b
                       else "gleich" if u == v else "parallel")
                eins[typ] += 1
                if ok:
                    rest[typ] += 1
                    assert typ in ("stumm", "identisch")
            # Ein nichtverschwindendes Vielfaches von X trifft auf jedem h in H
            # einen Indikator. Folglich genügt die Prüfung der Faktoren 1 und 2.
            k = u[-1] + v[-1]
            if k and all(i + j == k*x for i, j, x in zip(u, v, X)):
                summe[k] += 1
                if k == 2:
                    assert a == b == Z
                else:
                    assert (a == Z and b in null) or (b == Z and a in null)
        assert tuple(rang) == soll and tuple(abgedeckt) == teil
        assert sum(rang) == len(A)*(len(A)+1)//2
        assert summe == {1: stumm, 2: 1}
        aktiv = len(A)-stumm
        erwartung = Counter(stumm=stumm*aktiv, identisch=aktiv)
        if art == "L":
            erwartung.update(gleich=1042, parallel=100)
        assert eins == erwartung and rest == {"stumm": 18*stumm, "identisch": 18}
        print(f"N{n} {art} | Ränge 0/1/2 {rang}, unter Abdeckung {abgedeckt}.")
        print(f"  Stumm {len(null)}, Geraden {anz}. Rang 1 {dict(sorted(eins.items()))}.")
        print(f"  Summe gleich X bzw. 2X bei {summe[1]} bzw. {summe[2]} Paaren.")
        if n == 26:
            for s in ({12}, {12, 13}):
                assert R[abwaerts(H | s)] != R[abwaerts(H | {14})]
                assert all(R[abwaerts(H | t)] for t in (s, {14}))
            assert R[G] and R[G] != R[Z]
            assert tuple(sum(C[a][i] for i in (4, 5, 6, 11, 13, 18))
                         for a in (G, Z)) == (48, -6)
    return E


def gegenprobe(E):
    # I1.5/I1.10, beweisende Intervallrechnung über ganze Parameterquader.
    for modus in "LBU":
        alt, neu = (aufbau15(modus, 1, eltern) for eltern in ((), (11, 13)))
        assert alt[-1] == neu[-1] == "OK"
        assert alt[6] == E and neu[6] == E | {(11, 25), (13, 25)}
        x, y, t = differenz(alt, neu)
        assert Q("1.57") < x.l <= x.h < Q("1.67")
        assert Q(".035") < y.l <= y.h < Q(".038")
        assert Q(183) < t.l <= t.h < Q(188)
        print(f"N26 {modus} | Beide Einzelmodelle zulässig. Abstände w16, w19, t3 bestätigt.")


def main():
    assert all(i == j == k for i, j, k in product(SCHICHT, repeat=3) if i+j == 2*k)
    pruefe(25)
    gegenprobe(pruefe(26))
    print("PASS | Rang, Abdeckung, Summenbedingung und stationäres Gegenbeispiel.")


if __name__ == "__main__":
    main()
