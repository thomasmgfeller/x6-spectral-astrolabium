# SPDX-License-Identifier: Apache-2.0
"""N559–568. Labelled proposals, group orbits and exact load statistics."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb
import json

if not __debug__:
    raise SystemExit('Remove -O or -OO')

I = range(3)
E = list(product(I, repeat=2))
all_layers = [frozenset(e for i, e in enumerate(E) if mask >> i & 1)
              for mask in range(512)]
group = list(product(permutations(I), permutations(I), range(2)))
pairs = list(combinations(E, 2))


def profile(g, side):
    return tuple(sum(e[side] == i for e in g) for i in I)


def success(g):
    return bool(g) and all(len({e[s] for e in g}) == len(g) for s in range(2))


def kind(g):
    return '/'.join(sorted(''.join(map(str, sorted(profile(g, s), reverse=True)))
                           for s in range(2)))


def orbit(g):
    return {frozenset((a[e[s]], b[e[1-s]]) for e in g) for a, b, s in group}


def features(weights):
    out = Counter()
    for g, w in weights.items():
        out['size', len(g)] += w
        for s in range(2):
            out['side', s, profile(g, s)] += w
        for e in g:
            out['edge', e] += w
        for e, f in pairs:
            if e in g and f in g:
                out['two', e, f] += w
    return out


M, V, P, S = '111/111', '111/210', '210/210', '111/300'
sizes = Counter(map(len, all_layers))
wins = Counter(len(g) for g in all_layers if success(g))
assert sizes == {k: comb(9, k) for k in range(10)}
assert wins == {1: 9, 2: 18, 3: 6}
pool = set(all_layers)
classes = []
while pool:
    images = orbit(next(iter(pool)))
    assert images <= pool
    pool -= images
    classes.append(images)
assert len(classes) == 26
triples = Counter(kind(g) for g in all_layers if len(g) == 3)
assert triples == {M: 6, V: 36, P: 36, S: 6}
for c in classes:
    g = next(iter(c))
    if len(g) == 3:
        assert len(c) == triples[kind(g)]

base = {g: Q(2**(9-len(g)), 3**9) for g in all_layers}
obs = features(base)
assert sum(w * len(g) for g, w in base.items()) == 3
assert all(obs['edge', e] == Q(1, 3) for e in E)
assert all(obs['two', e, f] == Q(1, 9) for e, f in pairs)
for s in range(2):
    for d in product(range(4), repeat=3):
        a, b, c = (comb(3, x) * 2**(3-x) for x in d)
        assert obs['side', s, d] == Q(a*b*c, 3**9)


def check(t, expected_prob, expected_mean):
    law = {M: t, V: Q(4, 7)-2*t, P: Q(5, 14)+t, S: Q(1, 14)}
    weights = {g: obs['size', 3] * law[kind(g)] / triples[kind(g)]
               if len(g) == 3 else v for g, v in base.items()}
    assert min(weights.values()) >= 0 and sum(weights.values()) == 1
    assert all(len({weights[g] for g in c}) == 1 for c in classes)
    assert features(weights) == obs
    assert (weights == base) == (t == Q(1, 14))
    good = {g: w for g, w in weights.items() if success(g)}
    yes = sum(good.values())
    mean = sum(w*len(g) for g, w in good.items())
    assert yes == expected_prob and mean == expected_mean
    for s, i in product(range(2), I):
        assert sum(w*profile(g, s)[i] for g, w in good.items()) == mean/3
    triple_signal = sum(w for g, w in good.items() if len(g) == 3)
    assert triple_signal == t * obs['size', 3]
    return dict(triple_orbit_mass=law, accepted_nonempty=yes, accepted_size=mean,
                accepted_use_one_r=mean/3, accepted_three=triple_signal)


if __name__ == '__main__':
    results = dict(
        proposed_counts=[sizes[k] for k in range(10)],
        accepted_counts=[wins[k] for k in range(10)],
        orbit_counts=[sum(len(next(iter(c))) == k for c in classes) for k in range(10)],
        triple_counts=dict(triples),
        empty=obs['size', 0], three=obs['size', 3],
        low=check(Q(0), Q(512, 2187), Q(256, 729)),
        reference=check(Q(1, 14), Q(1664, 6561), Q(896, 2187)),
        high=check(Q(2, 7), Q(2048, 6561), Q(1280, 2187)))
    print(json.dumps(results, default=str, indent=2, sort_keys=True))
