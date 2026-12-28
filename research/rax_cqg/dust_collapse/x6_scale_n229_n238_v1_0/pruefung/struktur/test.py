# SPDX-License-Identifier: Apache-2.0
"""N229–231. Hasse-Ordnung der Referenz und endliche Automaten."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb

if not __debug__:
    raise SystemExit('Bitte ohne Optimierungsoption starten.')


def build(m, blocks):
    edges = {}
    def add(node, *parents):
        assert node not in edges and all(p in edges for p in parents)
        edges[node] = frozenset(parents)
        return node
    for i in range(5):
        add(i, *(() if i == 0 else (i - 1,)))
    for side in 'AB':
        for k in range(1, 10):
            add((side, k), (side, k - 1) if k > 1 else 4)
    matrix = ('00020', '02002', '00600', '20020', '02000')
    arms = [(7, 7)] * m + [(i, j) for i, row in enumerate(matrix, 5)
            for j, n in enumerate(row, 5) if (i, j) != (7, 7) for _ in range(int(n))]
    for i, (a, b) in enumerate(arms):
        add(('e', i), ('A', a), ('B', b))
        add(('f', i), ('e', i))
        add(('g', i), ('f', i))
    prefix = set(edges)
    for i in range(m // 2):
        add(('h', i), ('g', 2*i), ('g', 2*i+1))
        for j in range(2*i, 2*i+2):
            add(('k', j), ('h', i))
            add(('l', j), ('k', j))
        add(('q', i), ('l', 2*i), ('l', 2*i+1))
        add(('r', i), ('q', i))
    for n, block in enumerate(blocks):
        add(('p', n), *(('e', i) for i in block))
    add('s', *(('p', n) for n in range(len(blocks))), *(('r', i) for i in range(m//2)))
    return edges, prefix, arms


def ancestry(E):
    past = {}
    for x, parents in E.items():
        past[x] = parents.union(*(past[y] for y in parents))
        assert parents == past[x].difference(*(past[y] for y in past[x]))
    return past


def layers(E, x, d):
    """Verfolge exakt j Deckschritte (keine Kürzung bei mehreren Wegen)."""
    a = [{x}]
    for _ in range(d):
        a.append(set().union(*(E[y] for y in a[-1])))
    return a[1:]


def rooted_paths(E, x, d):
    paths = []
    for y in E[x]:
        path = [y]
        while len(path) < d:
            assert len(E[path[-1]]) == 1
            path.extend(E[path[-1]])
        paths.append(path)
    assert len(paths) == 2 and set(paths[0]).isdisjoint(paths[1])
    return paths


def signature(E, x, d):
    return [len(a) for a in layers(E, x, d)]


def select(E, x):
    return signature(E, x, 8) == [2]*7 + [1]


def arity(E, x):
    if len(E[x]) >= 3 and any(len(E[y]) == 1 for y in E[x]):
        return 0
    return 2 if signature(E, x, 3) == [2]*3 else 1


def is_iso(U, V, phi):
    return (set(phi) == set(U) and set(phi.values()) == set(V) and len(U) == len(V)
            and all(V[phi[x]] == {phi[y] for y in U[x]} for x in U))


def keyset(E, parents):
    if len(parents) == 1:
        h, = parents
        a, b, c, d = layers(E, h, 4)
        if [len(a), len(b), len(c), len(d)] == [2]*4 and all(E[x] == d for x in c):
            return {(parents, tag) for tag in a}
    return {(parents, None)}


def check(m, blocks):
    E, old, arms = build(m, blocks)
    added = set(E) - old
    T = {('e', i) for i in range(m)}
    assert {x for x in E if select(E, x)} == T
    deg = Counter(y for parents in E.values() for y in parents)
    scope = added | {(role, i) for role in 'efg' for i in range(m)}
    assert all(arity(E, x) == deg[x] for x in scope)
    counts = Counter(E[x] for x in added)
    assert all(len(keyset(E, p)) == n for p, n in counts.items())
    keys = set().union(*(keyset(E, p) for p in counts))
    assert len(keys) == len(added)
    # Zusätzliche Wiederholungen, auch bei umgekehrter Reihenfolge
    replay = set()
    for _ in range(3):
        for p in reversed(list(counts)):
            replay.update(keyset(E, p))
        assert replay == keys
    rename = dict(zip(E, range(len(E), 0, -1)))
    renamed = {rename[x]: frozenset(rename[y] for y in E[x]) for x in E}
    assert is_iso(E, renamed, rename)
    for x in E:
        u = rename[x]
        assert (arity(E, x), select(E, x)) == (arity(renamed, u), select(renamed, u))
        assert keyset(renamed, renamed[u]) == {
            (renamed[u], rename.get(g)) for p, g in keyset(E, E[x])}
    return E, old, arms, len(counts), len(keys)


E, old, arms, parents, keys = check(6, [range(6)])
P = ancestry(E)
U = {x:E[x] for x in E if x in old}
assert (len(E), len(old), parents, keys) == (100, 77, 20, 23)
target = {x for x in U if select(U, x)}
assert len(target) == 6 and sum(map(len, (U[x] for x in target))) == 12
assert sum(len(U[x]) == 2 for x in U) == 18
for a in [7, 8]:
    x = ('e', arms.index((a, a)))
    rooted_paths(E, x, 7)
    print('e', a, a, 'Schichtgrössen', signature(E, x, 8))
print('N229 Zwei Eltern', 18, 'Anschlüsse', 36, 'Auswahl', len(target), 'Anschlüsse', 12)

# Spiegelung beider Arme und aller nichtdiagonalen e-f-g-Zweige.
flip = {x:x for x in E}
for a in range(1, 10):
    flip['A', a], flip['B', a] = ('B', a), ('A', a)
for i, (a, b) in enumerate(arms):
    ranks = [j for j, p in enumerate(arms) if p == (b, a)]
    j = ranks[arms[:i].count((a, b))]
    for role in 'efg':
        flip[role, i] = (role, j)
assert is_iso(E, E, flip)
assert all(flip[x] == x and all(flip[y] != y for y in E[x]) for x in target)
splits = [list(zip(sorted(target), choice)) for choice in product(*(E[x] for x in sorted(target)))]
assert len(splits) == 64 and all(any(flip[y] != y for x, y in choice) for choice in splits)
assert Fraction(1, 2)*2 == 1
print('Ganze Eingangszuordnungen', len(splits), 'spiegelinvariant', 0)

h, q = ('h', 0), ('q', 0)
for x in [h, q]:
    rooted_paths(E, x, 2)
    common = set.intersection(*(set(P[y]) for y in E[x]))
    tops = common.difference(*(P[y] for y in common))
    print('N230', x[0], 'Tiefe 3', signature(E, x, 3), 'gemeinsam', len(common),
          'maximal gemeinsam', len(tops), 'direkte Kinder', arity(E, x))
    assert tops == ({('A', 7), ('B', 7)} if x == h else {h})
# Alle Vertauschungen wirken auf dem Stand 77.
orbit, matchings = set(), set()
for pi in permutations(range(6)):
    phi = {x:x for x in U}
    for i, j in enumerate(pi):
        for role in 'efg':
            phi[role, i] = (role, j)
    assert is_iso(U, U, phi)
    pairs = [frozenset(pi[i:i+2]) for i in (0, 2, 4)]
    orbit.add(pairs[0])
    matchings.add(frozenset(pairs))
assert len(orbit) == len(matchings) == 15 and not set.intersection(*map(set, matchings))
print('Paarorbit', len(orbit), 'Paarungsorbit', len(matchings))
print('N231 Elternlisten', parents, 'Schlüssel', keys, 'nach Wiederholung', keys)

# Alle Ideale der neuen Ordnung, Schlüssel als einzeln adressierbare Instanzen.
A = [x for x in E if x not in old]
need = [sum(1 << j for j, y in enumerate(A) if y in E[x]) for x in A]
reachable, todo = {0}, [0]
while todo:
    z = todo.pop()
    for i, mask in enumerate(need):
        if mask & ~z:
            continue
        y = z | (1 << i)
        if y not in reachable:
            reachable.add(y)
            todo.append(y)
assert len(reachable) == 2*12**3 + 1
# Kleinstes verschiedenes Bit in einer topologischen Folge.
def distinguish():
    for x, y in combinations(reachable, 2):
        t = x ^ y
        bit = t & -t
        assert need[bit.bit_length()-1] & ~(x & y) == 0 and bool(x & bit) != bool(y & bit)
distinguish()
print('Ideale', len(reachable), 'unterscheidbare Paare', comb(len(reachable), 2),
      'Bits', (len(reachable)-1).bit_length())


def partitions(m, first=4):
    if not m:
        yield ()
    for b in range(first, m+1):
        for rest in partitions(m-b, b):
            yield (b,)+rest


n = 0
for m in range(4, 19, 2):
    for parts in partitions(m):
        n += 1
        j, blocks = 0, []
        for b in parts:
            blocks.append(range(j, j+b))
            j += b
        check(m, blocks)
for triple in combinations(range(1, 8), 3):
    block = {0, *triple}
    check(8, [block, set(range(8))-block])
assert n == 46
print('Strukturprüfungen', n, 'Grössenlisten und sämtliche 35 Viereraufteilungen bei acht Zweigen')
print('PASS N229–231')
