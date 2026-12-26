# SPDX-License-Identifier: Apache-2.0
"""Exact cycle laws. Independent check of two optional local extensions."""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import prod
from pathlib import Path

if not __debug__:
    raise SystemExit('Use python3 -IBS test.py')
assert sha256(Path(__file__).with_name('Plan.md').read_bytes()).hexdigest() == '7647a8f8ab6ba9ec4eb6007525232592cd9b4e12fca623aed358ae907dc554c8'
V = range(4)
D = tuple((sign, k) for sign in [-1, 1] for k in V)
single = (1,)*4
vac = (F(0),)*4


def unit(*x):
    return tuple(F(v, sum(x)) for v in x)


def perm(x, sign, shift, edge=False):
    return tuple(x[(sign*i + shift - int(edge and sign < 0)) % 4] for i in V)


def coin(a, b, rule):
    if not a+b or rule == 0:
        return 0, 1
    u = a.numerator*b.denominator
    v = b.numerator*a.denominator
    return (4*u*v, (u+v)**2) if rule == 1 else ((u-v)**2, (u+v)**2)


def split(x, m):
    # One value per child of edge i = (i, i+1 modulo four).
    shares = tuple(x[i]/(m[i-1]+m[i]) for i in V)
    y = tuple(shares[i]+shares[(i+1)%4] for i in V)
    assert all(shares[i]*(m[i-1]+m[i]) == x[i] for i in V)
    assert sum(v*c for v, c in zip(y, m)) == sum(x)
    return y


def law(x, rule):
    terms = [coin(x[i], x[(i+1)%4], rule) for i in V]
    den = prod(d for _, d in terms)
    result = {}
    for m in product((1, 2), repeat=4):
        w = prod(n if c == 2 else d-n for (n, d), c in zip(terms, m))
        if w:
            assert w > 0
            split(x, m)
            result[m] = F(w, den)
    assert sum(result.values()) == 1
    for i in V:
        assert sum(v for m, v in result.items() if m[i] == 2) == F(*terms[i])
    return result


def checked(x, rule):
    p = law(x, rule)
    for g in D:
        z = perm(x, *g)
        assert law(z, rule) == {perm(m, *g, edge=True): v for m, v in p.items()}
        for m in p:
            assert perm(split(x, m), *g, edge=True) == split(z, perm(m, *g, edge=True))
    return p


def quotient(p):
    result = defaultdict(F)
    for m, v in p.items():
        result[min(perm(m, *g, edge=True) for g in D)] += v
    return dict(result)


def mean(p):
    return sum(v*sum(m) for m, v in p.items())


def distance(p, q):
    return sum(abs(p.get(m, 0)-q.get(m, 0)) for m in p.keys() | q.keys())/2


a, b = unit(1, 1, 2, 2), unit(1, 2, 1, 2)
r, s = unit(1, 2, 3, 4), unit(*(F(1, i+1) for i in V))
assert all(perm(r, *g) != s for g in D)
for rule in [0, 1, 2]:
    p, q = checked(a, rule), checked(b, rule)
    raw, coarse = distance(p, q), distance(quotient(p), quotient(q))
    assert raw >= coarse
    assert (coarse > 0) == bool(rule)
    print('rule', rule, 'mean A/B', mean(p), mean(q), 'TV fixed/orbit', raw, coarse)
    g = checked(r, rule)
    assert g == checked(s, rule) and g[single] > 0
    u, v = (checked(split(z, single), rule) for z in (r, s))
    assert (mean(u) != mean(v)) == bool(rule)
    print('inverse first TV 0, P(single)', g[single], 'conditional means', mean(u), mean(v),
          'TV fixed/orbit', distance(u, v), distance(quotient(u), quotient(v)))
    values = []
    for x in [unit(1, 0, 1, 0), unit(1, 0, 0, 1)]:
        l = checked(x, rule)
        assert len(l) == 1
        m, = l
        values.append((m[0], split(x, m)[0]))
    assert values[0][0] == values[1][0]
    assert (values[0][1] != values[1][1]) == bool(rule)
    print('pair 01 multiplicity', values[0][0], 'charge per child', *[v for _, v in values])
    h = checked(vac, rule)
    assert h == {single: F(1)}
    for x in (a, b):
        assert checked(tuple(t/10**12 for t in x), rule) == law(x, rule)
        delta = distance(law(x, rule), h)
        assert (delta > 0) == bool(rule)
        print('TV to vacuum', delta)
print('PASS | C4 pair laws | internal checks of added rules only | P3 HOLD')
