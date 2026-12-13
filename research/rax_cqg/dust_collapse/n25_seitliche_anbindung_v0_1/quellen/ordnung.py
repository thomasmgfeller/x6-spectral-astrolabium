"""Old past sets for extensions of the labelled, transitively closed N23 order."""
from itertools import combinations

LAYERS = (1, -9, 16, -8, 0)
FREE = set(range(23)) - {0, 1, 2, 3, 7, 8, 9, 10}


def relation(n22, n23):
    edges = set(map(tuple, n22["relation"]))
    edges.update((i, 22) for i in n23["Vergangenheit_22"])
    edges.update((22, j) for j in n23["Zukunft_22"])
    assert len(edges) == 161 and not any(i == 21 for i, j in edges)
    assert all((i, k) in edges for i, j in edges for h, k in edges if h == j)
    return edges


def ideals(edges):
    past = {j: {i for i, k in edges if k == j} for j in range(23)}
    order = sorted(past, key=lambda i: (len(past[i]), i))
    sets = [frozenset()]
    for j in order:
        sets += [s | {j} for s in sets if past[j] <= s]
    selected = [s for s in sets if 21 in s]
    # Independent generation from all subsets of the optional old vertices.
    mandatory = past[21] | {21}
    optional = sorted(past.keys() - mandatory)
    second = {frozenset(mandatory | set(t)) for n in range(len(optional) + 1)
              for t in combinations(optional, n) if all(past[i] <= mandatory | set(t) for i in t)}
    assert set(selected) == second and len(selected) == len(second)
    return sorted(selected, key=lambda s: (len(s), sorted(s)))


def coefficients(edges, past, middle=frozenset()):
    return {i: LAYERS[min(4, sum((i, j) in edges for j in past) + int(i in middle))]
            for i in past}
