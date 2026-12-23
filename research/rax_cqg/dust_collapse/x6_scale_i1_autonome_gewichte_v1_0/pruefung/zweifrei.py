# SPDX-License-Identifier: Apache-2.0
"""I1.15. Zwei freie Koordinaten nach Streichen von J6 und J7."""
from fractions import Fraction as Q
from math import ceil, isqrt, lcm
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne -O starten.')
REF = Path(__file__).resolve().parent / 'ref'
sys.path.insert(0, str(REF))
from ort21 import K, H, E, P7, TAU22, VOR, lese, uhr4, basis

S = K // 2
AUS = (8, 9, 10)
QUELLEN = {15: Q(196609, 65536), 17: Q(39, 8), 20: Q(39, 8), 22: TAU22}


def zeit(t, c, j, zweig):
    """Nahe der Referenz einfache Wurzel. Letzte Rundung auf 80 Dezimalen."""
    sp = {i: a for (i, k), a in c.items() if k == j and a}
    A = sum(sp.values())
    B = sum(a*t[i] for i, a in sp.items())
    C = 19 + sum(a*t[i]*t[i] for i, a in sp.items())
    d = 10**80
    if A:
        assert B*B > A*C
        r = Q(isqrt((B*B-A*C)*d**2 // 1), d)
        v = (B + zweig*r) / A
    else:
        v = C / (2*B)
    return Q(v*d // 1, d)


def reaktion(t, w, c, soll, i):
    aus = sum(k*w[j]*(t[j]-t[i]) for (l, j), k in c.items() if l == i and k)
    ein = w[i]*sum(k*(t[i]-t[j]) for (j, l), k in c.items() if l == i and k)
    return aus - ein - soll.get(i, 0)


def fortsetzen(c, start, s, D, a, W, x, y, eta):
    """c ist die durch die feste Paarregel vorgegebene Kopplung.
    x und y sind freie Testgrössen. Weder Vergleichsfelder noch Endzeiten als Eingang.
    """
    assert s in (-1, 1) and abs(eta) < 1
    m = (3+s)//2
    e = 23+m
    kinder = range(23, e)
    p = {15: Q(), 17: (a-D*Q('1e-17'))/2, 20: (a+D*Q('1e-17'))/2, 22: -a}
    t = {0: Q(), 1: Q(1), 2: 2+Q(32, S), **{j: QUELLEN[j]+p[j]/K for j in p}}
    t[16] = zeit(t, c, 16, -1)
    t[19] = zeit(t, c, 19, -1)
    assert t.keys() == VOR
    h = lese(t, x, y, start[0], start[1], s)
    z = t[3] = h['z']
    f = t[4] = t[5] = t[6] = uhr4(z, t[2])
    t[18], t[21] = h['t18'], h['t21']
    for j in (11, 12, 13, 14):
        t[j] = zeit(t, c, j, 1 if j == 11 else -1)

    def g(j):
        return sum(k*(t[j]-t[i]) for (i, l), k in c.items() if l == j and k)

    w = {**dict.fromkeys(range(4), Q(1, 8)), **dict.fromkeys(p, Q()), 7: P7,
         16: x, 19: y, 18: h['v18'], 21: h['w21'], e: H/2, e+1: H/2}
    for j in kinder:
        t[j], w[j] = h['u'], h['r']
    for j, kor in ((e, eta), (e+1, -eta)):
        t[j] = h['u'] + (1+kor)*h['r']*g(23)/H

    # Summengewicht auf Platz 6 halten, bis 4 und 5 bestimmt sind.
    gesamt = (basis(z, t[2], start[0]) - t[16]*x) / f
    w[6] = gesamt
    for j in (4, 5, *AUS, 11, 12, 13, 14):
        w[j] = Q()
    for j in (7, *AUS):
        t[j] = Q()
    soll = {**dict(enumerate(start)), **p, 3: S*(z-Q(19, 6))-(W-2048)}

    def R(i):
        return reaktion(t, w, c, soll, i)

    def affin(i, j, u, v):
        # A - B*t nimmt u und v an t[i] bzw. t[j] an.
        B = (u-v)/(t[j]-t[i])
        return u + B*t[i], B

    t[7] = R(15)/(8*P7)
    soll[7] = S*(t[7]-7)
    X8, w[8] = affin(17, 20, R(17)/8, R(20)/8)
    t[8] = X8/w[8]
    U, V = affin(19, 22, -R(19), -R(22))
    w[11] = R(2)/(8*(t[11]-t[2]))
    w[13] = R(3)/(8*(t[13]-z))
    w[14] = (R(14)+U-V*t[14])/g(14)
    w[12] = -R(11)/(t[12]-t[11])
    X9, w[9] = affin(12, 13, R(12)/8, R(13)/8)
    t[9] = X9/w[9]
    w[10] = (16*w[9]-V)/8
    t[10] = (16*X9-U)/(8*w[10])
    w[4], w[5] = R(4)/g(4), R(5)/g(5)
    w[6] = gesamt-w[4]-w[5]
    return t, w, soll


def kontrolliere(t, w, soll, c, n):
    """Alle Zeit- und Reaktionsgleichungen direkt aus der vollständigen Ordnung."""
    assert set(t) == set(w) == set(range(n+1))
    assert all(t[i] < t[j] for i, j in c)
    assert all((w[i] == 0 if i in QUELLEN else 0 < w[i] < 1) for i in t)
    assert w[4] == w[5]
    F = dict.fromkeys((4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, *range(23, n-1)), Q(19))
    R = {i: -soll.get(i, 0) for i in range(n-1) if i not in AUS}
    for (i, j), k in c.items():
        dt = t[j]-t[i]
        if j in F:
            F[j] += k*dt*dt
        val = k*w[j]*dt
        if i in R:
            R[i] += val
        if j in R:
            R[j] -= val
    assert len(F)+len(R) == 2*n-17
    r6, r7 = R.pop(6), R.pop(7)
    return r6, r7, max(map(abs, [*F.values(), *R.values()]))


def struktur(P, kinder, c, n):
    assert P[16] == {0, 1, 2, 15} and P[19] == P[16] | {16}
    assert 3 not in P[19] and not (P[19] & {17, 20, 22})
    assert P[21] == VOR
    assert kinder == set(range(23, n-1))
    for j, k in ((16, 15), (19, 16)):
        assert P[j]-set().union(*(P[i] for i in P[j])) == {k}
    assert all(c.get((i, n-1), 0) == c.get((i, n), 0) for i in P)
    # Zeilenmuster für die konstruktive Elimination.
    for i in (0, 1, 2, 3):
        assert c[i, 4] == c[i, 5] == c[i, 6]
    assert all(c.get((4, j), 0) == c.get((5, j), 0) for j in range(n+1))
    assert all(c[i, 8] == -8 for i in (16, 17, 20))
    assert all((c[i, 9], c[i, 10]) == (16, -8) for i in (14, 18, 19, 22))
    assert all(c[i, 9] == -8 for i in (12, 13))
    assert c[15, 7] == c[2, 11] == c[3, 13] == -8 and c[11, 12] == 1
    for gruppe in ((4, 5, 6), tuple(kinder)):
        assert all(P[j] == P[gruppe[0]] for j in gruppe)
    for j in (7, *AUS, n-1, n):
        assert all(i in AUS for k, i in c if k == j)


def rang(m, s, c):
    """Komponentenweise Schranken für zwei Spalten der inversen Jacobi-Matrix."""
    from polynom import baue
    from arithmetik import B, vorschlag
    phi, rad, q, system, b, frei, ordnung, _, _, _, status = baue(m, s)
    n = len(b)//2
    assert status == 'OK' and 0 < q < Q('.057')
    assert ordnung == {(i, j) for i, j in c if j < n}
    N = len(system)
    assert N == len(frei) == len(phi) == len(rad) == 2*n-17
    rows = [i for i in range(n-1) if i not in AUS]
    ziel = [frei.index(n+i) for i in (16, 19)]
    # Dasselbe rationale P = R/B wie in arithmetik.transform.
    d = lcm(*(v.denominator for row in system for k, v in row.items()
              if len(k) == 1 and k[0] >= 0))
    R = vorschlag([[int(row.get((j,), Q())*d) for j in range(N)] for row in system], d)
    M = [[Q()]*N for _ in phi]
    for i, row in enumerate(phi):
        for key, coef in row.items():
            assert len(key) <= 2
            for ix, j in enumerate(key):
                if j >= 0:
                    faktor = rad[key[1-ix]] if len(key) == 2 and key[1-ix] >= 0 else 1
                    M[i][j] += abs(coef)*faktor
    assert max(sum(a*r for a, r in zip(row, rad))/u for row, u in zip(M, rad)) <= q
    # Skala für exakte Aufrundung jedes Fehlerschritts.
    skala = 10**110
    for j, limits in ((6, (('2.70e-5', '3.04e-5'), ('3.30e-7', '4.14e-7'))),
                      (7, (('2.24e-7', '2.28e-7'), ('3.80e-9', '3.86e-9')))):
        ix = N-len(rows)+rows.index(j)
        col = [Q(row[ix], B) for row in R]
        e = max(abs(x)/r for x, r in zip(col, rad))*q/(1-q)
        err = [r*e for r in rad]
        for _ in range(7):
            err = [Q(ceil(skala*sum(a*(abs(x)+u) for a, x, u in zip(row, col, err))), skala)
                   for row in M]
        for i, (lo, hi) in zip(ziel, limits):
            assert Q(lo) < col[i]-err[i] <= col[i]+err[i] < Q(hi)
    assert Q('2.70e-5')*Q('3.80e-9')-Q('2.28e-7')*Q('4.14e-7') > Q('8e-15')


def pruefe(n, m, c):
    from schluss import feld, band, schalte
    from wachstum import ausgabe
    s = 2*n-51
    rang(m, s, c)
    poly = feld(m, s)
    # band deckt die I1.6-Quartiken einschliesslich des Fehlers von 6e-20 ab.
    t = {0: band({}), **{j: band(poly[f't{j}']) for j in range(1, n-1) if j not in AUS}}
    for j, k, unten in ((12, 13, '.11'), (12, 11, '.19'), (11, 2, '2.7'),
                        (13, 3, '1.6'), (22, 19, '.13')):
        assert (t[j]-t[k]).l > Q(unten)
    for j, sgn, unten in ((4, -1, 1), (5, -1, 1), (6, -1, 1), (11, 1, 4),
                          (12, -1, 17), (13, -1, 10), (14, -1, 11)):
        g = sum(k*(t[j]-t[i]) for (i, l), k in c.items() if l == j and k)
        assert (sgn*g).l > unten

    D, a, W = Q(1941), Q(), Q(2049)
    start = schalte(m, D, s, 0)[:3]
    info = (m, D, a, s, W)
    x, y = (ausgabe(info, f'w{j}') for j in (16, 19))
    for dx, dy in ((Q('1e-11'), 0), (Q('-1e-11'), 0), (0, Q('1e-13')), (0, Q('-1e-13'))):
        t, w, soll = fortsetzen(c, start, s, D, a, W, x+dx, y+dy, Q(1, 3))
        assert w[16] == x+dx and w[19] == y+dy
        r6, r7, rest = kontrolliere(t, w, soll, c, n)
        assert abs(r6) > Q('8.9e-7') and abs(r7) > Q('1.12e-4') and rest < Q('1.2e-62')
        assert r6*(dx-dy) > 0 and r7*(dx-dy) < 0
    print(m, n, '| 4 Eingriffe,', 2*n-19, 'übrige Zeilen je < 1.2e-62,',
          '4 positive Ableitungen, Determinante > 8e-15', flush=True)


if __name__ == '__main__':
    sys.path.insert(0, str(REF / 'ref' / 'schluss'))
    from schluss import struktur as netz
    for n in (25, 26):
        P, _, kinder, c = netz(n)
        struktur(P, kinder, c, n)
        for m in 'LBU':
            pruefe(n, m, c)
    print('PASS | 6 Bereiche, zwei freie Gewichte ohne J6 und J7, 24 Teständerungen.')
