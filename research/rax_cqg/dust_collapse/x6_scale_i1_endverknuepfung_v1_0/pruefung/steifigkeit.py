# SPDX-License-Identifier: Apache-2.0
"""Quellensteifigkeit S <= K' <= 2S in Variante A. python3 -IBS steifigkeit.py"""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Bitte ohne -O starten.")
root = Path(__file__).resolve().parent
ref = root/'ref' if (root/'ref').is_dir() else root.parent
sys.path[:0] = [str(ref), str(ref/'old'), str(ref/'old'/'i13')]
from nachweis import (A, C, DW, GRENZEN, K, Poly, Q, S, Z, diff, familie, hi, iteration,
                      lo, metriken, modell, propose, schalte, spalte, sub, sym, transform)
from intervalle import I
from modell import graph, G, roots
import eindeutigkeit as sek


def impulse(a, D):
    return {15: Poly(), 17: (a-D/(10**6*C))/2, 20: (a+D/(10**6*C))/2, 22: -a}


def fluss(n, x, y):
    past, c, _ = graph(n)
    assert past[16] == {0, 1, 2, 15} and past[19] == past[16] | {16}
    assert c[19][16] == 1
    t = {0: I(0), 1: I(1), 2: I(2+Q(32, S)), 15: I('196609/65536')}
    for i in (16, 19):
        rr = roots(c[i], t)
        assert all(v.h < max(t[j].l for j in past[i]) for v in rr[:-1])
        assert rr[-1].l > max(t[j].h for j in past[i])
        t[i] = rr[-1]
    r16 = G(c[16], t, 16)*x-(t[19]-t[16])*y
    r19 = G(c[19], t, 19)*y
    assert r16.h < -Q('1.8e-8') and r19.h < -Q('4.35e-10')


def test(modus, s):
    H, _, b, free, E = modell(s)
    n = len(b)//2
    P, r0, _, q0, H0, *_ = familie(modus, s)
    l, h = GRENZEN[modus]
    assert 1900 < l < h < 2100 and K == 2*S and DW == Q('.01') and A == Q('1.5e-9')
    assert (A+h/(10**6*C))/2 < A < Q('1e-7')
    jl, jh = [schalte(modus, v, s, 0)[:3] for v in (l, h)]
    par = {i: (x+y+(y-x)*sym(-1))/2
           for i, x, y in zip(range(-4, 0), (l, *jl), (h, *jh), strict=True)}
    # u=beta*D/h, v=beta*a/A. Zwei unabhängige Hilfsparameter
    # vermeiden Terme vom Grad >2. Nur die Quellzeiten ändern sich.
    u, v = sym(-4), sym(-5)
    par.update({-4: par[-4]+h*u, -5: sym(-2)+v, -6: sym(-3)})
    HH = [sub(row, par) for row in H]
    J = [j for j in range(n-1) if j not in (8, 9, 10)]
    for i, p in impulse(A*v, h*u).items():
        HH[len(HH)-len(J)+J.index(i)] += p  # Sollreaktion wieder auf ursprüngliches p
    assert [sub(f, {-4: 0, -5: 0}) for f in HH] == H0
    pts = [iteration(P, r0, q0, {-1: e, -2: 0, -3: 0}, steps=16, digits=52)[0]
           for e in (-1, 1)]
    origin = [(x+y+(y-x)*sym(-1))/2 for x, y in zip(*pts, strict=True)]
    loc = {i: a+sym(i) for i, a in enumerate(origin)}
    T = transform([sub(row, loc) for row in HH])
    r = propose(T)
    image, q = metriken(T, r)
    assert image < Q('.801') and q < Q('.034')
    z = list(map(Poly, b))
    for i, j in enumerate(free):
        z[j] += loc[i]
    p = impulse(A*par[-5], par[-4])
    assert sum(p.values()) == Poly()
    for j in Z:
        z[j] += p[j]/K
    t, w = z[:n], z[n:]
    assert t[15] == Poly(Q(196609, 65536)) and w[-1] == Poly(Q(1, 2**20))
    assert all(w[i] == Poly() for i in Z)
    assert min(min(lo(w[i], r), 1-hi(w[i], r)) for i in range(n) if i not in Z) > Q('9e-8')
    def den(i):
        return w[i] if i in (8, 9, 10) else Poly(1)
    assert min(lo(t[j]*den(i)-t[i]*den(j), r)/(hi(den(i), r)*hi(den(j), r))
               for i, j in E) > Q('.032')
    idx = [free.index(n+j) for j in (16, 19)]
    jac = [[diff(f, i) for i in range(len(T))] for f in T]
    U, V = [spalte(T, r, w, idx, key, Q(1), jac) for key in (-4, -5)]
    x, y = [I(l/h, 1)*I(*U[i])+I(-1, 1)*I(*V[i]) for i in range(2)]
    assert Q('1.76e-8') < x.l <= x.h < Q('3.50e-8')
    assert Q('4.35e-10') < y.l <= y.h < Q('8.62e-10')
    fluss(n, x, y)
    print(f'PASS {modus} N{n} | dx/dbeta > 1.76e-8, dy/dbeta > 4.35e-10, '
          'dR16/dbeta < -1.8e-8, dR19/dbeta < -4.35e-10')


def eindeutig():
    # Die Sekantenmatrix liest d/K als Quotient. Die neuen Hilfsdaten
    # d_eff=S*d/K' und S beschreiben genau denselben Koeffizienten.
    old = sek.K, sek.D
    try:
        sek.K, sek.D = S, I('.00095', '.0021')
        assert sek.D.l/S == Q('.0019')/(2*S) and sek.D.h/S == Q('.0021')/S
        for n, lim in ((25, Q('.385')), (26, Q('.455'))):
            assert sek.CELLS == 4 and max(sek.check(n, j) for j in range(4)) < lim
            print(f'PASS N{n} | globale Eindeutigkeit je festem K und allen übrigen Vorgaben')
    finally:
        sek.K, sek.D = old


if __name__ == '__main__':
    for s in (-1, 1):
        for modus in 'LBU':
            test(modus, s)
    eindeutig()
