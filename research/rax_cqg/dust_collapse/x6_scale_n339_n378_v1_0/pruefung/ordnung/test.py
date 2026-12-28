# SPDX-License-Identifier: Apache-2.0
"""N349–358: finite order checks. No import from N316."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations
from math import factorial

if not __debug__:
    raise SystemExit("Assertions required")

V = tuple(range(5))
MARKS = (0, 1, 1, 2, 3)
E = tuple((a, b) for a, b in combinations(V, 2) if abs(MARKS[a] - MARKS[b]) == 1)
assert E == ((0, 1), (0, 2), (1, 3), (2, 3), (3, 4))
C = (7, 8, 9)  # offers x, y, z
ALL = (1 << 10) - 1
print("N349", MARKS, E)


def edge(u, v):
    return tuple(sorted((u, v)))


def greedy(offers):
    graph = set()
    for u, v in offers:
        if all(sum(i in e for e in graph) < 2 for i in (u, v)):
            graph.add(edge(u, v))
    return frozenset(graph)


def reaches_all(g):
    seen = {0}
    for _ in range(4):
        seen |= {j for e in g if seen.intersection(e) for j in e}
    return len(seen) == 5


def lose(g):
    (e,) = set(E) - g
    return 5 + E.index(e)


def arrival(order, marks):
    t = {v: i for i, v in enumerate(order)}
    offers = (e for e in combinations(V, 2) if abs(marks[e[0]] - marks[e[1]]) == 1)
    return sorted(offers, key=lambda e: tuple(sorted((t[e[0]], t[e[1]]), reverse=True)))


def rename(graph, perm):
    return frozenset(edge(perm[a], perm[b]) for a, b in graph)


def vec(freq):
    return ' '.join(str(freq[i]) for i in C)


freq = Counter()
for seq in permutations(V):
    g = greedy(arrival(seq, MARKS))
    partner = next(v for v in reversed(seq) if v in (1, 2, 4))
    assert set(E) - g == {edge(partner, 3)}
    assert reaches_all(g) == (partner != 4)
    freq[lose(g)] += 1
assert vec(freq) == '40 40 40'
print("N350 arrivals (missing x y z)", vec(freq), "connected", freq[7]+freq[8])


def deps(rel):
    need = [0] * 5 + [(1 << a) | (1 << b) for a, b in E]
    for i, j in rel:
        need[j] |= 1 << i
    return need


def choices(mask, need):
    return [i for i, parents in enumerate(need)
            if (1 << i) & mask == 0 and (parents & mask) == parents]


def extensions(mask, need):
    if mask == ALL:
        yield ()
        return
    for v in choices(mask, need):
        for tail in extensions(mask | (1 << v), need):
            yield (v,) + tail


def evaluate(seq):
    return greedy(E[v-5] for v in seq if v >= 5)


def check_swaps():
    need = deps(())
    freq = Counter()
    swaps = Counter()
    examples = {}
    for seq in extensions(0, need):
        g = evaluate(seq)
        a = lose(g)
        freq[a] += 1
        assert a == max(C, key=seq.index)
        assert reaches_all(g) == (a != 9)
        for j, (u, v) in enumerate(zip(seq, seq[1:])):
            if u >= v or need[v] & (1 << u):
                continue
            # Examine each undirected exchange once. A change needs two rivals.
            key = 'same'
            other = seq[:j] + (v, u) + seq[j+2:]
            h = evaluate(other)
            assert (g != h) == (u in C and v in C and j+1 == max(seq.index(i) for i in C))
            if g != h:
                key = 'connectivity' if reaches_all(g) != reaches_all(h) else 'edges_only'
                examples.setdefault(key, (seq, other, a, lose(h)))
            swaps[key] += 1
    print("N351 extensions", sum(freq.values()), vec(freq), "connected", freq[7]+freq[8])
    print("N352 swaps", sorted(swaps.items()))
    for k in sorted(examples):
        print(k, *examples[k])
    assert len(examples) == 2
    return freq


baseline = check_swaps()


def orders():
    pairs = tuple(permutations(C, 2))
    for bits in range(1 << len(pairs)):
        r = frozenset(p for i, p in enumerate(pairs) if bits & (1 << i))
        if all((a, d) in r for a, b in r for c, d in r if b == c):
            yield r


def measure(r):
    need = deps(r)

    @lru_cache(None)
    def visit(mask, last):
        if mask == ALL:
            return Counter({last: 1}), Counter({last: F(1)})
        avail = choices(mask, need)
        assert avail
        count, prob = Counter(), Counter()
        for i in avail:
            n, p = visit(mask | (1 << i), i if i in C else last)
            count.update(n)
            prob.update({a: x / len(avail) for a, x in p.items()})
        return count, prob

    n, p = visit(0, None)
    assert sum(p.values()) == 1
    return n, p


def flip(i):
    return {7: 8, 8: 7, 9: 9}[i]


def show(r):
    return ','.join(str(i) + '<' + str(j) for i, j in sorted(r)) or '-'


stats = Counter()
sym = Counter()
print("N353–355 relations symmetric counts(x y z) P_connected(words) P_connected(ready)")
for R in orders():
    counts, probs = measure(R)
    if not R:
        assert baseline == counts
    maximal = set(C) - {u for u, v in R}
    legal = [s for s in permutations(C) if all(s.index(a) < s.index(b) for a, b in R)]
    assert maximal == set(counts) == set(probs) == {s[-1] for s in legal}
    symmetric = all((flip(i), flip(j)) in R for i, j in R)
    uniform = 1 - F(counts[9], sum(counts.values()))
    ready = 1 - probs[9]
    assert (uniform == 1) == (9 not in maximal)
    assert (uniform == 0) == (maximal == {9})
    kind = ('always' if uniform == 1 else 'never' if uniform == 0 else 'sometimes')
    stats[kind, len(maximal)] += 1
    if symmetric:
        sym[kind, len(maximal)] += 1
        assert maximal != {7} and maximal != {8}
    print(show(R), int(symmetric), vec(counts), uniform, ready)
assert sum(stats.values()) == 19 and sum(sym.values()) == 3
print("N353 classes", sorted(stats.items()))
print("N354 symmetric", sorted(sym.items()))

transport = 0
bad = 0
# z is given priority. x vs y is broken by the smaller vertex number.
def by_number(m):
    d = m.index(2)
    first = m.index(3)
    other = min(i for i in V if m[i] == 1)
    return frozenset((edge(d, first), edge(d, other)))


def lottery(m):
    d = m.index(2)
    return Counter(frozenset((edge(d, m.index(3)), edge(d, v)))
                   for v in V if m[v] == 1)


for pi in permutations(V):
    marks = tuple(MARKS[pi.index(v)] for v in V)
    for s in permutations(V):
        src = greedy(arrival(s, MARKS))
        target = greedy(arrival([pi[v] for v in s], marks))
        assert rename(src, pi) == target
        transport += 1
    bad += (rename(by_number(MARKS), pi) != by_number(marks))
    assert Counter({rename(g, pi): n for g, n in lottery(MARKS).items()}) == lottery(marks)
assert bad == factorial(5) // 2
print("N356 transported", transport, "number violations", bad)
paths = sum(reaches_all(g.union(E[:2])) for g in lottery(MARKS))
assert paths == 2
print("N357 lottery equivariant", factorial(5), "paths", paths)
print("N358 LOGICAL ONLY")
