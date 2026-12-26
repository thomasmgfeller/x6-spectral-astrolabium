# SPDX-License-Identifier: Apache-2.0
"""N51. Exact increments of the open boundary gradient."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path

H = Q(19, 3528)
T = [0] + [17, 32, 48, 56]*6 + [64]*9
OPEN = {i for i, t in enumerate(T) if t >= 32}
L = [1, -9, 16, -8] + [0]*31
rows = Path(__file__).with_name('Arme.txt').read_text().splitlines()


def check(C, y, old):
    # C is the new column, y the new scaled time. The weight varies freely.
    d = {i: c*(y-T[i]) for i, c in C.items()}
    F = 19 + H*sum(v*(y-T[i]) for i, v in d.items())
    w = Q(1, 8) + F/4096
    assert 2048*(w-Q(1, 8)) == F/2
    q = {i: old[i]+w*v for i, v in d.items()}
    r = -w*sum(d.values())
    assert sum(q[i]-old[i] for i in d) + r == 0
    m = sum(T[i]*(q[i]-old[i]) for i in d) + y*r
    assert H*m == w*(19-4096*(w-Q(1, 8)))
    return w, q, r


def run(row):
    # Strict ancestry with common root. A bit-set represents each past.
    past = [0]
    for a in range(6):
        for k in range(4):
            past.append(1 | (((1 << k)-1) << (1+4*a)))
    for pair in row.split():
        past.append(1 | sum(15 << (1+4*int(a)) for a in pair))
    assert len(past) == 34

    def column(P):
        C = {}
        for i in range(34):
            if P >> i & 1:
                n = sum((P >> k & 1)*(past[k] >> i & 1) for k in range(i+1, 34))
                if L[n]:
                    C[i] = L[n]
        return C

    # Relative to the fixed preparation of the root and the 24 arm sites.
    old = [0]*34
    for P in past[25:]:
        w, q, r = check(column(P), Q(64), old)
        assert w == Q(493, 4096) and r == 0
        for i, v in q.items():
            old[i] = v
    assert old == [0] + [3*w*v for v in (-376, 512, -144, 8)]*6 + [0]*9

    stats = Counter()
    active, live = set(), set()
    for mask in range(1, 512):
        children = {25+j for j in range(9) if mask >> j & 1}
        P = 0
        for j in children:
            P |= past[j] | (1 << j)
        C = column(P)
        assert set(C) <= OPEN and all(C[j] == 1 for j in children)
        w, q, r = check(C, Q(65), old)
        assert 0 < w < 1 and all(q[i] != old[i] for i in C)
        active.update(C)
        A, B = sum(C.values()), sum(c*T[i] for i, c in C.items())
        if not A:
            stats['singular' if B else 'family'] += 1
            continue
        y = Q(B, A)
        if y <= 64:
            stats['early'] += 1
            continue
        w, q, r = check(C, y, old)
        assert r == 0
        if not 0 < w < 1:
            stats['weight'] += 1
            continue
        assert all(q[j] == w*(y-64) > 0 for j in children)
        assert all(q[i] != old[i] for i in C)
        live.update(C)
        stats[len(children)] += 1
    assert stats.total() == 511 and active == OPEN
    return stats, len(live)


total = Counter()
print('class | free by size 1..9 | early singular family weight | support free')
for k, row in enumerate(rows, 1):
    stats, size = run(row)
    print(k, '|', *(stats[r] for r in range(1, 10)), '|',
          *(stats[s] for s in ('early', 'singular', 'family', 'weight')), '|', size)
    if k in (8, 9):
        assert stats[3] == 72
    total.update(stats)
assert total.total() == 4599
print('free', sum(total[r] for r in range(1, 10)), 'of', total.total())
print('PASS open support', len(OPEN), 'old sites | translation and moment')
