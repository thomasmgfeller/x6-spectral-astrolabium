# SPDX-License-Identifier: Apache-2.0
"""N529–538. Exact orbit and marginal checks for the proposed layers."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
import json

if not __debug__:
    raise SystemExit("Remove -O or -OO")

I = range(3)
edges = tuple(product(I, repeat=2))
layers = tuple(combinations(edges, 3))
perms = tuple(permutations(I))


def degrees(layer, side):
    return ''.join(str(sum(e[side] == i for e in layer)) for i in I)


def kind(layer):
    return '/'.join(sorted(''.join(sorted(degrees(layer, s), reverse=True))
                           for s in range(2)))


def orbit(layer):
    return {tuple(sorted((a[e[s]], b[e[1-s]]) for e in layer))
            for a, b in product(perms, repeat=2) for s in range(2)}


tally = Counter(map(kind, layers))
M, V, P, S = '111/111', '111/210', '210/210', '111/300'
assert tally == {M: 6, V: 36, P: 36, S: 6}
for k in tally:
    pool = {g for g in layers if kind(g) == k}
    assert orbit(min(pool)) == pool


def describe(law, success):
    weights = {g: Q(law.get(kind(g), 0), tally[kind(g)]) for g in layers}
    assert sum(weights.values()) == 1 and min(weights.values()) >= 0
    single = [sum(w for g, w in weights.items() if e in g) for e in edges]
    adjacent, separate = [], []
    for e, f in combinations(edges, 2):
        out = adjacent if any(e[i] == f[i] for i in range(2)) else separate
        out.append(sum(w for g, w in weights.items() if e in g and f in g))
    assert single == [Q(1, 3)] * 9
    assert adjacent == [Q(1, 18)] * 18
    assert separate == [Q(1, 9)] * 18
    profiles = []
    for s in range(2):
        dis = Counter()
        for g, w in weights.items():
            if w:
                dis[degrees(g, s)] += w
        profiles.append(dict(dis))
    target = {''.join(p): Q(1, 12) for p in permutations('210')}
    target['111'] = Q(1, 2)
    assert profiles == [target, target]
    win = sum(w for g, w in weights.items()
              if all(len({e[s] for e in g}) == 3 for s in range(2)))
    assert win == success
    return dict(orbit_probability=law, win=win, local=profiles,
                single=single[0], adjacent=adjacent[0], separate=separate[0])


def reference():
    # N460. Enclose the stationary contribution before any proposal screening.
    q, r, L = Q(17, 10), Q(9, 5), Q(280576, 531)
    v0, v1 = Q('1.13025358'), Q('1.13025359')
    l0, l1 = Q('1.65467793'), Q('1.65467794')

    def a(l, v):
        return r*r - 9*q*q + 32*l*l - 16*v*v

    def b(l, v):
        return r - 9*q + 32*l - 16*v

    lo, hi = b(l0, v1), b(l1, v0)
    assert 8*r < lo < hi
    lower = Q(137, 2) + 2*(a(l0, v1) - hi*hi/8)
    upper = Q(137, 2) + 2*(a(l1, v0) - lo*lo/8)
    assert 43 < lower < upper < 44 < L/8
    return dict(mass=[lower, upper],
                action=[16 - 1024*(upper/L)**2, 16 - 1024*(lower/L)**2])


if __name__ == '__main__':
    data = dict(reference=reference(), proposals=len(layers), orbit_sizes=dict(tally),
                low=describe({V: 1}, 0),
                high=describe({M: Q(1, 2), P: Q(1, 2)}, Q(1, 2)))
    print(json.dumps(data, sort_keys=True, indent=2, default=str))
