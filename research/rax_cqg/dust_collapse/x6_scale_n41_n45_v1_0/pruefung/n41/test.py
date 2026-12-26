# SPDX-License-Identifier: Apache-2.0
"""N41. Exact checks for the open four-site window and two different actions."""
from fractions import Fraction as Q
from itertools import product

K = tuple(map(Q, (-8, 16, -9, 1)))
L = (-Q(1), -Q(1, 2), Q(0), Q(3, 2))
R = (-Q(19, 16), Q(0), Q(0), Q(0))
T = tuple(map(Q, range(4)))
P = tuple(Q(i, 8) for i in (32, -16, 2, 1))
I = range(4)
E = [tuple(Q(i == j) for i in range(8)) for j in range(8)]


def dot(a, b):
    assert len(a) == len(b)
    return sum(x*y for x, y in zip(a, b))


def det(a):
    if not a:
        return Q(1)
    return sum((-1)**i * v * det([r[:i]+r[i+1:] for r in a[1:]])
               for i, v in enumerate(a[0]) if v)


def omega(a, b):
    return dot(a[:4], b[4:]) - dot(a[4:], b[:4])


def step(k, t, p):
    assert all(t[i] < t[i+1] for i in range(3))
    if k == R:
        y = t[0]+4
    else:
        assert sum(k) == 0
        y = (19 + dot(k, [x*x for x in t])) / (2*dot(k, t))
    assert y > t[-1]
    d = [y-x for x in t]
    g = [c*x for c, x in zip(k, d)]
    assert 19 + dot(d, g) == 0
    w = -p[0]/g[0]
    assert 0 < w < 1
    u = t[1:]+(y,)
    q = tuple(p[i]+g[i]*w for i in (1, 2, 3))+(-w*sum(g),)
    assert sum(q) == sum(p) and dot(u, q)-dot(t, p) == 19*w
    a = tuple(x/sum(g) for x in g)
    assert sum(a) == 1
    assert tuple(q[-1]*a[i]+(q[i-1] if i else 0) for i in I) == p

    def tangent(v):
        h, r = v[:4], v[4:]
        dy = dot(a, h)
        dg = [k[i]*(dy-h[i]) for i in I]
        dw = -(r[0]+w*dg[0])/g[0]
        dq = tuple(r[i]+w*dg[i]+dw*g[i] for i in (1, 2, 3))
        dq += (-w*sum(dg)-dw*sum(g),)
        # Differentiate D^T q = p using the implicit second derivative of y.
        for j in I:
            da = -sum(k[i]*(dy-h[i])*(a[j]-(i == j)) for i in I)/sum(g)
            assert r[j] == (dq[j-1] if j else 0)+a[j]*dq[-1]+q[-1]*da
        assert sum(dq) == sum(r)
        return h[1:]+(dy,)+dq

    return u, q, tangent, a


def check(k, t, p):
    u, q, f, a = step(k, t, p)
    columns = list(map(f, E))
    assert all(omega(x, y) == omega(i, j) for x, i in zip(columns, E)
               for y, j in zip(columns, E))
    assert det([v[:4] for v in columns[:4]]) == -a[0]
    assert det([v[4:] for v in columns[4:]]) == -1/a[0]
    translation = (Q(1),)*4+(Q(0),)*4
    assert f(translation) == translation
    move = lambda z: tuple(x+7 for x in z)
    assert step(k, move(t), p)[:2] == (move(u), q)
    return u, q, f, a


def perturb(i, offset):
    return tuple(t+offset*(i == j) for j, t in enumerate(T))


def gaps(t):
    return tuple(t[i+1]-t[i]-1 for i in range(3))


def norm(z):
    return max(map(abs, z))


u, q, f, a = check(K, T, P)
assert q == P and a == (32, -48, 18, -1)
assert f((Q(0),)*4+P) == (Q(0),)*4+P
for i, s in product(I, (-1, 1)):
    check(K, perturb(i, Q(s, 1000)), P)
for z in map(Q, range(-2, 3)):  # Five values determine a quartic.
    assert z**4-dot(a, [z**i for i in I]) == (z-1)*(z**3+2*z**2-16*z+32)
print('K | 9 full differentials | det clock -32 | det covector -1/32')

radius = Q(1, 32)
rho = (38+radius*dot(list(map(abs, K)), (16, 9, 4, 1)))/64
assert rho == Q(1525, 2048) < Q(3, 4)
for e in product((-radius, Q(0), radius), repeat=4):
    x, y, z, h = e
    D = [sum(e[i:]) for i in I]
    distances = [4-i+D[i] for i in I]
    quadratic = dot(K, [v*v for v in D])
    assert 19+dot(K, [v*v for v in distances]) == -64*x+32*y-4*z-2*h+quadratic
    assert abs(quadratic) <= 309*norm(e)**2
for i, s in product(I, (-1, 1)):
    t, p = perturb(i, Q(s, 10**8)), P
    initial = norm(gaps(t))
    for _ in range(3):
        before = gaps(t)
        t, p = step(K, t, p)[:2]
        assert abs(before[0]) <= rho*norm(gaps(t)) <= rho*radius
    assert initial <= rho*norm(gaps(t))
    print('K | clock', i, 'sign', s, '| floor of 3-step gain', norm(gaps(t))//initial)
print('K | expansion identity 81 points | inverse tube bound', rho)

p = tuple(Q(i, 16) for i in (8, 11, 11, 8))
u, q, f, a = check(L, T, p)
assert q == p and a == (1, Q(3, 8), 0, -Q(3, 8))
for z in map(Q, range(-2, 3)):
    assert z**4-dot(a, [z**i for i in I]) == (z*z-1)*(z*z+Q(3, 8)*z+1)
v = tuple(map(Q, (1, -1, 1, -1)))
direction = v+(Q(0),)*4
for n in range(1, 33):
    direction = f(direction)
    assert direction[:4] == tuple((-1)**n*x for x in v)
    assert dot(v, direction[4:]) == (-1)**(n+1)*Q(n, 2)
print('L | alternating tangent, 32 steps | projected covector', dot(v, direction[4:]))

for signs in product((-1, 1), repeat=8):
    t = tuple(T[i]+Q(signs[i], 16) for i in I)
    p = tuple(Q(19+signs[4+i], 32) for i in I)
    origin = t, p
    for _ in I:
        t, p = step(R, t, p)[:2]
    assert p == origin[1] and t == tuple(x+4 for x in origin[0])
check(R, T, (Q(19, 32),)*4)
print('R | 256 corners x 4 steps | exact return modulo time translation')
print('PASS N41 | fixed chain | L and R are changed actions | P3 HOLD')
