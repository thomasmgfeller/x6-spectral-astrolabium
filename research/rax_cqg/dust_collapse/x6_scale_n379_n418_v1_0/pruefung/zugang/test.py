# SPDX-License-Identifier: Apache-2.0
"""Exhaustive checks on small two-level orders. No external dependencies."""
from itertools import combinations, permutations
from math import comb, factorial


def edge(i, j):
    return (i, j) if i < j else (j, i)


def image(edges, perm):
    return frozenset(edge(perm[i], perm[j]) for i, j in edges)


def shared(rows):
    # Each row lists the immediate successors of one past event.
    return frozenset(edge(*r) for r in rows if len(r) == 2)


def neighbours(vertices, edges):
    graph = {i: set() for i in vertices}
    for i, j in edges:
        graph[i].add(j)
        graph[j].add(i)
    return graph


def reach(graph, initial):
    done = set(initial)
    while True:
        nxt = done.union(*(graph[i] for i in done))
        if done == nxt:
            return done
        done = nxt


def roots(graph, edges, group):
    single = [{i} for i in graph if all(p[i] == i for p in group)]
    pairs = [set(e) for e in sorted(edges)
             if all(edge(p[e[0]], p[e[1]]) == e for p in group)]
    return single + pairs


def close(graph, group, start):
    done = set(start)
    while True:
        new = {i for i in graph if i not in done
               and any(all(p[j] == j for p in group if p[i] == i)
                       for j in graph[i] & done)}
        if not new:
            return done
        done.update(new)


def trees(vertices, edges, group):
    # Independent control: try each n-1 edge subset, test symmetry and reach.
    for candidate in combinations(sorted(edges), len(vertices) - 1):
        sub = frozenset(candidate)
        if all(image(sub, p) == sub for p in group):
            if reach(neighbours(vertices, sub), {0}) == set(vertices):
                yield sub


def codes(n):
    vertices = tuple(range(n))
    pairs = tuple(combinations(vertices, 2))
    perms = list(permutations(vertices))
    visited = set()
    connected = seeded = success = minimal = classes = 0
    for size in range(len(pairs) + 1):
        for subset in combinations(pairs, size):
            graph = frozenset(subset)
            if graph in visited:
                continue
            orbit = set()
            group = []
            # One parent per pair. Reverse the parent order, rename tips.
            for p in perms:
                rows = [(p[i], p[j]) for i, j in reversed(subset)]
                renamed = shared(rows)
                assert renamed == image(graph, p)
                orbit.add(renamed)
                if renamed == graph:
                    group.append(p)
            count = len(orbit)
            assert count * len(group) == factorial(n)
            assert visited.isdisjoint(orbit)
            visited.update(orbit)
            adj = neighbours(vertices, graph)
            if len(reach(adj, {0})) < n:
                continue
            connected += count
            classes += 1
            seed = roots(adj, graph, group)
            seeded += bool(seed) * count
            test = any(len(close(adj, group, s)) == n for s in seed)
            brute = list(trees(vertices, graph, group))
            assert bool(brute) == test
            success += count * test
            if size == n - 1:
                assert brute == [graph]
                minimal += count
                for e in graph:
                    assert len(reach(neighbours(vertices, graph - {e}), {0})) < n
    assert len(visited) == 2 ** comb(n, 2)
    print(n, len(visited), connected, classes, minimal, seeded, success, seeded-success)


def witnesses():
    vertices = range(6)
    cycle = {edge(i, (i+1) % 6) for i in vertices}
    split = set(combinations(range(3), 2)) | set(combinations(range(3, 6), 2))
    for rows in ([], [tuple(vertices)], [(0,), (1,)]):
        assert not shared(rows)
    for g in (cycle, split):
        a = neighbours(vertices, shared(g))
        assert set(map(len, a.values())) == {2}
        print("local2", sorted(g), "from0", sorted(reach(a, {0})))
    square = frozenset([(0, 1), (1, 2), (2, 3), (0, 3), (0, 4)])
    v = range(5)
    a = neighbours(v, square)
    group = [p for p in permutations(v) if image(square, p) == square]
    assert len(group) == 2 and not list(trees(v, square, group))
    for s in roots(a, square, group):
        end = close(a, group, s)
        assert end == ({1, 2, 3} if s == {2} else {0, 1, 3, 4})
        print("square+leaf", sorted(s), "closure", sorted(end))
    restricted = [p for p in group if p[1] == 1]
    assert len(list(trees(v, square, restricted))) == 4
    print("square+leaf marked1 invariant trees 4")
    # No extra vertices or channels coalescing distinct components.
    assert shared([(0, 1), (1, 2), (0, 1), (0, 1, 2)]) == {(0, 1), (1, 2)}


if __name__ == "__main__":
    print("K total connected connected_classes trees seeds tree_possible seeds_only")
    for k in range(2, 7):
        codes(k)
    witnesses()
