# SPDX-License-Identifier: Apache-2.0
"""I1.18 · Zwei freie Enduhren bei vorgegebenem frühem Kontrast."""
from math import isqrt
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Bitte ohne -O ausführen.')
sys.path.insert(0, str(Path(__file__).resolve().parent/'ref'/'ref'))
from sechs import (Q, N, H, S, EPS, Poly, FIDS, JIDS, OFFEN, Z, daten,
                   ordnung, sub, sym, lo, hi, direkt, beweis, grenzen, eingang, INFO)
from gegenprobe import normiere, transform, metriken
from arithmetik import propose
from wachstum import TAU, quelle, GEW7
from einzel import schalte

UHR = [i for i in range(27) if i not in (0, 1, 2, *Z)]
MASS = [i for i in range(25) if i not in (0, 1, 2, 3, 7, *Z)]
assert len(UHR) == 20 and len(MASS) == 16
assert INFO == ('L', 1941, 0, 1, 2049) and N == 26 and H == Q(1, 2**20)


def kontrast(transfer, D, a):
    # Vor der Erzeugung der Ordnung. Nur Vorgaben der Präparation.
    d = (quelle(20, D, a)-quelle(17, D, a))/EPS
    assert d == D/10**6
    return d if transfer else Poly()


def zweig(j):
    return 1 if j in (11, 21, 23, 24) else -1


def start(c):
    """Keine Zielwerte aus einer früheren Lösung. Gewichte und Enduhren starten bei null."""
    t = {0: Q(), 1: Q(1), 2: 2+Q(32, S), 3: Q(19, 6), 7: Q(7)}
    t.update({i: TAU[i]+quelle(i, Q(1941), Q())/(2*S) for i in Z})
    for j in FIDS:
        row = {i: v for i, v in eingang(c, j).items() if v}
        A = sum(row.values())
        B = sum(v*t[i] for i, v in row.items())
        C = 19+sum(v*t[i]**2 for i, v in row.items())
        d = 10**80
        t[j] = ((B+zweig(j)*Q(isqrt((B*B-A*C)*d*d//1), d))/A if A else C/(2*B))
    return [t.get(j, Q()) for j in UHR]+[Q()]*len(MASS)


def system(E, D, a, W, ziel):
    t = [Poly(), Poly(1), Poly(2+Q(32, S))]+[None]*24
    w = [Poly(Q(1, 8))]*4+[None]*21+[Poly(H/2)]*2
    w[7] = Poly(GEW7)
    for i in Z:
        t[i], w[i] = Poly(TAU[i]+quelle(i, D, a)/(2*S)), Poly()
    for k, i in enumerate(UHR):
        t[i] = sym(k)
    for k, i in enumerate(MASS, len(UHR)):
        w[i] = sym(k)
    h, c = direkt(E, t, w)
    def idx(j):
        return len(FIDS)+JIDS.index(j)
    h[idx(2)] -= Q('.00640040')*(D-1941)
    h[idx(3)] += W-2049
    for j in Z:
        h[idx(j)] -= quelle(j, D, a)-quelle(j, Q(1941), Q())
    h.append(w[4]-w[6]-ziel)
    return h, c, t, w


def pruefe(c, t, w, L, r):
    t, w = ([sub(p, L) for p in u] for u in (t, w))
    d = [w[j] if j in OFFEN else Poly(1) for j in range(len(t))]
    assert all(w[j] == Poly() for j in Z)
    assert all(Q('1e-7') < lo(p, r) <= hi(p, r) < 1 for j, p in enumerate(w) if j not in Z)
    assert min(lo(t[j]*d[i]-t[i]*d[j], r) for i, j in c) > Q('3e-6')
    for j in FIDS:
        v = sum(a*(t[j]-t[i]) for i, a in eingang(c, j).items() if a)
        assert lo(zweig(j)*v, r) > 0
    assert all(eingang(c, j) == {0: -8, 1: 16, 2: -9, 3: 1} for j in (4, 5, 6))
    assert all(c.get((4, j), 0) == c.get((5, j), 0) for j in range(27))
    assert lo(16*t[1]-9*t[2]+t[3], r) > 1
    return t[3], w[4], w[6], 2*w[4]+w[6], t[25], t[26]


def test(transfer, eltern):
    D = 1941+Q('.01')*sym(-1)
    a = Q('1.5e-9')*sym(-2)
    W = 2049+Q('.01')*sym(-3)
    ziel = kontrast(transfer, D, a)+Q('.0001')*sym(-4)
    K, P, _, _ = daten(N)
    assert set(K) == {23, 24}
    G = {(i, j) for j in range(25) for i in P[j]}
    E = ordnung(G, P, eltern)
    h, c, t, w = system(E, D, a, W, ziel)
    h0 = [Poly({k: a for k, a in p.items() if all(i >= 0 for i in k)}) for p in h]
    L, r, _, _ = beweis(h0, start(c), 36)
    y = [L[i].get((), Q()) for i in range(36)]
    vals = pruefe(c, t, w, L, r)
    print(eltern, '10^15 Untergrenzen t3,w4,w6,M,TA,TB', *(grenzen(p, r, 15) for p in vals))
    U = transform(normiere(h, y))
    center = [Poly(v)+Poly({k: a for k, a in row.items() if len(k) == 1 and k[0] < 0})
              for v, row in zip(y, U, strict=True)]
    F = transform(normiere(h, center))
    r = propose(F)
    m, q = metriken(F, r)
    assert m < Q('.801') and q < Q('.00015') and 0 < min(r) <= max(r) < Q('1e-6')
    L = {i: val+sym(i) for i, val in enumerate(center)}
    pruefe(c, t, w, L, r)
    print('PASS | Kontrastband', 'D/10^6' if transfer else '0', '+/- 1e-4 | m < .801, q < .00015')


if __name__ == '__main__':
    for D in (Q('1940.99'), Q(1941), Q('1941.01')):
        a, b, c = schalte('L', D, 1, 0)[:3]
        A, B, C = schalte('L', Q(1941), 1, 0)[:3]
        assert (a, b, c) == (A, B, C+Q('.00640040')*(D-1941))
    test(False, ((12, 18, 23, 24), (12, 15, 22)))
    test(True, ((14, 18, 23, 24), (12, 16)))
