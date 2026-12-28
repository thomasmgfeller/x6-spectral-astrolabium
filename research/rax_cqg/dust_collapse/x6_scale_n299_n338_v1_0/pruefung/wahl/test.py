# SPDX-License-Identifier: Apache-2.0
"""Exact finite checks of N309–318, no sampling. Run python3 -IBS test.py."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb, factorial
from fractions import Fraction


def census(k):
    """Label assignments by connectedness and peak degree, one mark at a time."""
    states = {(0, 0, 0, 0, 0): 1}
    for slot in range(k):
        after = defaultdict(int)
        for (used, a, b, runs, peak), weight in states.items():
            left = k - used
            for c in range(left if slot == k - 1 else 0, left + 1):
                start = int(c > 0 and b == 0)
                state = (used + c, b, c, min(2, runs + start),
                         max(peak, a + c) if b else peak)
                after[state] += weight * comb(left, c)
        states = after
    hist = Counter()
    for (used, a, b, runs, peak), weight in states.items():
        assert used == k
        degree = max(peak, a) if b else peak
        hist[runs == 1 and degree > 0, degree] += weight
    return hist


def offer(marks, pairs, cap=False):
    degree = [0] * len(marks)
    edges = set()
    for u, v in pairs:
        if abs(marks[u] - marks[v]) != 1:
            continue
        if cap and max(degree[u], degree[v]) >= 2:
            continue
        edges.add(tuple(sorted((u, v))))
        degree[u] += 1
        degree[v] += 1
    return frozenset(edges)


def direct(k, edges):
    adj = [set() for _ in range(k)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    seen = {0}
    todo = [0]
    while todo:
        for v in adj[todo.pop()] - seen:
            todo.append(v)
            seen.add(v)
    return len(seen) == k, max(map(len, adj))


def surj(k, slots):
    return sum((-1)**i * comb(slots, i) * (slots - i)**k
               for i in range(slots + 1))


def checks(k):
    hist = census(k)
    assert sum(hist.values()) == k**k
    conn = sum(h for (c, d), h in hist.items() if c)
    assert conn == sum((k - j + 1) * surj(k, j) for j in range(2, k + 1))
    counts = [sum(h for (c, d), h in hist.items() if c == ok and (d <= 2) == low)
              for ok in (True, False) for low in (True, False)]
    assert counts[0] == {2: 2, 3: 18, 4: 66}.get(k, factorial(k))
    assert hist[False, 0] >= k
    if k <= 5:
        pairs = tuple(combinations(range(k), 2))
        assert hist == Counter(direct(k, offer(x, pairs)) for x in product(range(k), repeat=k))
    print(k, k**k, *counts, Fraction(counts[0], k**k),
          Fraction(factorial(k), 2 * k**(k-2)))
    for c in (True, False):
        print("C" if c else "D", *(hist[c, d] for d in range(k)))


def order_check():
    perm = list(permutations(range(4)))
    pairs = tuple(combinations(range(4), 2))
    all_orders = list(permutations(pairs))
    cap_changes = cap_birth = different = 0
    for x in product(range(4), repeat=4):
        edges = offer(x, pairs)
        birth_results = set()
        for p in perm:
            renamed = tuple(x[i] for i in p)
            assert offer(renamed, pairs) == frozenset(
                tuple(sorted((p.index(i), p.index(j)))) for i, j in edges)
            order = [(p[i], p[j]) for j in range(4) for i in range(j)]
            assert offer(x, order) == edges
            birth_results.add(offer(x, order, True))
        cap_birth += len(birth_results) > 1
        assert all(offer(x, order) == edges for order in all_orders)
        capped = {offer(x, order, True) for order in all_orders}
        cap_changes += len(capped) > 1
        different += len({direct(4, g)[0] for g in capped}) > 1
    x = (0, 1, 0, 0)
    assert direct(4, offer(x, pairs)) == (True, 3)
    assert direct(4, offer((0, 1, 3, 3), pairs)) == (False, 1)
    assert direct(4, offer((0, 0, 1, 1), pairs)) == (True, 2)
    assert direct(4, offer((0, 0, 0, 0), pairs)) == (False, 0)
    assert cap_birth and cap_changes and not different
    print("K4 renamed / births / pair orders", 256*24, 256*24, 256*720)
    print("K4 capped: inputs with differing edges by birth / offer, differing connectivity",
          cap_birth, cap_changes, different)
    # Exploratory K=5 extension. Offer previous partners by arrival time.
    x = (0, 1, 1, 2, 3)
    counts = Counter()
    for p in permutations(range(5)):
        order = [(p[i], p[j]) for j in range(5) for i in range(j)]
        assert direct(5, offer(x, order)) == (True, 3)
        connected, peak = direct(5, offer(x, order, True))
        assert peak == 2
        counts[connected] += 1
    assert counts[True] * counts[False] > 0
    print("K5 (0,1,1,2,3) capped: connected / disconnected",
          counts[True], counts[False])


def scaling():
    for k in (5, 6, 8, 16, 32, 64, 128):
        prob = Fraction(factorial(k), k**k)
        tree = Fraction(factorial(k), 2 * k**(k-2))
        assert prob * k**2 == 2 * tree
        assert prob <= Fraction(1, 2**(k//2))
        print("bound", k, format(float(prob), ".10e"))


def general(k):
    # Exploratory extension. Random split and exact occupancy upper bound.
    m = k // 8
    n = k - m
    t = (3*m + 1) // 2
    mean = Fraction(n*m*(2*k-m-1), k*(k-1))
    assert mean >= Fraction(105*m, 64)
    lower = (mean - (t-1)) / (2*m - (t-1))
    assert Fraction(9, 32) <= lower <= 1
    ways = sum(comb(m, j)*comb(m-j, t-2*j)*(factorial(t)//2**j)
               for j in range(t-m, t//2 + 1))
    if k <= 32:
        # Exact active-count sum over all splits of a fixed path.
        total = 0
        for a in combinations(range(k), m):
            left = set(a)
            total += len(({i-1 for i in a} | {i+1 for i in a}) & (set(range(k))-left))
        assert Fraction(total, comb(k,m)) == mean
        assert ways == sum(max(Counter(x).values()) <= 2
                           for x in product(range(m), repeat=t))
    bound = min(1, Fraction(ways, m**t) / lower)
    assert Fraction(factorial(k), k**k) <= bound
    print("iid-pair upper", k, m, t, lower, format(float(bound), ".10e"))


def ranks():
    for k in range(2, 9):
        pairs = tuple(combinations(range(k), 2))
        paths = Counter(offer(x, pairs) for x in permutations(range(k)))
        assert len(paths) * 2 == factorial(k)
        assert set(paths.values()) == {2}
        assert all(direct(k, e) == (True, min(2, k-1)) for e in paths)
        print("permutation", k, factorial(k), len(paths), 2)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("no -O")
    print("K all C<=2 C>2 D<=2 D>2 success N294")
    print("C connected, D disconnected, histogram columns degree 0..K-1")
    for k in range(2, 17):
        checks(k)
    order_check()
    ranks()
    scaling()
    for k in (8, 15, 16, 24, 32, 64, 128, 256, 512, 1024):
        general(k)
