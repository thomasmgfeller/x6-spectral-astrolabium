# SPDX-License-Identifier: Apache-2.0
"""Independent finite audit for X6-SCALE N739–N748. No weights or dynamics."""
from collections import Counter, defaultdict
from itertools import product
import json
from math import prod
from pathlib import Path


# Words name bijections. An edge is its integer index 3*left + right.
code = dict(I="ABC", T="ACB", S="BAC", C="BCA", D="CAB", R="CBA")
edges = {c: frozenset(3*i + "ABC".index(j) for i, j in enumerate(s))
         for c, s in code.items()}
letters = {p: c for c, p in edges.items()}
# Identity and 3-cycles have respectively 3 and 0 fixed points.
sgn = {c: (-1 if len(p & edges["I"]) == 1 else 1) for c, p in edges.items()}
V = range(9)
G = tuple(product(code, repeat=2))


def sign(word):
    return prod(sgn[c] for c in word)


def transport(g, c):
    l, r = map(code.get, g)
    f = frozenset(3*"ABC".index(l[k//3]) + "ABC".index(r[k%3]) for k in edges[c])
    return letters[f]


rename = {g: str.maketrans({c: transport(g, c) for c in code}) for g in G}


def matrix(word):
    counts = Counter(edge for c in word for edge in edges[c])
    return "".join(str(counts[k]) for k in V)  # only lengths <= 4


def tally(counter):
    return dict(plus=counter[1], minus=counter[-1])


def run():
    assert len(letters) == 6 and len(G) == 36
    for c, s in code.items():
        inv = sum(x > y for i, x in enumerate(s) for y in s[i+1:])
        assert sgn[c] == (-1)**inv
    for g in G:
        assert all(sgn[transport(g, c)] == sign(g)*sgn[c] for c in code)
    # Every cell compares one even coefficient and one odd coefficient.
    cells = [edges[p] & edges[q] for p, q in G if sgn[p] == 1 and sgn[q] == -1]
    assert all(len(x) == 1 for x in cells) and set.union(set(), *cells) == set(V)

    # Enumerate literal words, then relabel every word before counting classes.
    classes, layers = {}, []
    for n in range(1, 5):
        labelled, grouped = defaultdict(Counter), defaultdict(Counter)
        for seq in product(code, repeat=n):
            word = "".join(seq)
            m, s = matrix(word), sign(word)
            orbit = set()
            for g in G:
                other = word.translate(rename[g])
                assert sign(other) == sign(g)**n * s
                orbit.add(matrix(other))
            k = min(orbit)
            assert classes.setdefault(m, k) == k
            labelled[m][s] += 1
            grouped[k][s] += 1
        ambiguous = {m for m in labelled if len(labelled[m]) == 2}
        assert ambiguous == {m for m in labelled if "0" not in m}
        if n == 3:
            assert matrix("ICD") == matrix("TSR") == "111111111"
            assert sign("ICD") == 1 and sign("TSR") == -1
            assert labelled["111111111"] == {1: 6, -1: 6}
        if n == 4:
            assert ambiguous == {matrix("ICD"+c) for c in code}
            assert all(labelled[m] == {1: 12, -1: 24} for m in ambiguous)
        assert sum(sum(h.values()) for h in grouped.values()) == 6**n
        layers.append(dict(rounds=n, words=6**n, matrices=len(labelled),
                           ambiguous_matrices=sorted(ambiguous),
                           class_signs={k: tally(h) for k, h in grouped.items()}))
    assert [row["matrices"] for row in layers] == [6, 21, 55, 120]
    assert [len(row["class_signs"]) for row in layers] == [1, 3, 5, 9]

    def key(w):
        return classes[matrix(w)]

    W = "IT"
    stab = [g for g in G if matrix(W.translate(rename[g])) == matrix(W)]
    assert len(stab) == 4 and Counter(map(sign, stab)) == {1: 2, -1: 2}
    mid = {key("ITI"): "A", key("ITS"): "B"}
    out = {key("ITIS"): "X", key("ITIC"): "Y"}
    assert len(mid) == len(out) == 2
    assert grouped[key("ITIS")] == {1: 216} and grouped[key("ITIC")] == {-1: 432}
    paths, suffix, by_class = [], defaultdict(list), defaultdict(Counter)
    for seq in product(code, repeat=4):
        w = "".join(seq)
        if key(w[:2]) != key(W):
            continue
        route = mid[key(w[:3])] + out.get(key(w), "-")
        if route[1] != "-":
            by_class[route][sign(w[2:])] += 1
        if w[:2] == W:
            suffix[route].append(w[2:])
            paths.append(dict(word=w, route=route, matrix=matrix(w), key=key(w),
                              step3=sgn[w[2]], step4=sgn[w[3]], pair=sign(w[2:])))
    assert len(paths) == 36
    for route, size, s in [("AX", 4, -1), ("BX", 4, -1), ("AY", 4, 1), ("BY", 8, 1)]:
        assert len(suffix[route]) == size and set(map(sign, suffix[route])) == {s}
        assert by_class[route] == {s: size*18}
        for j in (0, 1):
            assert Counter(sgn[w[j]] for w in suffix[route]) == {1:size//2, -1:size//2}
    assert matrix("ITIC") == matrix("ITCI")
    assert key("ITIC") == key("ITSS")
    assert all(matrix("IC".translate(rename[g])) != matrix("SS") for g in G)
    assert key("ITIS") != key("ITIC")
    # Columns A,B. Rows X,Y, following N716. The entries omit 1/sqrt(2).
    xa, xb, ya, yb = map(sgn.get, "SICT")
    assert xa*xb + ya*yb == -2 and xa*yb*xb*ya == 1
    assert (sign("IS"), sign("SI"), sign("IC"), sign("ST")) == (-1,-1,1,1)
    return dict(permutations=code, sign=sgn, group=len(G), W_stabilizer=stab,
                layers=layers, fixed_W=paths, from_W_class_pair_signs={
                    k: tally(h) for k, h in by_class.items()},
                N716=dict(numerators=[[xa, xb],[ya, yb]], column_overlap=-1,
                          product="1/4", isometry=False))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    Path("kontrolle.json").write_text(json.dumps(run(), indent=2, sort_keys=True)+"\n",
                                     encoding="utf-8")
    print("PASS 1296 words, 36 relabellings, 36 fixed-W continuations, parity")
