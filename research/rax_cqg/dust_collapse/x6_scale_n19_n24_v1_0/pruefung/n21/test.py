# SPDX-License-Identifier: Apache-2.0
"""N21. Incidence test and independent metric control, exact enclosures."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
from math import isqrt
from pathlib import Path
import runpy

if not __debug__:
    raise SystemExit("Run without -O")
here = Path(__file__).resolve().parent
assert sha256((here / 'Plan.md').read_bytes()).hexdigest() == 'cd8ed4218c598ab9188bb1b53258081ec0c35b02f88090b6b69aa051ae0a1795'
n15 = runpy.run_path(str(here.parent / 'ref/n15/test.py'))


def connected(G):
    if not G:
        return False
    seen = set()
    stack = [next(iter(G))]
    while stack:
        x = stack.pop()
        if x not in seen:
            seen.add(x)
            stack.extend(G[x] - seen)
    return len(seen) == len(G)


def tangent(G, strict):
    inside = {i for i in G if (len(G[i]) > 2 if strict else len(G[i]) != 2)}
    cut = {frozenset((i, j)) for i in inside for j in G[i] - inside}
    degree = Counter(i for e in cut for i in e)
    T = {e: {f for f in cut if f != e and f & e} for e in cut}
    # Independent test of the link decomposition in the cut incidence graph.
    for e in T:
        a, b = e
        A, B = ({f for f in T[e] if i in f} for i in (a, b))
        assert (len(A), len(B)) == (degree[a]-1, degree[b]-1)
        assert not A & B and A | B == T[e]
        for S in (A, B):
            assert all(T[f] & T[e] == S - {f} for f in S)
    return T, max(degree.values(), default=0)


def sphere(T):
    # In a clique complex the link of x is the clique complex induced on N(x).
    links = [{v: T[v] & N for v in N} for N in T.values()]
    circles = [len(L) >= 4 and connected(L) and all(len(L[i]) == 2 for i in L)
               for L in links]
    edges = sum(map(len, T.values())) // 2
    faces = sum(sum(map(len, L.values())) for L in links) // 6
    return connected(T) and all(circles) and len(T)-edges+faces == 2, sum(circles)


def geometry():
    V = tuple(product(range(3), (-1, 1)))
    T = {i: {j for j in V if i[0] != j[0]} for i in V}
    edges = {frozenset((i, j)) for i in T for j in T[i]}
    faces = [f for f in combinations(V, 3) if all(j in T[i] for i, j in combinations(f, 2))]
    assert (len(V), len(edges), len(faces)) == (6, 12, 8)
    assert sphere(T) == (True, 6)
    for v in (3, 4):
        assert sphere({i: set(range(v)) - {i} for i in range(v)}) == (False, 0)
    return V, edges, faces


def read_cuts():
    groups = [Counter(), Counter()]
    print('m d | pro Höhe Randzahl.maximaler_Schnittgrad | !=2 dann >2')
    for m in n15['sizes']:
        for d in range(m-3):
            C = n15['history'](n15['seed'](m, d))
            rel = {x: -x-1 for x in C}
            H = {rel[x]: {rel[i] for i in C[x]} for x in reversed(C)}
            original = n15['recover'](C)
            renamed = n15['recover'](H)
            assert len(original) == 6
            row = []
            for strict, stats in enumerate(groups):
                entries = []
                for G, Gr in zip(original, renamed, strict=True):
                    T, D = tangent(G, strict)
                    U, Dr = tangent(Gr, strict)
                    def rename(e):
                        return frozenset(rel[i] for i in e)
                    assert D == Dr and U == {rename(e): {rename(f) for f in T[e]} for e in T}
                    assert sphere(T) == (False, 0)
                    assert (D >= 4) == any(all(y in T[x] for x, y in combinations(V, 2))
                                           for V in combinations(T, 4))
                    if d == 0:
                        assert not T
                    stats[D] += 1
                    entries.append(f'{len(T)}.{D}')
                row.append(' '.join(entries))
            print(m, d, '|', ' | '.join(row))
    for label, stats in zip(('!=2', '>2'), groups):
        assert sum(stats.values()) == 1008
        print(label, 'maximum cut degree counts', sorted(stats.items()),
              'K4', sum(v for k, v in stats.items() if k >= 4), 'spheres 0')


def root(x, upper=False):
    assert x >= 0
    s = 10**18
    n = isqrt(int(x*s*s))
    return Q(n + int(upper and n*n < x*s*s), s)


def arctan_bounds(k):
    def series(n):
        return sum(Q((-1)**i, (2*i+1)*k**(2*i+1)) for i in range(n))
    return series(16), series(17)


a, b = arctan_bounds(5)
c, d = arctan_bounds(239)
pi_lo, pi_hi = 16*a-4*d, 16*b-4*c
assert 3 < pi_lo < pi_hi < 4 and pi_hi - pi_lo < Q(1, 10**18)


def radius(A, upper=False):
    return root(A / (4*(pi_lo if upper else pi_hi)), upper)


def gram(x, y, z):
    return (4*x*y - (x+y-z)**2)/Q(16)


def read_area(faces, data, err):
    lo = hi = Q(0)
    for f in faces:
        D = [data[frozenset(e)] for e in combinations(f, 2)]
        X, Y = [x-err for x in D], [x+err for x in D]
        if min(X) <= 0 or any(sum(X)-X[i] <= Y[i] for i in range(3)) or gram(*X) <= 0:
            raise ValueError('outside certified acute domain')
        lo += root(gram(*X))
        hi += root(gram(*Y), True)
    return lo, hi, radius(lo), radius(hi, True)


def dot(u, v):
    return sum(x*y for x, y in zip(u, v, strict=True))


def diff(u, v):
    return tuple(x-y for x, y in zip(u, v, strict=True))


def cross_area(faces, P):
    lo = hi = Q(0)
    for i, j, k in faces:
        v, w = diff(P[j], P[i]), diff(P[k], P[i])
        n = [v[a]*w[b]-v[b]*w[a] for a, b in ((1, 2), (2, 0), (0, 1))]
        lo += root(Q(dot(n, n), 4))
        hi += root(Q(dot(n, n), 4), True)
    return lo, hi


def shown(x, upper):
    s = 10**8
    n = -(-x*s // 1) if upper else x*s // 1
    return f'{n//s}.{n%s:08d}'


def control():
    V, E, F = geometry()
    try:
        read_area([(0, 1, 2)], {frozenset(e): q for e, q in zip(combinations(range(3), 2),
                                                              (1, 1, 4))}, Q(0))
    except ValueError:
        pass
    else:
        raise AssertionError('degenerate triangle accepted')
    print('axes | squared edges | error | area lower upper | equivalent radius lower upper')
    for err in (Q(1, 100), Q(1, 10)):
        samples = []
        for axes in ((1, 2, 2), (2, 2, 2)):
            P = {(i, sign): tuple(sign*v if j == i else 0 for j, v in enumerate(axes))
                 for i, sign in V}
            data = {}
            for e in E:
                u, v = e
                w = diff(P[u], P[v])
                data[e] = dot(w, w)
            L, H = cross_area(F, P)
            box = read_area(F, data, err)
            assert box[0] <= L <= H <= box[1] and box[2] <= radius(L) <= radius(H, True) <= box[3]
            scaled = read_area(F, {e: 4*x for e, x in data.items()}, 4*err)
            for x, y, factor in zip(box, scaled, (4, 4, 2, 2)):
                assert abs(y-factor*x) < Q(1, 10**15)
            samples.append(box)
            print(axes, sorted(Counter(data.values()).items()), err,
                  *(shown(x, i%2) for i, x in enumerate(box)))
        assert samples[0][1] < samples[1][0] and samples[0][3] < samples[1][2]


if __name__ == '__main__':
    read_cuts()
    control()
    print('PASS N21 | 2016 cuts | 4 conditional metric controls | P3 HOLD')
