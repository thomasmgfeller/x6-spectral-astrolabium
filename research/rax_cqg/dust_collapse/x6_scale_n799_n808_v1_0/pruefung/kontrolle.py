# SPDX-License-Identifier: Apache-2.0
"""N800–801. Independent enumeration by partial bijections and endpoint norms."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial
import json

if not __debug__:
    raise SystemExit('Run without -O')

SIDE = range(3)
CELLS = tuple(product(SIDE, repeat=2))
LIMIT = 37


def states():
    # Select the available branches. Their complements have one more previous use.
    for m in range(LIMIT):
        for n in range(1, 4):
            for left, right in product(combinations(SIDE, n), repeat=2):
                yield m, left, right, tuple(m + (i not in s)
                                           for s in (left, right) for i in SIDE)
    yield LIMIT, (), (), (LIMIT,)*6


def allowed(left, right):
    # Construct the legal proposals positively, as all nonempty partial bijections.
    return {frozenset(zip(a, b)) for k in range(1, len(left)+1)
            for a in combinations(left, k) for b in permutations(right, k)}


def proposals():
    for k in range(10):
        for edges in combinations(CELLS, k):
            d = tuple(sum(e[j] == i for e in edges)
                      for j in (0, 1) for i in SIDE)
            yield k, frozenset(edges), d


def norm2(x):
    return sum(c*c for c in x)


def capacity_polynomial():
    # A second count of eligible endpoint sizes, by adding one row at a time.
    by_k = [0]*10
    for m in range(34, LIMIT):
        for n in range(1,4):
            caps = [LIMIT-m-(i>=n) for i in SIDE]
            poly = Counter({(0,0,0):1})
            for cap in caps:
                nxt = Counter()
                for a, count in poly.items():
                    for row in product(range(2), repeat=3):
                        b = tuple(y+x for x,y in zip(a,row))
                        if sum(row)<=cap and all(y<=c for y,c in zip(b,caps)):
                            nxt[b] += count
                poly = nxt
            for b,count in poly.items():
                if sum(b):
                    by_k[sum(b)] += comb(3,n)**2*count
    # For m below 34 even three additional uses per branch fit. Halt adds none.
    return [v+34*19*comb(9,k) if k else 0 for k,v in enumerate(by_k)]


def main():
    s, p = list(states()), list(proposals())
    assert len(s) == len({z for _,_,_,z in s}) == 704
    assert len(p) == len({g for _,g,_ in p}) == 512
    by_k, down_k = [0]*10, [0]*10
    empty = overload = down_fp = down_fn = equal = eq_fp = eq_fn = 0
    cross_sum = excess_sum = 0
    for m, left, right, z in s:
        legal = allowed(left, right)
        n = len(left)
        assert len(legal) == sum(comb(n,k)**2*factorial(k) for k in range(1,n+1))
        assert sum(z[:3]) == sum(z[3:])
        start = norm2(z)
        for k, g, d in p:
            ref = g in legal
            by_k[k] += ref
            end = tuple(a+b for a,b in zip(z,d))
            over = max(end) > LIMIT
            empty += (k == 0)
            overload += over
            diff = norm2(end)-start
            assert diff%2 == 0
            cross = diff//2-k
            excess = cross-2*m*k
            cross_sum += cross
            excess_sum += excess
            assert excess >= 0
            # On the held endpoint model only: delta W = k*alpha + beta*diff/2.
            # Input inequalities certified separately: alpha < -620 and 0 < beta < 2.
            assert 0 <= diff <= (2*LIMIT+3)*2*k
            down = bool(k) and not over and -620*k+diff < 0
            match = bool(k) and not over and diff == 2*k*(2*m+1)
            down_k[k] += down
            equal += match
            down_fp += down and not ref
            down_fn += ref and not down
            eq_fp += match and not ref
            eq_fn += ref and not match

    # Over all proposals a given branch has 3*256 incidences, 3*128 internal pairs.
    assert cross_sum == sum(768*sum(z)+6*384 for _,_,_,z in s)
    assert excess_sum == cross_sum-sum(2*m*9*256 for m,_,_,_ in s)
    for k in (1,2,3):
        assert by_k[k] == LIMIT*sum(comb(3,n)**2*comb(n,k)**2*factorial(k)
                                    for n in range(k,4))
    cases, accepted, downhill = len(s)*len(p), sum(by_k), sum(down_k)
    assert down_k == capacity_polynomial()
    assert cases == empty+overload+downhill
    assert eq_fp == eq_fn == down_fn == 0 and down_fp > 0
    print(json.dumps(dict(states=len(s), cases=cases, accepted=accepted,
                          rejected=cases-accepted, empty=empty, overload=overload,
                          downhill=downhill, downhill_fp=down_fp, downhill_fn=down_fn,
                          equality=equal, equality_fp=eq_fp, equality_fn=eq_fn,
                          sum_cross=cross_sum, sum_excess=excess_sum,
                          accepted_by_k=by_k, downhill_by_k=down_k),
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
