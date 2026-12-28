# SPDX-License-Identifier: Apache-2.0
"""N359–368. Exhaustive word and graph checks, no sampling."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, factorial, lcm

def valid(word):
    k = len(word)
    nei = [set() for _ in word]
    for i, j in combinations(range(k), 2):
        if abs(word[i] - word[j]) == 1:
            nei[i].add(j)
            nei[j].add(i)
    if max(map(len, nei)) > 2:
        return False
    seen = {0}
    todo = [0]
    while todo:
        for v in nei[todo.pop()]:
            if v not in seen:
                seen.add(v)
                todo.append(v)
    return len(seen) == k

def shape(word):
    return tuple(sorted(Counter(word).values()))

def laws(k):
    single = (1,)*k
    yield 'iid', None, 3, F(factorial(k), k**k)
    yield 'high2', {(k,): F(1,k), single: F(k-1,k)}, 2, F(k-1,k)
    lo = Counter()
    for r in ((k-1)//2, k//2):
        lo[(1,)*(k-2*r) + (2,)*r] += F(1,2)
    yield 'low2', lo, 2, F(0)
    if k % 6 == 0:
        p = F(2*(k-1), k**2)
        q = F((k-1)*(k-2), 2*k**2)
        yield 'high3', {single: 1-p-q, (2,)*(k//2): p, (3,)*(k//3): q}, 3, 1-p-q

def test(k):
    rows = []
    sizes = Counter()
    for w in product(range(k), repeat=k):
        s = shape(w)
        win = valid(w)
        assert win == (len(s) == k)
        sizes[s] += 1
        rows.append((w, s, win))
    assert sizes[(1,)*k] == factorial(k)
    for name, law, degree, expected in laws(k):
        if law is None:
            law = {s: F(count,k**k) for s,count in sizes.items()}
        weight = {s: prob / sizes[s] for s,prob in law.items()}
        unit = lcm(*(x.denominator for x in weight.values()))
        mult = {s: int(unit*w) for s,w in weight.items()}
        total = wins = triples = edges = support = 0
        tables = {indices: Counter() for indices in combinations(range(k), degree)}
        for w,s,win in rows:
            n = mult.get(s,0)
            if not n:
                continue
            assert n > 0 and F(n,unit) == weight[s]
            support += 1
            total += n
            wins += n*win
            triples += n*(w[0] == w[1] == w[2])
            edges += n*sum(abs(a-b)==1 for a,b in combinations(w,2))
            for positions,counts in tables.items():
                counts[tuple(w[i] for i in positions)] += n
        assert total == unit and F(wins,total) == expected
        for tab in tables.values():
            assert len(tab) == k**degree
            assert all(v*k**degree == unit for v in tab.values())
        assert F(edges,total) == F((k-1)**2,k)
        print(k,name,'words',support,'checks',len(tables)*k**degree,
              'weight',unit,'win',wins,'prob',F(wins,total),
              'triple',F(triples,total),'edges',F(edges,total))
    print('broadcast', k, 'valid',sum(valid((x,)*k) for x in range(k)))

def distinct(k,m):
    # Combinations counted by number of occupied bins. At draw i each
    # occupied bin can repeat, each empty bin increases occupancy by one.
    occupancy = [1] + [0]*k
    for i in range(1,k+1):
        for j in range(i,0,-1):
            occupancy[j] = j*occupancy[j] + (m-j+1)*occupancy[j-1]
        occupancy[0] = 0
        assert sum(occupancy) == m**i
    assert occupancy[k] == comb(m,k)*factorial(k)
    prob = F(occupancy[k],sum(occupancy))
    scale = 10**15
    lo = prob.numerator*scale//prob.denominator
    print('distinct',k,m,'lower',lo,'upper',lo+1,'den',scale)

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    for k in (5,6):
        test(k)
    for k in (5,6,16,32,64,128,256,512):
        distinct(k,65536)
