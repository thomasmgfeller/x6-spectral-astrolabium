# SPDX-License-Identifier: Apache-2.0
"""N99–N107, conditional diamond statistics. All times in conformal units."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb


def deriv(a):
    return [i * a[i] for i in range(1, len(a))]


def bernstein(a):
    n = len(a) - 1
    return [sum(a[k] * Q(comb(i, k), comb(n, k)) for k in range(i + 1))
            for i in range(n + 1)]


def integral(a, l, r):
    return sum(c * (r**i - l**i) / i for i, c in enumerate(a, 1))


def val(a, x):
    return sum(c * x**i for i, c in enumerate(a))


def weigh(a, b):
    c = [Q(0)] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i+j] += u*v
    return c


def diamond(a, b, base, h=Q(1, 8), eps=Q(0)):
    """E N / ((2 pi/3) * s**4) at density one. Direct piecewise integration."""
    c, s = (a+b)/2, (b-a)/2
    knots = sorted({a, b, c} | {x for x in [-h, Q(0), h] if a < x < b})
    area = Q(0)
    for l, r in zip(knots, knots[1:]):
        f = list(base) + [Q(0)] * (len(P)-len(base))
        if l >= -h and r <= h:
            for k, v in enumerate(P):
                f[k] += eps*h*h*v*((-1 if r <= 0 else 1)/h)**k
        ray = [-a, 1] if r <= c else [b, -1]
        area += integral(weigh(f, weigh(ray, weigh(ray, ray))), l, r)
    return 2*area/s**4


def q(A, B, C):
    return 4*(1-A*C/B**2)


P = [Q(0)]*6 + [Q((-1)**j * comb(7, j), 360) for j in range(8)]
for _ in range(4):
    P = deriv(P)
assert P[:3] == [0, 0, 1]
for j in range(4):
    assert integral([Q(0)]*j+P, Q(0), Q(1)) == 0
a = P
for limit in [Q(1,6), Q(5,2), 40]:
    assert val(a, Q(1)) == 0
    assert max(map(abs, bernstein(a))) == limit
    a = deriv(a)
print("half-moments 0..3 vanish | Bernstein bounds 1/6, 5/2, 40")

cases = 0
for A in (1, 2, 3):
    for B in (-1, 0, 1):
        for C in (-1, 0, 1):
            for t in [Q(1,4), Q(1,8), Q(1,16)]:
                means = [diamond((i-1)*t, (i+1)*t, [A, B, Q(C,2)]) for i in (-1,0,1)]
                u, v, w = means
                cc = (u+w-2*v)/t**2
                assert (v-cc*t**2/30, (w-u)/(2*t), cc) == (A, B, C)
                if B == C == 0:
                    assert means == [A]*3
                cases += 1
print("quadratic inversions", cases, "| constant cases included")

base = [1, 1, Q(1,2)]
for h, e in [(Q(1,8), Q(1,16)), (Q(1,256), Q(1,1024))]:
    marks = [2*i*h for i in range(-2,3)]
    assert 1-4*h-e*h*h/6 > 0 and 1-4*h-e*h*Q(5,2) > 0
    if e == Q(1,1024):
        assert 4*h+8*h*h+e*h*h/6 < Q(1,50)
        assert 4*h+e*h*Q(5,2) < Q(1,50)
        assert -Q(1,2) < q(Q(51,50), Q(49,50), 1+40*e)
        assert q(Q(49,50), Q(51,50), 1-40*e) < Q(1,2)
    pairs = list(combinations(marks, 2))
    for a,b in pairs:
        assert len({diamond(a,b,base,h,s) for s in (e,0,-e)}) == 1
    for mask in range(1, 1 << len(pairs)):
        selected = [p for i,p in enumerate(pairs) if mask & (1 << i)]
        a, b = max(p[0] for p in selected), min(p[1] for p in selected)
        assert a >= b or (a,b) in pairs
    qs = [q(Q(1), Q(1), 1+2*s*P[2]) for s in (e,-e)]
    assert qs == [-8*e, 8*e]
    print("h", h, "| 10 equal means, 1023 intersections | q at 0", *qs)
    for x in [Q(1,j) for j in range(1,9)]:
        gap = diamond(-x*h,x*h,base,h,e) - diamond(-x*h,x*h,base,h,-e)
        assert gap == 2*e*h*h*x*x*(1-x)**7/15
        if x == Q(1,2):
            print("extra central mean gap (normalized)", gap)
assert (1-Q(100,3)*Q(1,8)**3)/2 == Q(359,768)
print("PASS | reference Poisson models only | error lower bound at n=100: 359/768")
