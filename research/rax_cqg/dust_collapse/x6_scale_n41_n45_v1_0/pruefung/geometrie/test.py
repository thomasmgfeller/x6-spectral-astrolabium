"""Freie Endschicht mit quadratischem Gewichtsterm, exakte Rechnung."""

from fractions import Fraction as Q
from itertools import combinations, permutations

K, B, H2 = 2048, Q(1, 8), Q(19, 3528)
W = B - Q(19, 4096)


def evaluate(old, links, tips, pairs, clocks, mask, reverse):
    """Berechne die gesamte Ordnung neu, einschliesslich der alten Spalten."""
    n = len(old)
    names = [i if not reverse else n+len(pairs)-1-i for i in range(n+len(pairs))]
    t = dict(zip(names[:n], old))
    edges = [(names[i], names[j]) for i, j in links]
    kids = []
    for r, parents in enumerate(pairs):
        if mask >> r & 1:
            y = names[n+r]
            t[y] = clocks[r]
            kids.append(y)
            edges.extend((names[tips[i]], y) for i in parents)
    past = {v: set() for v in t}
    for a, b in edges:
        assert t[a] < t[b]
        past[b].add(a)
    for b in sorted(t, key=t.get):
        for a in list(past[b]):
            past[b].update(past[a])
    D, dust, extra = len(t), Q(0), Q(0)
    j = dict.fromkeys(t, Q(0))
    for v in t:
        c = {a: (1, -9, 16, -8)[m] if (m := sum(a in past[z] for z in past[v])) < 4
             else 0 for a in past[v]}
        D -= sum(c.values())
        F = 19 + H2*sum(c[a]*(t[v]-t[a])**2 for a in c)
        w = B
        if v in kids:
            w = B + F/(2*K)
            assert F == (0 if len(tips) == 2 else -19)
            assert 0 < w < 1 and -F/2 + K*(w-B) == 0
            extra += K*(w-B)**2/2
        dust -= w*F/2
        for a in c:
            current = w*c[a]*(t[v]-t[a])
            j[a] += current
            j[v] -= current
    assert sum(j.values()) == 0 and all(j[v] == 0 for v in kids)
    # Zusammenhang des ungerichteten Hasse-Diagramms
    left, components = set(t), 0
    while left:
        front = {left.pop()}
        components += 1
        while front:
            v = front.pop()
            adj = {a for a, z in edges if z == v} | {z for a, z in edges if a == v}
            front |= left & adj
            left -= adj
    if len(kids) == 9:
        # Zusatzprobe nur auf der vollen Ordnung. Alle Rollen via Relation.
        maxima = set(t).difference(*past.values())
        assert len(maxima) == 9
        graph = set()
        for v in maxima:
            parents = past[v].difference(*(past[z] for z in past[v]))
            assert len(parents) == 2
            graph.add(frozenset(parents))
        verts = set().union(*graph)
        assert len(graph) == 9 and len(verts) == 6
        assert all(sum(u in edge for edge in graph) == 3 for u in verts)
        triangles = sum(all(frozenset(pair) in graph for pair in combinations(tri, 2))
                        for tri in combinations(verts, 3))
        return (components, triangles), (D, dust, extra, *(j[v] for v in names[:n]))
    return components, (D, dust, extra, *(j[v] for v in names[:n]))


def delta(end, start):
    return tuple(x-y for x, y in zip(end, start, strict=True))


def arms():
    old = [0, 17, 32, 48, 56, 8, 17, 32, 48, 56]
    links = [(0 if i == 5 else i-1, i) for i in range(1, 10)]
    target = (0, -94, 128, -36, 2, 0, -94, 128, -36, 2)
    for a, b, spread in [(1, 2, 0), (2, 1, 0), (2, 2, 0), (2, 2, 1)]:
        pairs = [(0,)]*a + [(1,)]*b
        clocks = [64]*(a+b) if not spread else [63, 65]*2
        args = old, links, [4, 9], pairs, clocks
        def run(reverse):
            return delta(evaluate(*args, 2**(a+b)-1, reverse)[1],
                         evaluate(*args, 0, reverse)[1])
        change = run(False)
        assert change == run(True)
        assert change[:3] == (a+b, 0, 0)
        passed = change[3:] == target
        assert passed == (a == b == 2)
        print("N39+", a, b, "spread", spread, "target", passed)


def rings():
    old = [17, 32, 48, 56]*6
    links = [(i, i+1) for i in range(24) if i % 4 != 3]
    tips = list(range(3, 24, 4))
    ring = [(i, (i+1) % 6) for i in range(6)]
    triangles = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)]
    target = tuple(2*W*x for x in [-376, 512, -144, 8]*6)
    results = []
    for pos, pairs in enumerate([ring, triangles, ring[:-1]+[(5, 1)]]):
        args = old, links, tips, pairs, [64]*6
        states = {}
        for m in (range(64) if pos < 2 else [0, 63]):
            count, state = evaluate(*args, m, False)
            assert (count, state) == evaluate(*args, m, True)
            states[m] = state
        inc = delta(states[63], states[0])
        assert inc[:3] == (6, 57*W, 3*K*(W-B)**2)
        assert (inc[3:] == target) == (pos < 2)
        if pos == 2:
            print("negative control: target missed")
            continue
        assert count == pos+1
        results.append(states[63])
        single = [delta(states[1 << r], states[0]) for r in range(6)]
        steps = 0
        for order in permutations(range(6)):
            mask, total = 0, states[0]
            for r in order:
                mask |= 1 << r
                total = tuple(x+y for x, y in zip(total, single[r], strict=True))
                assert total == states[mask]
                steps += 1
        assert steps == 720*6
        print("components", count, "subsets", len(states), "prefix checks", steps)
    assert results[0] == results[1]
    print("w", W, "D", results[0][0], "dust", results[0][1], "extra", results[0][2])



def connected(root=False):
    old = [17, 32, 48, 56]*6
    links = [(i, i+1) for i in range(24) if i % 4 != 3]
    tips = list(range(3, 24, 4))
    bipartite = [(i, j) for i in range(3) for j in range(3, 6)]
    prism = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]
    target = tuple(3*W*x for x in [-376, 512, -144, 8]*6)
    if root:
        old = [0]+old
        links = [(a+1,b+1) for a,b in links]+[(0,1+4*j) for j in range(6)]
        tips = [i+1 for i in tips]
        target = (0,*target)
    results = []
    for pairs, expected in [(bipartite, 0), (prism, 2)]:
        args = old, links, tips, pairs, [64]*9
        count, base = evaluate(*args, 0, False)
        assert count == (1 if root else 6)
        invariant, state = evaluate(*args, 511, False)
        assert (invariant, state) == evaluate(*args, 511, True)
        assert invariant == (1, expected)
        assert delta(state, base) == (9, Q(171, 2)*W, Q(9, 2)*K*(W-B)**2, *target)
        results.append(state)
        print("connected vertices", 33+root, "incidence triangles", invariant[1])
    assert results[0] == results[1]
    print("connected D", state[0], "dust", state[1], "extra", state[2])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    arms()
    rings()
    connected()
    connected(True)
    print("PASS | stationary layers only | P3 HOLD")
