# SPDX-License-Identifier: Apache-2.0
"""Separate exact check by direct descendant sets. Times in h, reactions in h."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from hashlib import sha256

if not __debug__:
    raise SystemExit("Bitte ohne -O starten")
assert sha256(Path(__file__).with_name("Plan.md").read_bytes()).hexdigest() == (
    "72f7918916edf6e9d96992a8794aa46b2bb180dc43199a053319c945c7ca8936")

H2 = Q(19, 3528)


def initial():
    graph = {"O": (0, Q(1, 8), set())}
    for arm, times in (("A", [17, 32, 48, 56]), ("B", [8, 17, 32, 48, 56])):
        past = {"O"}
        for t in times:
            name = arm + str(t)
            graph[name] = t, Q(1, 8), past.copy()
            past.add(name)
    return graph


def layer(a, b):
    graph = initial()
    for arm, points in (("A", a), ("B", b)):
        tip = arm + "56"
        assert sum(w for t, w in points) == Q(1, 4)
        assert sum(w*t for t, w in points) == 16
        for j, (t, w) in enumerate(points):
            assert t > 56 and 0 < w < 1
            graph[arm + "_" + str(j)] = t, w, graph[tip][2] | {tip}
    return graph


def column(graph, past):
    for i in graph:
        if i in past:
            size = sum(i in graph[k][2] for k in past)
            yield i, {0: 1, 1: -9, 2: 16, 3: -8}.get(size, 0)


def solve(graph):
    F = {}
    J = dict.fromkeys(graph, Q(0))
    for j, (u, w, past) in graph.items():
        F[j] = 19
        for i, c in column(graph, past):
            assert graph[i][2] < past
            d = u - graph[i][0]
            assert d > 0
            F[j] += H2 * c * d*d
            J[i] += w * c*d
            J[j] -= w * c*d
    assert sum(J.values()) == 0
    assert H2*sum(graph[i][0]*J[i] for i in graph) == sum(
        graph[i][1]*(19-F[i]) for i in graph)
    return F, J


def parents(graph, selected):
    return set(selected).union(*(graph[i][2] for i in selected))


def baseline():
    trials = hits = 0
    for m in range(2, 9):
        for a in range(1, m):
            g = layer(*([(64, Q(1, 4*k))]*k for k in (a, m-a)))
            first = [i for i in g if "_" in i]
            for n in range(1, m+1):
                for selected in combinations(first, n):
                    # F/h² in the distance from 64. Need a repeated root > 0.
                    L, M, N = 0, 0, 3528
                    for i, c in column(g, parents(g, selected)):
                        d = 64 - g[i][0]
                        L += c
                        M += c*d
                        N += c*d*d
                        if i in selected:
                            assert c == 1 and Q(1, 8)*(72-g[i][0]) > 0
                    trials += 1
                    hits += (M == N == 0 if L == 0 else
                             M*M == L*N and M*L < 0)
    print("N35 fixed times, trials/hits", trials, hits)
    assert (trials, hits) == (3048, 0)


def witness(g, u, expected):
    old = initial()
    first = [i for i in g if "_" in i]
    F0, J0 = solve(old)
    F1, J1 = solve(g)
    assert F0 == {i: F1[i] for i in old}
    assert all(F1[i] == J1[i] == 0 for i in first)
    for i in old:
        target = {"17": -94, "32": 128, "48": -36, "56": 2}.get(i[1:], 0)
        assert J1[i]-J0[i] == target
    assert H2*sum(g[i][0]*(J1[i]-J0[i]) for i in old) == Q(19, 2)
    final = dict(g, Z=(u, Q(1, 8), parents(g, first)))
    F2, J2 = solve(final)
    assert F1 == {i: F2[i] for i in g}
    assert F2["Z"] == J2["Z"] == 0
    assert all(J2[i]-J1[i] == Q(u-g[i][0], 8) for i in first)
    assert all(J2[i] > 0 for i in first)
    assert {i: J2[i]-J1[i] for i in old if J1[i] != J2[i]} == expected
    assert H2*sum(g[i][0]*(J2[i]-J1[i]) for i in g) == Q(19, 8)
    print("m =", len(first), "moments 19/2, 19/8; z weight=1/8")
    print("site u w F(final) J0/h J1/h J2/h delta21/h")
    for i, (t, w, _) in final.items():
        print(i, t, w, F2[i], J0.get(i, "-"), J1.get(i, "-"), J2[i],
              J2[i]-J1[i] if i in g else "-")
    # Negative control. Move only Z by 1 unit.
    shifted = dict(g, Z=(u+1, Q(1, 8), parents(g, first)))
    Fs, Js = solve(shifted)
    assert Fs["Z"] and Js["Z"]


baseline()
p, q = Q(4083, 64), Q(5811, 64)
s = Q(13, 1728)
early = p, (1-s)/4
u = Q(5939, 64)
five = layer([early, (q, s/4)], [early, (q, s/8), (q, s/8)])
witness(five, u, {"A56": 2*(u-56), "A48": -(u-48), "B56": -(u-56)})
nine = layer([(64, Q(1, 12))]*3, [(94, Q(1, 24))]+[(58, Q(1, 24))]*5)
witness(nine, 128, {"A56": -72})
print("PASS new equations only | old reactions change in both cases")
