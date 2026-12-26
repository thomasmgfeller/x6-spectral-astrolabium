# SPDX-License-Identifier: Apache-2.0
"""Unabhängige Zählung und volle Intervallrechnung, nur Standardbibliothek."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations
from math import factorial as fac, prod

V = tuple(range(6))
pairs = tuple(combinations(V, 2))
arms = tuple(permutations(V))
B, W, K, H2 = Q(1, 8), Q(493, 4096), 2048, Q(19, 3528)
times = (17, 32, 48, 56)
goal = tuple(3 * W * x for x in (-376, 512, -144, 8)) * 6


def arity():
    candidates = [m for r in range(10)
                  for m in combinations_with_replacement(range(1, 7), r)
                  if sum(531-19*x for x in m) == 3*493]
    assert all(len(m) == 3 and sum(m) == 6 for m in candidates)
    possible = [m for m in combinations_with_replacement(range(1, 7), 9)
                if sum(m) == 18 and sum(x*x for x in m) == 36]
    assert possible == [(2,)*9]
    print('sizes per arm', candidates, 'sizes per child', possible)


def rows(left=(3,)*6, i=0):
    if i == 6:
        yield ()
        return
    for js in combinations_with_replacement(range(i+1, 6), left[i]):
        rem = list(left)
        rem[i] = 0
        for j in js:
            rem[j] -= 1
        if min(rem) >= 0:
            for tail in rows(tuple(rem), i+1):
                yield tuple((i, j) for j in js) + tail


def rename(edges, p):
    return tuple(sorted((min(p[a], p[b]), max(p[a], p[b])) for a, b in edges))


def rank(edges):
    # Gauss über Q, keine Verwendung der Strukturformel.
    mat = [[Q(v in e) for e in edges] for v in V]
    r = 0
    for j in range(len(edges)):
        k = next((i for i in range(r, 6) if mat[i][j]), None)
        if k is None:
            continue
        mat[r], mat[k] = mat[k], mat[r]
        for i in range(r+1, 6):
            f = mat[i][j] / mat[r][j]
            mat[i] = [u-f*v for u, v in zip(mat[i], mat[r])]
        r += 1
    return r


def order(edges, root, clock=(64,)*9, backwards=False):
    # Explizite strikte Vorläufermasken. Keine Rekursion über Hasse-Kanten.
    n = root + 24
    t = [0]*root + list(times)*6 + list(clock[:len(edges)])
    total = len(t)
    names = list(range(total))
    if backwards:
        names.reverse()
    past = [0]*total
    block = [15 << (root+4*a) for a in V]
    for a in V:
        for j in range(4):
            past[root+4*a+j] = root | ((2**j-1) << (root+4*a))
    for i, (a, b) in enumerate(edges):
        past[n+i] = root | block[a] | block[b]
    masks = {names[i]: sum(1 << names[j] for j in range(total) if p >> j & 1)
             for i, p in enumerate(past)}
    future = {a: sum(1 << v for v in names if masks[v] >> a & 1) for a in names}
    u = dict(zip(names, t))
    D, dust, extra = total, Q(0), Q(0)
    force = dict.fromkeys(names, Q(0))
    for v, mask in masks.items():
        intervals = {a: (future[a] & mask).bit_count() for a in names if mask >> a & 1}
        c = {a: (1,-9,16,-8)[s] for a, s in intervals.items() if s < 4}
        D -= sum(c.values())
        F = 19 + H2*sum(x*(u[v]-u[a])**2 for a, x in c.items())
        weight = B
        if v in names[n:]:
            assert sorted(intervals.values()) == [0,0,1,1,2,2,3,3]+[8]*root
            assert F == -19 and K*(W-B) == F/2
            weight = W
            extra += K*(W-B)**2/2
        dust -= weight*F/2
        for a, x in c.items():
            force[a] += weight*x*(u[v]-u[a])
            force[v] -= weight*x*(u[v]-u[a])
    assert all(force[v] == 0 for v in names[n:])
    return (D, dust, extra), tuple(force[v] for v in names[:n])


def checks():
    arity()
    pool = list(rows())
    unvisited = set(pool)
    assert len(pool) == len(unvisited)
    refs = {}
    for root in (0, 1):
        _, old = order((), root)
        reaction = tuple(a+b for a, b in zip(old, (0,)*root+goal, strict=True))
        refs[root] = ((27+root, Q((-48796579,-57155363)[root],1204224),
                       Q(3249,16384)), reaction)
    stubs, simple, count = 0, Counter(), 0
    while unvisited:
        edges = min(unvisited)
        orbit = Counter(rename(edges, p) for p in arms)
        assert orbit.keys() <= unvisited
        unvisited.difference_update(orbit)
        count += 1
        f = prod(fac(x) for x in Counter(edges).values())
        size, aut = len(orbit), orbit[edges]
        assert size*aut == fac(6)
        for graph in orbit:
            for root in (0, 1):
                assert order(graph, root) == refs[root]
        for root in (0, 1):
            assert order(edges, root, backwards=True) == refs[root]
        number = size*fac(3)**6//f
        assert number*f == size*fac(3)**6
        stubs += number
        nullity = 9-rank(edges)
        print('rep', ' '.join(f'{a}{b}' for a,b in edges),
              'orbit', size, 'armAut', aut, 'posetAut', aut*f,
              'pairings', number, 'nullity', nullity)
        if f == 1:
            triangles = sum(set(combinations(tri, 2)) <= set(edges)
                            for tri in combinations(V, 3))
            simple[triangles] += size
            assert nullity == (4 if triangles == 0 else 3)
            loop = next(q for q in permutations(V, 4)
                        if all(tuple(sorted((q[j-1], q[j]))) in edges for j in range(4)))
            trial = [64]*9
            for j in range(4):
                trial[edges.index(tuple(sorted((loop[j-1], loop[j]))))] += (-1)**j
            for root in (0, 1):
                assert order(edges, root, trial) == refs[root]
                changed = order(edges, root, [65]+[64]*8)
                assert changed[0] == refs[root][0] and changed[1] != refs[root][1]
            print('triangles', triangles, 'cycle', loop, 'times', trial, 'single rejected')
    # Inklusion und Exklusion für Paarungen ohne innere Paare.
    from math import comb
    assert stubs == sum((-3)**j*comb(6,j)*prod(range(1,18-2*j,2)) for j in range(7))
    assert simple == {0:10, 2:60}
    print('labelled', len(pool), 'orbits', count, 'pairings', stubs)
    probs = (Q(70,len(pool)), Q(2,count), Q(70*fac(3)**6,stubs))
    assert len(set(probs)) == 3
    print('P(simple) labelled, orbits, pairings', *probs)
    print('PASS | internal check | fixed terminal data | P3 HOLD')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('assertions required')
    checks()
