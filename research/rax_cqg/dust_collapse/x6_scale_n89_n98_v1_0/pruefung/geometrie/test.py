# SPDX-License-Identifier: Apache-2.0
"""Exakte Kontrollen zu N92 und N95–97. Keine gemessenen Daten."""
from fractions import Fraction as F
from itertools import combinations

assert __debug__
h = F(1, 2)
models = (None, h, -h)

def metric(k, s):
    # a, a', a'', T seit Emission, alles in konformer Parametrisierung
    if k is None:
        return F(1), F(0), F(0), s
    n = int(1/k)
    y = 1 + k*s
    return (y**n, n*k*y**(n-1), n*(n-1)*k*k*y**(n-2),
            (y**(n+1)-1)/(k*(n+1)))

def cone(p, r):
    return (r[0] - p[0])**2-sum((x-y)**2 for x, y in zip(p[1:], r[1:]))

# Eine isolierte Gabel vor dem Lichtsignal. Bei negativen Zeiten wird nur
# das Vorzeichen des Minkowski-Abstands benötigt, kein geeichter a-Wert.
for m in (1, 2, 3):
    pts = [(F(i, 10), 0, 0, 0) for i in range(-9, -4)]
    for j in range(m):
        for i in range(4):
            pts.append((F(i-12, 48), *[F(b == j, 8) for b in range(3)]))
    links = [(i, j) for i, j in combinations(range(len(pts)), 2)
             if pts[i][0] < pts[j][0] and cone(pts[i], pts[j]) >= 0]
    assert all(cone(p, r) for p, r in combinations(pts, 2))
    assert links == [(i, j) for i, j in combinations(range(len(pts)), 2)
                     if i < 5 or (i-5)//4 == (j-5)//4]
    signal = [(0, 0, 0, 0), (h, h, 0, 0), (1, 0, 0, 0)]
    assert all(cone(p, signal[0]) > 0 for p in pts)
    assert all(cone(p, r) == 0 for p, r in zip(signal, signal[1:]))
    print('M', m, 'events before signal', len(pts), 'related pairs', len(links))

target = [(1, h, 1), (F(25, 16), F(19, 24), F(91, 76)),
          (F(16, 9), 1, F(4, 3))]
for k, ref in zip(models, target):
    for i in range(65):
        s = F(i, 64)
        a, b, c, t = metric(k, s)
        assert a > 0 and a**4 * (1/a)**4 == 1
        H = b/a**2
        dH = c/a**3 - 2*b**2/a**4
        # Friedmann-Gleichungen, 8 pi G = 1.
        rho = 3*H**2
        p = -2*dH-rho
        assert (dH + H**2) == -(rho + 3*p)/6
        if k is None:
            assert H == rho == p == 0 and t == s
            continue
        assert H == 1/(1+(1+k)*t)
        assert -(dH + H**2)/H**2 == k
        assert p == (2*k-1)*rho/3
        # Staubkomponente R und Vakuum V. Zwei Ableitungswege.
        R = -2*dH
        V = rho-R
        dR = -4*(1+k)**2/(1+(1+k)*t)**3
        dV = 2*(1-2*k)*H*dH
        assert R > 0 and V >= 0 and dR+dV == 6*H*dH
        assert dR+3*H*R == -dV
        assert (dV == 0) == (k == h)
    am, _, _, tm = metric(k, h)
    a1, _, _, t1 = metric(k, F(1))
    red, radar, g = am/metric(k, F(0))[0], t1/2, 2*(t1-tm)/t1
    assert (red, radar, g) == ref
    print('q', k, '1+z', red, 'radar', radar, 'G_echo', g)

# Kontrolle unabhängig von den beiden Potenzbeispielen.
for i in range(-100, 101):
    k = F(i, 10000)
    for t in (F(0), h, F(1)):
        H = 1/(1+(1+k)*t)
        R, V = 2*(1+k)*H**2, (1-2*k)*H**2
        if not t:
            assert R-2 == 2*k == 1-V
        assert R > 0 and V > 0 and R+V == 3*H**2
        assert -(R-2*V)/6 == -k*H**2
        assert -2*(1+k)*H*R+3*H*R == 2*(1+k)*H*V
print('PASS N92 N95-N97 | 3 x 65 background checks | 201 x 3 exchange checks | external only')
