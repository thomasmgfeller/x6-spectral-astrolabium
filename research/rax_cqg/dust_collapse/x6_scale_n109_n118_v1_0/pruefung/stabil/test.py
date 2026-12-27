# SPDX-License-Identifier: Apache-2.0
"""N112. Exact finite forcing tests for one uncoupled arm of N102."""
from fractions import Fraction as F
from itertools import product


def convolution(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for j, u in enumerate(a):
        for k, v in enumerate(b):
            c[j + k] += u * v
    return c


def twice_hessian():
    # Interior on a uniform arm. Local column ordered newest to oldest.
    c = [1, -9, 16, -8]
    d = range(1, 5)
    u2 = 137 + 2 * sum(c[i-1] * i**2 for i in d)
    assert u2 == 99
    g = [sum(c[i-1]*i for i in d)] + [-c[i-1]*i for i in d]
    # 4 gg' + 2U K, by displacement in the translation invariant sum.
    K = [2*sum(c)] + [-v for v in c]
    row = [4*sum(g[i]*g[i+j] for i in range(5-j)) + u2*K[j]
           for j in range(5)]
    assert row == [14616, -9767, 3315, -1520, 664]
    return row[:0:-1] + row


def check_factor(q):
    assert q[-1] % 7 and len(q) == 7
    count = 0
    for degree in (1, 2, 3):
        for coefs in product(range(7), repeat=degree):
            b = list(coefs) + [1]
            a = q.copy()
            for k in range(6-degree, -1, -1):
                u = a[k+degree]
                for i, v in enumerate(b):
                    a[k+i] = (a[k+i] - u*v) % 7
            assert not any(a[degree:]) and any(a[:degree])
            count += 1
    assert count == 399
    print('F7 monic divisors of degrees 1..3:', 0, 'of', count)


def solve(p, n):
    # p[0] = p_1, responses start at A5. Tail of p is zero.
    x = []
    for m in range(n):
        v = p[m] if m < len(p) else 0
        x.append((F(2*v)-sum(D[k]*x[m-k] for k in range(1, min(m, 8)+1)))/D[0])
    return x


D = twice_hessian()
Q = [664, -192, 2267, -5041, 2267, -192, 664]
for s in map(F, range(1, 8)):
    y = s + 1/s
    assert sum(a*s**j for j, a in enumerate(Q)) == s**3*(664*y**3-192*y**2+275*y-4657)
assert 384**2 < 4*1992*275 and 664-192+275-4657 < 0 < sum(Q) == 437
B = convolution([1,-1], Q)
assert D == convolution([1,-1], B)
print('2H coefficients:', *D)
check_factor(Q)
print('shortest bounded pulse (unnormalized):', *B)
n = 96
for length, numerator in enumerate(([1], Q, B, D)):
    p = [F(a, numerator[0]) for a in numerator]
    r = solve(p, n)
    assert r[0] == F(1,332)
    if length == 0:
        peak = max(map(abs, r[:32]))
        loc = list(map(abs, r)).index(peak) + 5
        assert 85379950 < peak < 85379951
        print('unit impulse, A5..A36, peak index and floor:', loc, int(peak))
    elif length == 1:
        assert r == [F(i+1,332) for i in range(n)]
    elif length == 2:
        assert r == [F(1,332)]*n
    else:
        assert r == [F(1,332)] + [0]*(n-1)
# Arbitrary finite input shaped by the two filters.
v = [F(2,3), 0, -2, F(9,7), 1]
for f in (B, D):
    p = convolution(v, [F(a,664) for a in f])
    r = solve(p, n)
    u = v + [0]*(n-len(v))
    assert r == [(sum(u[:i+1]) if f==B else u[i])/F(332) for i in range(n)]


def finite_pulse(delta):
    # Full normalized gradient for rows A1..A9, uniform stem tail.
    c = [1, -9, 16, -8]
    def time(j):
        return j + delta*(j == 5)
    p = [F(0)]*10
    for j in range(1,14):
        g = [c[i-1]*(time(j)-time(j-i)) for i in range(1,5)]
        U = F(137,2)+sum(a*(time(j)-time(j-i)) for i,a in enumerate(g,1))
        assert 0 < U < 51
        if j <= 9:
            p[j] += U*sum(g)
        for i, a in enumerate(g,1):
            if 1 <= j-i <= 9:
                p[j-i] -= U*a
        if j >= 5:
            assert 8*U - 2*g[3]*sum(g) > 0
    return p[1:]


e = F(1,256)
assert 8*(F(99,2)-198*e-34*e**2) - 2*(32+8*e)*(1+34*e) > 300
assert finite_pulse(F(0)) == [0]*9
for t in (e, e/3, -e/5):
    a, b = finite_pulse(t), finite_pulse(-t)
    c, d = finite_pulse(t/2), finite_pulse(-t/2)
    assert sum(a)==sum(b)==0 and all(a) and all(b)
    assert [ (8*(u-v)-(w-z))/(6*t) for u,v,w,z in zip(c,d,a,b)] == [F(i,2) for i in D]
    assert a != [t*F(i,2) for i in D]
print('nonlinear single-site excursion, delta=1/256, normalized loads:', *finite_pulse(e))
print('PASS N112 | exact rational forcing | 8 positions bounded, 9 for return (linear) | N102 only')
