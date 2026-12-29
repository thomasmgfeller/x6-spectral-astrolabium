# SPDX-License-Identifier: Apache-2.0
"""N619–N628. Deterministic validator for the labelled N616 rule, including halt."""
from collections import Counter, defaultdict, deque
from itertools import product
from math import comb, factorial
import json

if not __debug__:
    raise SystemExit("Remove -O and -OO")
Q = 37
I = range(3)
E = list(product(I, repeat=2))
G = range(512)
ALL = 7
STOP = (Q, 0, 0)


def proposal(g):
    edges = [e for i, e in enumerate(E) if g >> i & 1]
    return tuple(tuple(sum(e[s] == i for e in edges) for i in I) for s in (0, 1))


degrees = list(map(proposal, G))


def support(v):
    return sum((x > 0) << i for i, x in enumerate(v))


masks = [tuple(map(support, d)) for d in degrees]


def accept_mask(g, a, b):
    left, right = masks[g]
    return g != 0 and (g.bit_count() == left.bit_count() == right.bit_count()
                       and left & a == left and right & b == right)


def advance(s, g):  # called for accepted proposals only
    m, a, b = s
    u, v = masks[g]
    if a != u:
        return m, a ^ u, b ^ v
    return STOP if m+1 == Q else (m+1, ALL, ALL)


def counters(s):
    return tuple(tuple(s[0] + (s != STOP and not a >> i & 1) for i in I)
                 for a in s[1:])


def allowed(z, d):
    return min(z) < Q and any(d) and all(v <= (x == min(z)) for x, v in zip(z, d))


def partition(states, inputs, nxt):
    # Terminal state gives output zero and loops on all queries.
    color = [0]*len(states)
    trace = [1]
    while True:
        labels, new = {}, []
        for s in range(len(states)):
            sig = tuple((g in nxt[s], color[nxt[s].get(g, s)]) for g in inputs)
            new.append(labels.setdefault(sig, len(labels)))
        if new == color:
            return trace
        assert len(labels) > trace[-1]
        trace.append(len(labels))
        color = new


def compute():
    # Reachable mask states from singleton inputs only.
    single = [1 << i for i in range(9)]
    initial = (0, ALL, ALL)
    queue = deque([initial])
    seen = {initial}
    while queue:
        s = queue.popleft()
        for g in single:
            if accept_mask(g, *s[1:]):
                dest = advance(s, g)
                if dest not in seen:
                    queue.append(dest)
                    seen.add(dest)
    states = sorted(seen)
    index = {s: j for j, s in enumerate(states)}
    assert len(states) == 19*Q+1 and STOP in index
    assert len(set(map(counters, states))) == len(states)

    # Check independent six-counter rule and both local votes against all edges.
    votes = {z: [allowed(z, d) for d in product(range(4), repeat=3)]
             for z in {v for s in states for v in counters(s)}}
    ids = {d: j for j, d in enumerate(product(range(4), repeat=3))}
    queries = [(ids[l], ids[r]) for l, r in degrees]
    nxt = []
    by_count, by_size, table = Counter(), Counter(), {}
    for j, s in enumerate(states):
        m, a, b = s
        n = a.bit_count()
        x, y = counters(s)
        assert n == b.bit_count() and sum(x) == sum(y)
        assert sum(x) == (3*Q if s == STOP else 3*m+3-n)
        by_count[sum(x)] += 1
        vx, vy = votes[x], votes[y]
        row = {}
        for g, (u, v) in enumerate(queries):
            ok = vx[u] and vy[v]
            assert ok == accept_mask(g, a, b)
            if not ok:
                continue  # both validators leave their states unchanged
            dest = advance(s, g)
            l, r = degrees[g]
            check = tuple(tuple(c+h for c, h in zip(z, d)) for z, d in [(x,l),(y,r)])
            assert counters(dest) == check
            row[g] = index[dest]
            by_size[g.bit_count()] += 1
        assert len(row) == sum(comb(n, k)**2*factorial(k) for k in range(1, n+1))
        key = f"{a},{b}"
        assert table.setdefault(key, list(row)) == list(row)
        nxt.append(row)
    assert len(votes) == 7*Q+1 and max(by_count.values()) == 9
    assert len(table) == 20 and by_size == {1:1998, 2:1332, 3:222}
    viable = table['7,7']
    assert len(viable) == 33
    # Non-viable inputs always reject and loop, so they cannot split classes.
    short = partition(states, viable, nxt)
    long = partition(states, single, nxt)
    assert short[-1] == long[-1] == len(states)
    assert short[1] == long[1] == 20
    assert len(short)-1 == Q and len(long)-1 == 3*(Q-1)+1

    # Inverse ambiguity at fixed proposal. All other proposals are identity.
    largest = 0
    for g in viable:
        fibres = Counter(row.get(g, j) for j, row in enumerate(nxt))
        largest = max(largest, max(fibres.values()))
        assert len({(g in row, row.get(g, j)) for j, row in enumerate(nxt)}) == len(states)
    start = index[initial]
    once = nxt[start][1]
    assert largest == 2 and 1 not in nxt[once]

    triple = [g for g in G if g.bit_count() == 3]
    left111 = [g for g in triple if degrees[g][0] == (1,1,1)]
    full = [g for g in left111 if g in viable]
    assert (len(triple), len(left111), len(full)) == (84,27,6)
    assert 273 in full and 265 in left111 and 265 not in full
    fibres = defaultdict(list)
    for g in viable:
        fibres[degrees[g]].append(g)
    assert max(map(len, fibres.values())) == 6
    assert len(fibres) == 19
    return dict(limit=Q, reachable=len(states), single_side=len(votes), checks=len(states)*512,
                accepted=sum(by_size.values()), accepted_by_size=dict(by_size),
                classes_by_depth=dict(all=short, singleton=long), fixed_G_max_preimages=largest,
                proposal_bits='bit 3*i+j selects (i,j), i,j = 0,1,2',
                mask_bits='bit i for available branch i, 0,0 for halt',
                accepted_by_masks=table, full_matchings=full, triple_count=len(triple),
                left111=left111, collision=[states[start],states[once]],
                multiplicity_at_known_total=[by_count[t] for t in range(3*Q+1)])


if __name__ == '__main__':
    print(json.dumps(compute(), sort_keys=True, indent=2))
