# SPDX-License-Identifier: Apache-2.0
"""Exact quotient of balanced 3 by 3 incidence tables. No random draws."""
from itertools import permutations
from math import comb
from pathlib import Path
import json

I = range(3)
S = tuple(permutations(I))
ZERO = ((0, 0, 0),) * 3

def permute(rows, col):
    a, b, c = col
    return tuple((r[a], r[b], r[c]) for r in rows)

def canonical(M):
    return min(tuple(sorted(permute(M, c))) for c in S)

def append(M, p):
    return tuple(tuple(x + int(j == p[i]) for j, x in enumerate(r))
                 for i, r in enumerate(M))

def symmetries(M):
    for col in S:
        B = permute(M, col)
        for row in S:
            if B[row[0]] == M[0] and B[row[1]] == M[1] and B[row[2]] == M[2]:
                yield row, col

def fixed(H):
    return [p for p in S if all(p[r[i]] == c[p[i]]
                                for r, c in H for i in I)]

def count_by_rows(m):
    # first two rows arbitrary compositions with no column sum exceeding m
    # inclusion-exclusion: at most one column can exceed m
    return comb(m+2, 2)**2 - 3 * sum((m-a+1)*(m-b+1)
        for a in range(m+1) for b in range(m+1-a, m+1))

def solve():
    layer = {ZERO}
    edges, counts = [], []
    for m in range(38):
        nxt, links, masses = set(), {}, {}
        for M in sorted(layer):
            H = tuple(symmetries(M))
            masses[M] = 36 // len(H)
            if m == 37:
                continue
            legal = fixed(H)
            distinct = len(set(M)) == len(set(zip(*M))) == 3
            assert bool(legal) == distinct
            dest = {p: canonical(append(M,p)) for p in S}
            nxt.update(dest.values())
            links[M] = tuple(sorted({dest[p] for p in legal}))
        assert sum(masses.values()) == count_by_rows(m)
        counts.append(masses)
        edges.append(links)
        layer = nxt
    win = set(counts[-1])
    rows = []
    for m in reversed(range(38)):
        links, w = edges[m], counts[m]
        if m < 37:
            win = {M for M in links if win.intersection(links[M])}
        blocked = {M for M in links if not links[M]}
        trap = set(w) - win - blocked
        rows.append(dict(m=m, orbits=len(w), labelled=sum(w.values()),
                         blocked=len(blocked), delayed_loss=len(trap), win=len(win),
                         win_labelled=sum(w[M] for M in win),
                         witness=min(trap) if trap else None))
    # Repeated matching succeeds through 37, its complement loses at round 3
    P = append(ZERO,S[0])
    A = tuple(tuple(1-x for x in r) for r in P)
    assert fixed(tuple(symmetries(A))) == [S[0]]
    assert not fixed(tuple(symmetries(append(A,S[0]))))
    assert not fixed(tuple(symmetries(ZERO)))
    for p in S:
        M = append(ZERO,p)
        for m in range(1,37):
            assert fixed(tuple(symmetries(M))) == [p]
            M = append(M,p)
        assert all(sum(row)==37 for row in M)
    # H4 and H5 as partial incidence observations. List invariant completions.
    for M, target in [(((2,0,0),(0,1,0),(0,0,1)), [False,True]),
                      (((2,0,0),(0,2,0),(0,0,1)), [True])]:
        H = tuple(symmetries(M))
        free = [i for i in I if sum(M[i])==1]
        results = []
        for p in permutations(free):
            E = set(zip(free,p))
            if all({(a[i],b[j]) for i,j in E} == E for a,b in H):
                B = tuple(tuple(M[i][j]+int((i,j) in E) for j in I) for i in I)
                results.append(bool(fixed(tuple(symmetries(B)))))
        assert sorted(results) == target
    return rows[::-1]

if __name__ == '__main__':
    data = solve()
    Path('wahl.json').write_text(json.dumps(data, indent=2)+'\n', encoding='utf-8')
    print({k:sum(row[k] for row in data) for k in data[0] if k not in ('m','witness')})
