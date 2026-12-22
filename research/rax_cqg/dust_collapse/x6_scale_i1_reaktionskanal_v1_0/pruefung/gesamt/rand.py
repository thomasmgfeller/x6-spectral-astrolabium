# SPDX-License-Identifier: Apache-2.0
"""I1.12. Die ursprünglichen sieben S1-Lasten an exakten I1.6-Lösungen."""
from itertools import combinations
from math import prod
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Bitte ohne -O ausführen.")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'ref'/'ref'/'ref'/'ref'))
from starre import feld, spalten, alt, I, norm, Q, nah
from entscheidung import FEST
from wachstum import S
from boxen import aufbau15
from ordnung import iteration
from sekanten import inverse, mid, rad

B = (8, 9, 10)
Z = (15, 17, 20, 22)
DIREKT = (3, 7, *Z)
RASTER = 10**82
FEHLER = Q('6e-20')   # Koeffizientensummennorm aus I1.6


def spaltenmodell(n):
    e = alt(n)
    assert {(7, 8), (8, 9), (9, 10)} <= e
    assert all(j in B for i, j in e if i in B)
    a = spalten(n, e)
    for ij, v in FEST.items():
        a[ij] += v
    return {j: {i: c for (i, k), c in a.items() if k == j and c} for j in range(n)}


def huelle(p, n):
    def wert(k):
        a = p[k]
        return nah(I(a.get(0, 0)), sum(abs(v) for l, v in a.items() if l) + FEHLER)

    w = {i: wert(f'w{i}') for i in range(4, n-1) if i not in Z}
    w.update({i: I(Q(1, 8)) for i in range(4)})
    w.update({i: I(0) for i in Z})
    w[n-1] = I(Q(1, 2**20))
    t = {i: wert(('X' if i in B else 't') + str(i)) for i in range(1, n)}
    t[0] = I(0)
    for i in B:
        assert w[i].l > 0
        t[i] = (t[i]/w[i]).raster()
    return t, w


def randbloecke(c, t):
    end = len(c)-1
    assert c[end][23] == 1 and not any(23 in c[j] for j in B)
    assert -sum(c[end].values()) == {24: 27, 25: 4}[end]
    for i, k, col in ((11, 16, (-8, 0, 0)), (12, 13, (16, -8, 0)),
                      (14, 18, (-9, 16, -8))):
        assert all(tuple(c[j].get(a, 0) for j in B) == col for a in (i, k))
        assert (t[k]-t[i]).l*(t[k]-t[i]).h > 0

    # Beiträge anderer offener Uhren zu G8, G9, G10 sind 0, >=0, <=0.
    h = Q('6.99')
    assert t[7].l > h
    assert [{i: a for i, a in c[j].items() if i in B} for j in B] == [
        {}, {8: 1}, {8: -9, 9: 1}]
    for j, sign, bound in ((8, -1, 9), (9, 1, 9), (10, -1, 7)):
        row = {i: a for i, a in c[j].items() if i not in B}
        assert sign*sum(row.values()) > bound
        assert (sign*sum(a*(h-t[i]) for i, a in row.items())).l > h*bound


def negativ(M):
    # Symmetrische Elimination, jede Teilmatrix wird nach aussen gerundet.
    rest = [0, 1, 3, 4, 5, 2]
    while rest:
        j = rest.pop(0)
        assert M[j][j].h < -2_000_000
        for a in rest:
            for b in rest:
                M[a][b] = (M[a][b]-M[a][j]*M[j][b]/M[j][j]).raster()


def traegheit(c, t, w):
    end = len(c)-1
    r = range(6)
    rho = {i: [I(int(i == a)) for a in DIREKT] for i in (0, 1, 2, *DIREKT)}
    size = {i: Q(i in DIREKT) for i in rho}
    for j in (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, *range(23, end)):
        q = {i: a*(t[j]-t[i]) for i, a in c[j].items()}
        G = sum(q.values())
        assert G.l*G.h > 0
        rho[j] = [(sum(a*rho[i][k] for i, a in q.items())/G).raster() for k in r]
        size[j] = sum(map(norm, rho[j]))
    rho[end], size[end] = [I(0)]*6, Q(0)
    # Zuerst die gemeinsamen Beiträge auf v_T=0, ohne die drei Randspalten.
    M = [[I(-S*(2*int(i == k)-Q(2, 5)) if i >= 2 and k >= 2
            else -S*int(i == k)) for i in r] for k in r]
    for j, row in c.items():
        if j in B:
            continue
        for i, a in row.items():
            diff = [rho[i][k]-rho[j][k] for k in r]
            for u in r:
                for v in range(u+1):
                    M[u][v] -= w[j]*a*diff[u]*diff[v]
    for frei in (False, True):
        for j, g in zip(B, (9, 9, 7), strict=True):
            size[j] = sum(abs(a)*size[i] for i, a in c[j].items())/g if frei else Q()
        delta = sum(abs(a)*w[j].h*(size[i]+size[j])**2
                    for j in B for i, a in c[j].items())
        assert delta < 9000
        negativ([[nah(M[max(i, k)][min(i, k)], delta).raster() for i in r] for k in r])


def minor(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) + a[1]*(b[2]*c[0]-b[0]*c[2])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def tangenten(c, p):
    end = len(c)-1

    def f(key, k):
        return nah(I(p[key].get(k, 0)), FEHLER)

    def uhr(i, k):
        return f(('X' if i in B else 't')+str(i), k) if i else I(0)

    w = {i: f('w'+str(i), 0) for i in B} | {end: I(Q(1, 2**20))}
    t = {i: uhr(i, 0)/w[i] if i in B else uhr(i, 0) for i in c}

    def spalte(k):
        dw = {i: f('w'+str(i), k) for i in B} | {end: I(0)}
        dt = {i: ((uhr(i, k)-t[i]*dw[i])/w[i] if i in B else uhr(i, k)) for i in c}
        H, J = [I(0) for _ in c], [I(0) for _ in c]
        for j in (*B, end):
            for i, a in c[j].items():
                h, dh = t[j]-t[i], dt[j]-dt[i]
                df = a*(w[j]*dh+dw[j]*h)
                J[i] += df
                J[j] -= df
                H[j] -= a*h*dh
        return ([dt[i] for i in (*B, end)]+[dw[i] for i in B],
                [J[i] for i in (*B, end)]+[H[i] for i in B])

    for x in zip(*(spalte(k) for k in (1, 32, 1024)), strict=True):
        d = [minor(*rows) for rows in combinations(zip(*x, strict=True), 3)]
        assert len(d) == 35 and all(a.l*a.h > 0 for a in d)


def lasten(c, t, w):
    end = len(c)-1
    F, J = [I(19) for _ in c], [I(0) for _ in c]
    for j in (*B, end):
        for i, a in c[j].items():
            h = t[j]-t[i]
            f = a*w[j]*h
            J[i] += f
            J[j] -= f
            F[j] += a*h*h
    return [x.raster(RASTER) for x in [J[i] for i in (*B, end)]+[-F[i]/2 for i in B]]


def affin(c, m, n):
    T, r, q, _, _, _, e, t, w, _, status = aufbau15(m, 2*n-51, () if n == 25 else (11, 13))
    assert e == alt(n) and status == 'OK' and q < Q('.057')

    def punkt(k):
        par = {-1: Q(k, 4), -2: Q(), -3: Q()}
        z, err = iteration(T, r, q, par, steps=32, digits=92)
        p = {i: I(v) for i, v in par.items()}
        p.update({i: nah(I(a), b).raster(RASTER)
                  for i, (a, b) in enumerate(zip(z, err, strict=True))})

        def wert(poly):
            return sum((a*prod(p[l] for l in key) for key, a in poly.items()), I(0)).raster(RASTER)

        x, g = list(map(wert, t)), list(map(wert, w))
        for i in B:
            assert g[i].l > 0
            x[i] = (x[i]/g[i]).raster(RASTER)
        return lasten(c, x, g)

    werte = [punkt(k) for k in range(-4, 4)]
    A = [[x-y for x, y in zip(v, werte[0], strict=True)] for v in werte[1:]]
    H = [[mid(x) for x in row] for row in A]
    V = inverse(H)
    for i, row in enumerate(V):
        for j in range(7):
            assert sum(row[k]*H[k][j] for k in range(7)) == int(i == j)
    radien = [sum(map(rad, row)) for row in A]
    assert max(sum(abs(a)*b for a, b in zip(row, radien, strict=True))
               for row in V) < Q('1e-14')


def main():
    for n in (25, 26):
        c = spaltenmodell(n)
        for m in 'LBU':
            p = feld(m, 2*n-51)
            t, w = huelle(p, n)
            randbloecke(c, t)
            traegheit(c, t, w)
            tangenten(c, p)
            affin(c, m, n)
            print(f'{m} N{n} | gemischt 7 | direkt und reduziert (4+,3−) | '
                  'Mitte 35+35 Minoren | 8 D-Werte, affiner Rang 7', flush=True)


if __name__ == '__main__':
    main()
