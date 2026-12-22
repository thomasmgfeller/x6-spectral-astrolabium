# SPDX-License-Identifier: Apache-2.0
"""I1.11 · Reelle Teilungskoordinate, S1-Wirkung und relatives Volumen."""
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne -O starten.')
HERE = Path(__file__).resolve().parent
ROOT = HERE if (HERE/'ref'/'grund.py').is_file() else HERE.parent
sys.path.insert(0, str(ROOT/'ref'))
from grund import aufbau15, differenz
from ordnung import S, lo, hi, sub, sym, Poly, iteration
from intervalle import I
sys.path.insert(0, str(ROOT/'ref'/'ref'/'ref'))
from starre import spalten
from entscheidung import FEST
from polynom import Operator, R

LAST = Q(1, 2**20)


def schichten(box, c):
    """Geometrie ohne Sonderkopplungen. Paar von Kopien statt eines Endes."""
    _, r, _, _, _, _, G, t, w, _, status = box
    n = len(t)
    T = n-1
    assert status == 'OK' and w[T] == Poly(LAST)
    P = {i for i, j in G if j == T}
    assert not any(i == T for i, j in G)
    E = G | {(i, n) for i in P}
    B, H = spalten(n, G), spalten(n+1, E)
    assert all(B[k] == H[k] for k in G)
    assert all(B[i, T] == H[i, n] for i in P)
    assert not any(j in (T, n) for i, j in FEST)
    assert sum(B[i, T] for i in P) == c
    D = n-sum(B.values())
    D2 = n+1-sum(H.values())
    assert D2-D == 1-c
    parents = {i for i in P if not any((i, j) in G for j in P)}
    kids = set(range(23, T))
    assert parents == kids | ({11, 13} if c == -4 else set())
    assert all(lo(t[23]-t[i], r) > 1 for i in parents-kids)
    # Alle Uhren sind hier unabhängige Symbole. Auch die erste Variation
    # nach jeder Stammzeit ist für alle u exakt gleich.
    u = sym(n)
    def F(x):
        return 19 + sum(B[i, T]*(x-sym(i))*(x-sym(i)) for i in P)
    assert (F(sym(T)+u)+F(sym(T)-u))/2-F(sym(T)) == c*u*u
    return D2


def profil(box):
    """Polynome mit einem einheitlichen Rest für T minus jeweils eine Kinderuhr."""
    T, r, q, _, b, frei, _, _, _, origin, status = box
    n = len(b)//2
    assert status == 'OK' and q < Q('.057')
    op = Operator(T)
    p = op.loese(4)
    assert all(sum(map(abs, a.values())) < l*R for a, l in zip(p, r, strict=True))
    eta = max(a/l for a, l in zip(op.normen(p), r, strict=True))/(1-q)
    def uhr(j):
        k = frei.index(j)
        a = {i: Q(c, R) for i, c in p[k].items()}
        assert set(origin[k]) <= {(), (-1,)}
        a[0] = a.get(0, 0)+origin[k].get((), 0)+b[j]
        a[1] = a.get(1, 0)+origin[k].get((-1,), 0)
        return a, r[k]*eta
    return [minus(uhr(n-1), uhr(j)) for j in range(23, n-1)]


def minus(a, b):
    p, e = a
    q, f = b
    return {i: p.get(i, 0)-q.get(i, 0) for i in p.keys() | q.keys()}, e+f


def band(paare):
    # Auch die Differenz zweier Minima liegt zwischen den extremen
    # paarweisen Differenzen bei jeweils gleichem Index.
    def grenzen(p, e):
        z = p[0]
        a = e+sum(abs(x) for i, x in p.items() if i)
        return z-a, z+a
    h = [grenzen(*v) for v in paare]
    return I(min(a for a, _ in h), max(b for _, b in h))


def materiell(box, u):
    """L, a=0, W=2049. S1 ohne g_D D und ohne gemeinsamen Quellterm."""
    T, r, q, _, _, frei, G, t0, w0, _, _ = box
    n = len(t0)
    par = {-1: Q(u), -2: Q(), -3: Q()}
    v, err = iteration(T, r, q, par, steps=120, digits=95)
    assert max(err) < Q('1e-38')
    def boxfeld(f, j):
        if j in frei:
            assert f-sym(frei.index(j)) == sub(f, {frei.index(j): Q()})
            d = err[frei.index(j)]
        else:
            assert all(i < 0 for k in f for i in k)
            d = Q()
        a = sub(f, par | dict(enumerate(v)))
        assert set(a) <= {()}
        z = a.get((), Q())
        return I(z-d, z+d).raster(10**40)
    t = [boxfeld(p, j) for j, p in enumerate(t0)]
    w = [boxfeld(p, n+j) for j, p in enumerate(w0)]
    for i in (8, 9, 10):
        assert w[i].l > 0
        t[i] = (t[i]/w[i]).raster(10**40)
    c = spalten(n, G)
    for k, d in FEST.items():
        c[k] += d
    F = [I(19) for _ in range(n)]
    for (i, j), x in c.items():
        dt = t[j]-t[i]
        F[j] += x*dt*dt
    a, b = t[3]-Q(19, 6), t[7]-7
    return -sum(x*y for x, y in zip(w, F, strict=True))/2-S*(a*a+b*b)/2+t[3]


def ordnungswechsel(g, p, d):
    # G und P bezeichnen die N26-Grundform und die Paarregel.
    assert d == 108
    # Maximaler positiver Zuschlag von P(u_P) minus G(u_G).
    z = LAST*Q(54, 2)*Q('2.001')**2
    assert 0 < z < Q('.000104')
    for u in (-1, 1):
        a = materiell(p, u)-materiell(g, u)
        h = a + I(0, z)
        print('L | u', u, 'P−G ausser Geometrie', h)
        if u == -1:
            assert Q('-1.868') < h.l <= h.h < Q('-1.866')
            assert h.l+Q(d, 54) > Q('.132')
        else:
            assert Q('-2.055') < h.l <= h.h < Q('-2.054')
            assert h.h+Q(d, 54) < Q('-.054')


def pruefe(m):
    n25 = aufbau15(m, -1, ())
    g = aufbau15(m, 1, ())
    p = aufbau15(m, 1, (11, 13))
    schichten(n25, -27)
    dg = schichten(g, 50)
    dp = schichten(p, -4)
    assert dp-dg == 108
    _, y, t = differenz(g, p)
    assert 183 < t.l <= t.h < 188 and Q('.035') < y.l <= y.h < Q('.038')
    a25, ag, ap = map(profil, (n25, g, p))
    b25, bg, bp = map(band, (a25, ag, ap))
    assert Q('4.402') < b25.l <= b25.h < Q('4.497')
    for h in (bg, bp):
        assert Q('1.947') < h.l <= h.h < Q('2.001')
    diff = band([minus(a, b) for a, b in zip(ag, ap, strict=True)])
    bias = diff/(2*(bg+bp))
    print(m, 'G−P Halbbreite', diff, 'P(G)−1/2', bias, flush=True)
    assert Q('6.69e-9') < diff.l <= diff.h < Q('6.94e-9')
    assert Q('8.36e-10') < bias.l <= bias.h < Q('8.91e-10')
    if m == 'L':
        ordnungswechsel(g, p, dp-dg)
        # Für Gewicht exp(−I) genügt exp(x) > 1+x bei x > 0.
        assert Q('1.132')/Q('2.132') > Q('.530')
        ratio = 1+diff.h/bp.l
        assert ratio/(ratio+Q('1.054')) < Q('.487')


if __name__ == '__main__':
    for mode in 'LBU':
        pruefe(mode)
    print('PASS | S1, symmetrische Ausgänge, zwei N26-Ordnungen, drei Eingabequader.')
