# SPDX-License-Identifier: Apache-2.0
"""N299–308. Integer-only. No imports from the earlier implementation."""
from itertools import combinations, permutations, product
from math import factorial
from collections import Counter

if not __debug__:
    raise SystemExit("Run without -O")


def copy_views():
    # Rebuild the unlinked six-branch parent lists. No descendants in a view.
    past, direct, height = [], [], []

    def add(*parents):
        j = len(past)
        direct.append(set(parents))
        past.append(set(parents).union(*(past[i] for i in parents)))
        height.append(1 + max((height[i] for i in parents), default=0))
        return j

    def chain(start, n):
        for _ in range(n):
            start = add(start)
        return start

    tip = chain(add(), 4)
    arms = []
    for _ in range(2):
        arm = [tip]
        for j in range(9):
            arm.append(add(arm[-1]))
        arms.append(arm)

    def triple(a, b):
        e = add(arms[0][10-a], arms[1][10-b])
        return e, chain(e, 2)

    for pair in [(5, 2), (4, 4), (4, 1), (2, 5), (2, 2), (1, 4)]*2:
        triple(*pair)
    eg = [triple(3, 3) for _ in range(6)]
    rs = []
    for i in range(0, 6, 2):
        h = add(eg[i][1], eg[i+1][1])
        rs.append(add(add(chain(h, 2), chain(h, 2))))
    p = add(*(e for e, g in eg))
    assert len(past) == 99
    assert all(not (past[v] & set([p]+rs)) for v in [p]+rs)
    for v in [p]+rs:
        print("p" if p == v else "r", "strict past, direct, height, shared with p",
              len(past[v]), len(direct[v]), height[v], len(past[v] & past[p]))
    assert [len(past[i]) for i in [p]+rs] == [25,31,31,31]
    assert all(len(past[p] & past[r]) == 21 for r in rs)
    assert all(len(past[a] & past[b]) == 19 for a, b in combinations(rs, 2))
    origins = [{(k,x) for x in past[v]} for k in range(3) for v in [p]+rs]
    checks = Counter()
    for i,j in combinations(range(12),2):
        common = len(origins[i] & origins[j])
        assert (common > 0) == (i//4 == j//4)
        checks[common] += 1
    print("three disjoint copies, intersection sizes", dict(sorted(checks.items())))
    # Extend permutations of r over the corresponding internal blocks.
    for perm in permutations(range(3)):
        rename = list(range(99))
        for i, j in enumerate(perm):
            for start, width in [(59, 6), (77, 7)]:
                for offset in range(width):
                    rename[start+width*i+offset] = start+width*j+offset
        assert all({rename[k] for k in direct[v]} == direct[rename[v]] for v in range(99))
    print("r automorphisms tested", factorial(3))


def parts(n, lo=1):
    if not n:
        yield ()
    for i in range(lo, n+1):
        for rest in parts(n-i, i):
            yield (i,) + rest


def rename(edges, perm):
    return {tuple(sorted((perm[a], perm[b]))) for a,b in edges}


def swaps(n):
    for i in range(n-1):
        order = list(range(n))
        order[i], order[i+1] = order[i+1], order[i]
        yield order


def path(v):
    return frozenset(tuple(sorted(pair)) for pair in zip(v, v[1:]))


def classify(n):
    graphs = set()
    for v in permutations(range(n)):
        edges = path(v)
        graphs.update([edges, edges | {tuple(sorted((v[0], v[-1])))}])
    assert len(graphs) == factorial(n)//2 + (factorial(n-1)//2 if n > 2 else 0)
    # Bit i means invariance under adjacent transposition i,i+1.
    masks = Counter(sum(1 << i for i, t in enumerate(swaps(n)) if rename(g,t) == g)
                    for g in graphs)
    for sizes in parts(n):
        classes = [i for i,m in enumerate(sizes) for _ in range(m)]
        required = sum(1 << i for i in range(n-1) if classes[i] == classes[i+1])
        hits = sum(count for m,count in masks.items() if (m & required) == required)
        print("classes", sizes, "accepted graphs", hits)
        assert bool(hits) == (n <= 3 or max(sizes) == 1 or (n == 4 and max(sizes) <= 2))
    all_edges = set(combinations(range(n), 2))
    orbit = {(0, 1)}
    while True:
        more = orbit.union(*(rename(orbit,t) for t in swaps(n)))
        if more == orbit:
            break
        orbit = more
    assert orbit == all_edges
    if n >= 4:
        assert not any(m == (1 << (n-1))-1 for m in masks)
        assert rename(path(range(n)), next(swaps(n))) != path(range(n))
        assert rename(path(range(n)), list(reversed(range(n)))) == path(range(n))


def tree_control(n):
    # Direct edge subsets. Reject cycle as soon as the last vertex would close it.
    trees = good = 0
    for edges in combinations(combinations(range(n), 2), n-1):
        comp = list(range(n))
        deg = [0]*n
        for a,b in edges:
            x,y = comp[a], comp[b]
            if x == y:
                break
            comp = [x if c == y else c for c in comp]
            deg[a] += 1
            deg[b] += 1
        else:
            trees += 1
            good += max(deg) <= 2
    print("trees", n, "pass, total", good, trees)
    assert (good,trees) == (factorial(n)//2, n**(n-2))


def classify_graph(n, edges):
    adj = [set() for _ in range(n)]
    for a,b in edges:
        adj[a].add(b)
        adj[b].add(a)
    seen = {0}
    stack = [0]
    while stack:
        more = adj[stack.pop()] - seen
        stack.extend(more)
        seen.update(more)
    return int(len(seen) == n), max(map(len,adj))


def words(n):
    counts = Counter()
    pairs = list(combinations(range(n), 2))
    generators = list(swaps(n))

    def choose(w):
        return {(a,b) for a,b in pairs if abs(w[a]-w[b]) == 1}

    for w in product(range(n), repeat=n):
        g = choose(w)
        connected, deg = classify_graph(n,g)
        counts[connected,deg] += 1
        for t in generators:
            assert choose([w[i] for i in t]) == rename(g,t)
        if n >= 5:
            assert (connected and deg <= 2) == (len(set(w)) == n)
    assert sum(counts.values()) == n**n
    print("words", n, "(connected, maxdegree): count", dict(sorted(counts.items())))
    print("words", n, "pass, total", sum(counts[1,d] for d in (1,2)), n**n)


def groups(n):
    domain = set(range(n))
    all_pairs = set(combinations(domain,2))

    def partitions(remaining):
        if not remaining:
            yield set()
            return
        i = min(remaining)
        for j in remaining - {i}:
            for tail in partitions(remaining - {i,j}):
                yield tail | {(i,j)}

    for sizes in parts(n):
        classes = [i for i,m in enumerate(sizes) for _ in range(m)]
        generators = [t for i,t in enumerate(swaps(n)) if classes[i] == classes[i+1]]
        stable = [g for g in partitions(domain) if all(rename(g,t) == g for t in generators)]
        assert bool(stable) == (max(sizes) <= 2)
        for g in stable:
            assert g <= all_pairs
            for i,j in g:
                assert classes[i] == classes[j] or classes.count(classes[i]) == classes.count(classes[j]) == 1
    print("pair partitions checked",n)


copy_views()
for size in (2,4,6,8):
    groups(size)
for size in range(2,8):
    classify(size)
for size in range(2,9):
    tree_control(size)
for size in range(2,7):
    words(size)
