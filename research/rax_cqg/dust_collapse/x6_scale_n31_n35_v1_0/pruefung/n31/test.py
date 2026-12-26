# SPDX-License-Identifier: Apache-2.0
"""N31. Exact circulation with adjustable residence factors, Python 3.12."""
from collections import deque, defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from json import dumps, loads
from pathlib import Path

if not __debug__:
    raise SystemExit("assertions required")

# Archive reconstruction from N26 (Apache-2.0).
HASH = {
    25: "2641b13ea11a8c25e72d13c643a8cda9f953eab78315376f67b2358502314874",
    26: "794267548f5a863aea95e57e7d68098c55254b96ee1bad2fade807eb99f6bbdd",
}
def archive(n):
    links = {(0, 1), (0, 17), (0, 20), (1, 2), (1, 22), (2, 3), (2, 15),
             (3, 4), (3, 5), (3, 6), (4, 11), (4, 13), (4, 23), (5, 11),
             (5, 13), (5, 23), (6, 12), (6, 13), (6, 23), (7, 8), (8, 9),
             (9, 10), (11, 12), (12, 14), (13, 14), (14, 7), (15, 16),
             (16, 18), (16, 19), (17, 18), (17, 22), (18, 7), (19, 7),
             (19, 21), (20, 18), (20, 22), (21, 23), (22, 7), (22, 21)}
    links |= ({(23, 24)} if n == 25 else
              {(4, 24), (5, 24), (6, 24), (21, 24), (23, 25), (24, 25)})
    past = {j: {i for i, v in links if v == j} for j in range(n)}
    for h in range(n):
        for a in past.values():
            if h in a:
                a.update(past[h])
    rel = sorted((i, j) for j, p in past.items() for i in p)
    assert sha256(dumps(rel, separators=(",", ":")).encode()).hexdigest() == HASH[n]
    return past, links


def solve(w, edges):
    # Each i is split into i (entry) and i+100 (exit).
    n = sorted(w)
    s, t = -1, -2
    total = sum(w.values())
    ratio = Q(1)
    while True:
        a, b = ratio.numerator, ratio.denominator
        cap = defaultdict(int)
        nbr = defaultdict(list)

        def add(u, v, c):
            assert u != v and v not in nbr[u] and c >= 0
            nbr[u].append(v)
            nbr[v].append(u)
            cap[u,v] = c

        for i in n:
            add(s, i+100, b*w[i])
            add(i, t, b*w[i])
            add(i, i+100, (a-b)*w[i])
        for i, j in sorted(edges):
            add(i+100, j, b*total+1)
        value = 0
        while True:
            prev = {s: None}
            queue = deque([s])
            while queue and t not in prev:
                u = queue.popleft()
                for v in nbr[u]:
                    if v not in prev and cap[u,v]:
                        prev[v] = u
                        queue.append(v)
            if t not in prev:
                break
            path = []
            v = t
            while v != s:
                path.append((prev[v], v))
                v = prev[v]
            delta = min(cap[e] for e in path)
            for u, v in path:
                cap[u,v] -= delta
                cap[v,u] += delta
            value += delta
        if value == b*total:
            break
        incoming = {i for i in n if i in prev}
        outgoing = {i for i in n if i+100 in prev}
        left, right = sorted(outgoing-incoming), sorted(incoming-outgoing)
        assert all(i not in outgoing or j in incoming for i, j in edges)
        num, den = sum(w[i] for i in left), sum(w[j] for j in right)
        assert num*b-den*a == b*total-value > 0 and den > 0
        ratio = Q(num, den)
    for v in n:
        x = sum(cap[j,i+100] for i,j in edges if i == v)
        y = sum(cap[j,i+100] for i,j in edges if j == v)
        assert x == y and b*w[v] <= x <= a*w[v]
    assert ratio > 1
    return ratio, left, right


def freedom(edges):
    # Preserve both input and output totals. Bipartite incidence matrix.
    comp = {x:{x} for i,j in edges for x in (i,j+100)}
    for u, v in sorted(edges):
        merged = comp[u] | comp[v+100]
        for x in merged:
            comp[x] = merged
    return len(edges)-len(comp)+len(set(map(frozenset, comp.values())))


def alternatives(w, edges, past, n):
    # Auxiliary unit flow split equally. Change four flows by a balanced cycle.
    flow = {}
    for i in sorted(w, key=lambda x: len(past[x])):
        q = Q(i == 0) + sum(f for (u,v),f in flow.items() if v == i)
        children = [j for u,j in edges if u == i]
        if not children:
            children = [-1]
        for j in children:
            flow[i,j] = q/len(children)
    cycle = {(4,11):1, (5,13):1, (4,13):-1, (5,11):-1}
    step = min(flow[e] for e in cycle)/2
    assert step > 0
    other = {e:f+step*cycle.get(e,0) for e,f in flow.items()}
    assert sum(other[i,-1] for i in (10, n-1)) == 1
    for i in w:
        q = sum(f for (u,v),f in flow.items() if u == i)
        assert q == sum(f for (u,v),f in other.items() if u == i)
        assert q == Q(i == 0)+sum(f for (u,v),f in other.items() if v == i)
        assert w[i]/q > 0
    return step


raw = Path(__file__).with_name("Zeugen.json").read_bytes()
assert sha256(raw).hexdigest() == "2047293cea1892d5f41bfb3bb67708f594993819d59d12d0f99ee2269cc78ce0"
rows = loads(raw)
assert len(rows) == 22
print("n d arcs demand capacity lower_x1e8 upper_x1e8 swap dim")
for row in rows:
    n = row["n"]
    past, links = archive(n)
    w = dict(enumerate(row["center"][n:]))
    assert {j for j in w if w[j] == 0} == {15,17,20,22}
    w = {i:v for i,v in w.items() if v}
    assert min(w.values()) > 0 and w[0] == w[3] == 10**72//8
    assert {i for i,j in links if j == 16} == {15}
    trans = {(i,j) for i in w for j in w if i in past[j]}
    reduced = {(i,j) for i,j in trans if not any((i,k) in trans and (k,j) in trans for k in w)}
    assert {v for v in w if not any((v,j) in reduced for j in w)} == {10,n-1}
    assert (2,16) in reduced and (3,16) not in trans and (16,3) not in trans
    d = Q(10**8+1, min(w.values()))
    for kind, es in [("all", trans), ("red", reduced)]:
        r, u, v = solve(w, es | {(10,0),(n-1,0)})
        lo, hi = r*(1-d)/(1+d), r*(1+d)/(1-d)
        assert hi-lo < Q(1,10**44) and lo > 1
        step = alternatives(w, es, past, n)
        rank_defect = freedom(es)
        assert rank_defect > 0
        assert u == [21] and v == ([n-1] if kind == "all" else list(range(23,n-1)))
        assert r == Q(w[21],sum(w[i] for i in v))
        print(n, row["d"], kind, u, v, int(lo*10**8), -(-hi*10**8//1), step, rank_defect)
print("PASS N31 | 22 boxes x 2 transport graphs | conditional only")
