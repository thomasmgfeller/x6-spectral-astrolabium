# SPDX-License-Identifier: Apache-2.0
"""N709–N718. Exact weighted paths and two tests of coherent maps."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
import json
from pathlib import Path

V = range(3)
PERMS = tuple(permutations(V))
GROUP = tuple(product(PERMS, repeat=2))
MOVES = tuple(tuple(int(p[i] == j) for i in V for j in V) for p in PERMS)
I, T, S, C, D, _ = MOVES  # (), (23), (12), (123), (132), (13)
ZERO, J = (0,) * 9, (1,) * 9


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def key(x):
    # Minimise over all row orders by sorting after each column permutation.
    a, b, c = x[:3], x[3:6], x[6:]
    return min(sum(tuple(sorted(((a[i], a[j], a[k]), (b[i], b[j], b[k]),
                                (c[i], c[j], c[k])))), ()) for i, j, k in PERMS)


def relabel(x, g):
    r, c = g
    return tuple(x[3*i+j] for i in r for j in c)


def fixed(x):
    stabilizer = [g for g in GROUP if relabel(x, g) == x]
    return [p for p in MOVES if all(relabel(p, g) == p for g in stabilizer)]


def covariance():
    assert len(GROUP) == 36
    for g in GROUP:
        images = [relabel(p, g) for p in MOVES]
        assert sorted(images) == sorted(MOVES)
        for x in (ZERO, J, add(I, T)):
            for p, q in zip(MOVES, images):
                assert relabel(add(x, p), g) == add(relabel(x, g), q)
    assert all({relabel(p, g) for g in GROUP} == set(MOVES) for p in MOVES)
    assert not fixed(ZERO) and not fixed(J) and fixed(add(C, D)) == [I]
    assert add(add(C, D), I) == J
    for p in MOVES:
        a = ZERO
        for m in range(38):
            assert a == tuple(m*x for x in p)
            assert all(sum(a[3*i:3*i+3]) == sum(a[i::3]) == m for i in V)
            if m:
                assert fixed(a) == [p]
            if m < 37:
                a = add(a, p)
    # Independent local choices, two separate matching registers, common one.
    one_side = sum(len(set(t)) == 3 for t in product(V, repeat=3))
    separate = sum(p == q for p, q in product(MOVES, repeat=2))
    assert (one_side, separate) == (6, 6)
    return dict(renamings=len(GROUP), moves=len(MOVES), weight="1/6",
                independent_rows=str(F(one_side, 27)),
                separate_matchings=str(F(separate, 36)),
                shared_matching="1", contacts_at_stop=sum(a),
                fresh_draws=37, repeat_draws=1, seed=None)


def weighted_paths():
    # ways = all histories. clean excludes visits to an N692 obstruction
    # after the initial draw and before the terminal layer.
    ways, clean = Counter({ZERO: 1}), Counter({ZERO: 1})
    rows = []
    for m in range(38):
        assert sum(ways.values()) == 6**m
        obstruction = {x for x in ways if m < 37 and
                       (len({x[3*i:3*i+3] for i in V}) < 3 or
                        len({x[i::3] for i in V}) < 3)}
        if m:
            for x in obstruction:
                clean.pop(x, None)
        rows.append(dict(m=m, classes=len(ways), histories=str(6**m),
                         deterministic_blocks=len(obstruction),
                         at_block=str(sum(ways[x] for x in obstruction)),
                         no_return_to_block=str(sum(clean.values()))))
        if m == 2:
            assert (ways[key(add(I, I))], ways[key(add(I, T))],
                    ways[key(add(I, C))]) == (6, 18, 12)
        if m == 3:
            assert ways[J] == 12
        if m == 37:
            break
        nxt, safe = Counter(), Counter()
        for x, count in ways.items():
            for p in MOVES:
                child = key(add(x, p))
                nxt[child] += count
                if x in clean:
                    safe[child] += clean[x]
        ways, clean = nxt, safe
    assert sum(t["classes"] for t in rows) == 66092
    assert sum(t["deterministic_blocks"] for t in rows) == 775
    return dict(layers=rows, revisit=str(1-F(sum(clean.values()), 6**37)))


def audit():
    supports = {p: {add(p, q) for q in MOVES} for p in MOVES}
    assert all(len(v) == 6 for v in supports.values())
    for p, q in combinations(MOVES, 2):
        assert supports[p] & supports[q] == {add(p, q)}
        assert any(relabel(p, g) == q and relabel(q, g) == p for g in GROUP)
    # First two input orbits with two common output orbits.
    layer = {ZERO}
    maxima = []
    for m in range(4):
        arcs = {x: {key(add(x, p)) for p in MOVES} for x in layer}
        maxima.append(max((len(a & b) for a, b in combinations(arcs.values(), 2)),
                          default=0))
        for x in layer:
            assert x == min(relabel(x, g) for g in GROUP)
        if m == 2:
            previous = arcs
        layer = set().union(*arcs.values())
    assert maxima == [0, 0, 1, 2]
    w = add(I, T)
    a, b = add(w, I), add(w, S)
    x, y = add(a, S), add(a, C)
    assert key(x) == key(add(b, I)) and key(y) == key(add(b, T))
    assert key(a) != key(b) and key(x) != key(y)
    # Matrices below contain integer numerators, each column is normalised
    # by its Euclidean length. Signs determine the relative phase.
    def isometry(graph, columns):
        assert set(columns) == set(graph)
        for u, col in columns.items():
            assert col and set(col) <= graph[u]
        for c, d in combinations(columns.values(), 2):
            assert sum(v*d.get(k, 0) for k, v in c.items()) == 0
    i2, i3 = add(I, I), add(add(I, I), I)
    e = add(add(C, D), C)
    for sign in (1, -1):
        step1 = {key(w): {key(a): 1, key(b): sign},
                 key(i2): {key(i3): 1}, key(add(C, D)): {J: 1}}
        step2 = {key(a): {key(x): 1, key(y): 1},
                 key(b): {key(x): 1, key(y): -1},
                 key(i3): {key(add(i3, I)): 1}, J: {key(add(J, I)): 1},
                 key(e): {key(add(e, D)): 1}}
        isometry(previous, step1)
        isometry(arcs, step2)
    phase_test = []
    for z in (1, 1j, -1, -1j):  # exact dyadic arithmetic at these four phases
        def square(t):
            return F(t.real)**2 + F(t.imag)**2
        px, py = square((1+z)/2), square((1-z)/2)
        mixed = square(1/2) + square(z/2)
        assert px + py == 1 and mixed == F(1, 2)
        phase_test.append(dict(quarters=len(phase_test), X=str(px), Y=str(py),
                               dephased_X=str(mixed)))
    return dict(labelled_pairs=len(list(combinations(MOVES, 2))),
                common_child=1, uniform_overlap_modulus="1/6",
                maximum_common_outputs=maxima,
                orbit_keys={k: key(v) for k, v in zip("WABXY", (w, a, b, x, y))},
                dimensions=[len(previous), len(arcs), len(layer)], phases=phase_test)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    result = dict(law=covariance(), interference=audit(), iid=weighted_paths())
    Path("partner.json").write_text(json.dumps(result, sort_keys=True, indent=2)+"\n",
                                    encoding="utf-8")
