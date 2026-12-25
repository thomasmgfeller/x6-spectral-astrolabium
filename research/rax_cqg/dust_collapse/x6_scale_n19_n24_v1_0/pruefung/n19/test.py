# SPDX-License-Identifier: Apache-2.0
"""N19. Exact transport and arbitrary-cut conservation on incidence orders."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import lcm
from heapq import heapify, heappop, heappush
import runpy

if not __debug__:
    raise SystemExit("Run without -O")
here = Path(__file__).resolve().parent
n15 = runpy.run_path(str(here.parent / "ref/n15/test.py"))


def transport(past, graphs, rule, injection=False):
    start = graphs[0]
    supply = {v: (F(max(len(ns)-2, 0)) if rule == "branch" else F((len(ns)-2)**2, 2))
              for v, ns in start.items()}
    if injection:
        supply.update({v: F(1, 7*len(graphs[2])) for v in graphs[2]})
    mass = defaultdict(F, supply)
    edges = {}
    for g, h in zip(graphs, graphs[1:]):
        born = {frozenset(past[v].intersection(g)): v for v in h}
        assert len(born) == len(h)
        for v, ns in g.items():
            weights = {u: (len(g[u]) if rule == "weighted" else 1) for u in ns}
            scale = sum(weights.values())
            assert scale > 0
            for u, k in weights.items():
                c = born[frozenset([v, u])]
                edges[v, c] = mass[v]*k/scale
                mass[c] += edges[v, c]
    return supply, dict(mass), edges


def balance(supply, mass, edges, last):
    """Independent divergence on the complete incidence diagram, terminal outflow included."""
    credited = defaultdict(F, supply)
    spent = defaultdict(F, {v: mass[v] for v in last})
    for (u, v), x in edges.items():
        assert x >= 0
        credited[v] += x
        spent[u] += x
    return all(credited[v] == spent[v] == x for v, x in mass.items())


def cuts(past, graphs, supply, mass, edges):
    """Two linear extensions with mixed cuts, direct sum at each rank of the growing ideal."""
    last = graphs[-1]
    children = defaultdict(list)
    parents = defaultdict(list)
    for v, w in edges:
        children[v].append(w)
        parents[w].append(v)
    scale = lcm(*(x.denominator for values in (supply,mass,edges) for x in values.values()))
    def units(x):
        return x.numerator * (scale // x.denominator)
    count = 0
    for sign in (1, -1):
        done, frontier = set(), {}
        def order(u):
            return -len(past[u]), -sign*u, u
        free = [order(u) for u in graphs[0]]
        heapify(free)
        entered = 0
        while free:
            # Choose the deepest ready element before consuming all initial vertices.
            v = heappop(free)[2]
            assert past[v] <= done
            done.add(v)
            entered += units(supply.get(v, 0))
            for u in parents[v]:
                if edges[u, v]:
                    del frontier[u, v]
            for w in children[v]:
                x = edges[v, w]
                if x:
                    frontier[v, w] = units(x)
                if past[w] <= done:
                    heappush(free, order(w))
            if v in last and mass[v]:
                frontier[v, None] = units(mass[v])
            # Omit zero terms from direct frontier sum.
            assert sum(frontier.values()) == entered
            count += 1
        assert done == past.keys()
    return count


def check():
    assert sha256((here/"Plan.md").read_bytes()).hexdigest() == "9858b791a9d2b94a729af64196c804ef511fc1fdaf232fee45ba76e0097af3cf"
    print("m d n D0-D5 profiles_differ(t1..5) branch_differ(t1..5) mixed_prefix_checks")
    stats = Counter()
    for m in n15["sizes"]:
        for d in range(m-3):
            past = n15["history"](n15["seed"](m, d))
            gs = n15["recover"](past)
            assert len(gs) == 6
            ds = [n15["defect"](g) for g in gs]
            assert ds[0] == int(d > 0)
            if d in (1, 2):
                hist = [Counter(len(s) for s in g.values() if len(s) != 2) for g in gs[:2]]
                assert hist == [Counter({1:1, 3:1}), Counter({3:2}) if d == 1 else Counter({1:1, 3:3})]
            ren = {i: sha256(str(i).encode()).digest() for i in past}
            assert len(set(ren.values())) == len(past)
            alt = {ren[i]: {ren[j] for j in past[i]} for i in reversed(past)}
            gs2 = n15["recover"](alt)
            results = []
            checks = 0
            for rule, extra in [("equal", False), ("weighted", False), ("branch", False),
                                ("equal", True), ("weighted", True)]:
                s, q, e = transport(past, gs, rule, extra)
                assert past.keys() == q.keys() and balance(s, q, e, gs[-1])
                assert len(e) == 2*(len(past)-m)
                for t, g in enumerate(gs):
                    assert sum(q[v] for v in g) == ds[0] + F(int(extra and t >= 2), 7)
                s2, q2, e2 = transport(alt, gs2, rule, extra)
                assert {ren[v]: x for v, x in s.items()} == s2
                assert {ren[v]: x for v, x in q.items()} == q2
                assert {(ren[u], ren[v]): x for (u,v), x in e.items()} == e2
                if extra:
                    bad = e.copy()
                    lost = next(k for k, x in e.items() if x > 0)
                    bad[lost] = F()
                    assert not balance(s, q, bad, gs[-1])
                    stats["rejected"] += 1
                if rule == "equal":
                    checks += cuts(past, gs, s, q, e)
                results.append(q)
            flags = [''.join(str(int(any(results[0][v] != other[v] for v in g))) for g in gs[1:])
                     for other in results[1:3]]
            print(m, d, len(past), ','.join(map(str, ds)), *flags, checks)
            stats.update(histories=1, vertices=len(past), checks=checks,
                         distinct_weighted=int("1" in flags[0]), distinct_branch=int("1" in flags[1]))
    print(sorted(stats.items()))
    print("PASS N19 | conditional transport only | P3 HOLD")


if __name__ == "__main__":
    check()
