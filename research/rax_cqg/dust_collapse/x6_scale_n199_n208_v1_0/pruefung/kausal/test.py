# SPDX-License-Identifier: Apache-2.0
"""N202–204. Finite selection laws, access and order checks. No random draws."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import factorial
from functools import lru_cache

if not __debug__:
    raise SystemExit("Ohne -O ausführen.")


def matching(vertices):
    if not vertices:
        yield frozenset()
        return
    i = vertices[0]
    for j in vertices[1:]:
        for tail in matching([k for k in vertices[1:] if k != j]):
            yield tail | {(i, j)}


def relabel(edges, permutation):
    return frozenset(tuple(sorted((permutation[i], permutation[j]))) for i, j in edges)


# N202: all permutations, all perfect matchings, all words up to the first
# sufficient alphabet. A matching is compatible iff invariant under every
# transposition of like colours, which generates the colour stabilizer.
for n in (6, 4):
    m = n // 2
    matchings = set(matching(list(range(n))))
    start = frozenset((i, i+1) for i in range(0, n, 2))
    orbit = Counter(relabel(start, perm) for perm in permutations(range(n)))
    assert set(orbit) == matchings and set(orbit.values()) == {factorial(m)*2**m}
    viable = []
    for base in range(1, m+1):
        choices = Counter()
        for marks in product(range(base), repeat=n):
            swaps = []
            for i, j in combinations(range(n), 2):
                if marks[i] == marks[j]:
                    swap = list(range(n))
                    swap[i], swap[j] = swap[j], swap[i]
                    swaps.append(swap)
            valid = {p for p in matchings if all(relabel(p, s) == p for s in swaps)}
            equal = frozenset((i, j) for i, j in combinations(range(n), 2)
                              if marks[i] == marks[j])
            if valid:
                assert valid == {equal}
                choices[equal] += 1
        viable.append(sum(choices.values()))
    assert viable == [0]*(m-1) + [factorial(n)//2**m]
    assert set(choices) == matchings and set(choices.values()) == {factorial(m)}
    print("N202", n, "vertices, orbit", len(orbit), "multiplicity", orbit[start],
          "admissible words", viable, "iid success", Q(viable[-1], m**n))

# Compare the probability of an exact perfect matching for i.i.d. edge
# decisions. At q=1/5 the probability has its maximum in [0,1].
six = list(range(6))
edges = list(combinations(six, 2))
partial = []
for k in range(16):
    for sample in combinations(edges, k):
        if len({i for e in sample for i in e}) == 2*k:
            partial.append(sample)
assert Counter(map(len, partial)) == {0:1, 1:15, 2:45, 3:15}
q = Q(1,5)
assert 3*(1-q)-12*q == 0
print("N202 tested", 2**15, "edge sets, best iid probability", 15*q**3*(1-q)**12)

# N203: reconstruct each candidate's strict past, retaining the old data.
# Names are local keys, never selection marks. Heights here are clock times.
@lru_cache(None)
def old_gap(a,b):
    x=Q(1,64)
    def reaction(s):
        V=Q(73,2)-a*a-b*b-2*(a+b)*x-x*x
        W=Q(73,2)+(s-x)**2-9*s*s+8*((a+s-1)**2+(b+s-1)**2)
        return 69-4*(a+b)+x*V-9*s*W
    lo,hi=x,Q(1,4)
    assert reaction(lo)>0>reaction(hi)
    for _ in range(64):
        mid=(lo+hi)/2
        if reaction(mid)>0:
            lo=mid
        else:
            hi=mid
    assert x<lo<hi<Q(1,4)
    return (lo+hi)/2


def history(pairs, r=6):
    past, clock = {}, {}
    def put(tag, parents, stamp):
        assert tag not in past
        assert all(clock[a] < stamp and not (past[a] & set(parents)) for a in parents)
        past[tag] = frozenset(parents).union(*(past[a] for a in parents))
        clock[tag] = stamp
    for i, t in enumerate((Q(-5,4), 0, 1, 2, 3)):
        put(str(i), [str(i-1)] if i else [], t)
    for arm in 'AB':
        for i in range(1, 10):
            put(arm+str(i), [arm+str(i-1) if i>1 else '4'], 3+i)
    config = '00020/02002/00600/20020/02000'.split('/')
    ij = [(i,j) for i,row in enumerate(config,5) for j,n in enumerate(row,5)
          for _ in range(int(n))]
    candidates = []
    for index,(i,j) in enumerate(ij):
        key = str(index)
        parents = ['A'+str(i), 'B'+str(j)]
        put('e'+key, parents, 13)
        # Only order comparisons are used. g uses a common placeholder
        # 13+1/8 in the allowed window. No test reads it as a physical time.
        put('f'+key, ['e'+key], 13+Q(1,64))
        put('g'+key, ['f'+key], 13+Q(1,8))
        if all(clock['e'+key]-clock[a]==3 for a in parents):
            candidates.append(key)
    assert len(past)==77 and len(candidates)==6
    # Representatives used only for ordering. Exact roots are certified
    # by the load test. Neither k nor l nor g is in the local ideal of p.
    for name,time in [('h','0.25'), ('k','2.379665445146'), ('l','2.530539961859')]:
        for i,j in pairs:
            link = str(i)+str(j)
            parents = {'h':['g'+candidates[i],'g'+candidates[j]],
                       'k':['h'+link], 'l':['k'+link]}[name]
            put(name+link, parents, 13+Q(time))
    proposed = ['e'+j for j in candidates[:r]]
    assert all(any(a in old for old in past.values()) for a in proposed)
    put('p', proposed, 13+Q('4.667115851000' if r==6 else '5.227916417603'))
    ideal = past['p']
    maximal = {a for a in ideal if not any(a in past[b] for b in ideal)}
    assert maximal == set(proposed) and len(ideal)==19+r
    assert not any(k[0] in 'fghkl' for k in ideal)
    return frozenset((k, past[k], clock[k]) for k in ideal)


views = Counter()
covered = Counter()
with_h = Counter()
for pairs in partial:
    views[history(pairs)] += 1
    # Units T. An e starts at 0, h,k,l contribute -T together.
    before = [int(not any(i in e for e in pairs))-1 for i in six]
    covered[len(pairs)] += 1
    if (0,1) in pairs:
        with_h[len(pairs)] += 1
    if 0<len(pairs)<3:
        assert set(before)=={-1,0}
        assert max(abs(v+Q(1,2)) for v in before) == Q(1,2)
        assert max(abs(v+1) for v in before)==1
    assert all(v+1==0 for v in before) == (len(pairs)==3)
assert len(views)==1 and sum(views.values())==76
assert with_h == {1:1, 2:6, 3:3}
assert len({history(s,4) for s in partial})==1
print("N203 pairs 0..3", *[covered[k] for k in range(4)],
      "with fixed h", *[with_h[k] for k in range(4)], "p6 views", len(views))
# Condition on the coarse enclosure of T from the independent load test.
for r in (4,6):
    for scale in (1,2):
        lo,hi = (4,6) if scale==1 else (3,4)
        def weight(u):
            return Q(137,2)+r*u*u
        assert scale*lo*weight(lo)<929<930<scale*hi*weight(hi)
        assert weight(hi)<Q(4096*137,1062)
        print("N203 r", r, "T /", scale, "root in", lo, hi,
              "weight <=", weight(hi))

# N204: all naturally labelled orders up to size six. A precursor ideal
# occurs once by choosing its exact set of members.
def orders(past, strict):
    n = len(past)
    yield n, strict, past
    if n == 6:
        return
    globalmax = set(range(n)).difference(*past)
    for mask in range(2**n):
        ideal = {i for i in range(n) if (mask >> i)&1}
        if not all(past[i]<=ideal for i in ideal):
            continue
        parents = ideal.difference(*(past[i] for i in ideal))
        yield from orders(past+[ideal], strict and parents<=globalmax)


all_counts, restricted = Counter(), Counter()
for n, strict, past in orders([], True):
    has_fork = any(past[i]&past[j] and i not in past[j] for i,j in combinations(range(n),2))
    assert strict == (not has_fork)
    all_counts[n] += 1
    restricted[n] += int(strict)
assert list(all_counts.values()) == [1,1,2,7,40,357,4824]
assert all(restricted[n]==factorial(n) for n in range(7))
for n in range(1,7):
    print("N204 n",n,"orders",all_counts[n],"global maxima",restricted[n])
print("PASS N202 N203 N204")
