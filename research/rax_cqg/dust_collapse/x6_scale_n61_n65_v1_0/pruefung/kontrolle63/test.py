# SPDX-License-Identifier: Apache-2.0
"""Direkte rationale Intervallschranke aus der transitiven Ordnung."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter

H, d = Q(19,3528), Q(144,35)
A, B = Q(49,200), Q(401,200)
C = (1, -9, 16, -8)
base, links = [0], [[]]
for a in range(6):
    for j, u in enumerate((17,32,48,56)):
        links.append([len(base)-1 if j else 0])
        base.append(u)
for a in (0,2,4):
    for _ in range(3):
        links.append([4*a+4,4*a+8])
        base.append(64)
links.extend([[25,26,28,29,31],[34],[35],[36],[37]])
past, cols = [], []
for j, direct in enumerate(links):
    old = set(direct).union(*(past[i] for i in direct))
    past.append(old)
    col = {}
    for i in old:
        k = sum(i in past[m] for m in old)
        if k < 4:
            col[i] = C[k]
    cols.append(col)
assert min(cols[37]) >= 25 and min(cols[38]) >= 34
assert [sum(c for i,c in col.items() if i<25) for col in cols[34:37]] == [30,-16,-16]


def times(r,s):
    return base + [64+d,64+d*(1+r),64+d*(1+r+s)]


def enclosure(r0,r1,s0,s1):
    lo, hi = times(r0,s0), times(r1,s1)
    low, high = 0, 0
    for j in range(34,37):
        small, large = 531, 531
        for i,c in cols[j].items():
            # All three times and all differences are monotone in r and s.
            assert 0 < lo[j]-lo[i] <= hi[j]-hi[i]
            pair = [H*c*(t[j]-t[i])**2 for t in (lo,hi)]
            small += min(pair)
            large += max(pair)
        arms = [-sum(c*(t[j]-t[i]) for i,c in cols[j].items() if i<25)
                for t in (lo,hi)]
        assert min(arms)>0 and 0 < small <= large < 4096
        low += min(arms)*small/4096
        high += max(arms)*large/4096
    return low, high


def point(r,s):
    t = times(r,s)
    p = [Q(0)] * len(t)
    for j in range(len(t)):
        if j == 34:
            before = sum(p[:25])
            assert not any(p[25:])
        f = H*sum(c*(t[j]-t[i])**2 for i,c in cols[j].items())
        w = Q(1,8) if j < 25 else (531+f)/4096
        assert 0 < w < 1
        for i,c in cols[j].items():
            b = c*(t[j]-t[i])*w
            p[i] += b
            p[j] -= b
        if j == 34:
            assert p[34] == 0
        assert sum(p) == 0
    out = before - sum(p[:25])
    assert out == sum(p[25:])
    assert enclosure(r,r,s,s) == (out,out)
    return out


def certify(r0,r1,s0,s1,depth=0):
    low, high = enclosure(r0,r1,s0,s1)
    if low > 71:
        leaves[depth] += 1
        return low
    assert depth < 12, 'offen'
    rm, sm = (r0+r1)/2, (s0+s1)/2
    return min(certify(a,b,c,e,depth+1) for (a,b),(c,e) in
               product(((r0,rm),(rm,r1)),((s0,sm),(sm,s1))))


if __name__ == '__main__':
    assert __debug__
    leaves = Counter()
    low = certify(A,B,A,B)
    assert sum(Q(n,4**j) for j,n in leaves.items()) == 1
    sq = Q(19*354,4096)**2 * 531/(57*H)
    assert sq < Q(683,10)**2
    grid = [A]+[Q(j,4) for j in range(1,9)]+[B]
    least = min((point(r,s), r, s) for r,s in product(grid, repeat=2))
    print('Blätter je Tiefe', sorted(leaves.items()))
    print('Untere Schranke', low, '> 71')
    print('100 Punkte, kleinstes P und Faktoren', *least)
    print('Quadrat des Gittermaximums', sq, '< (683/10)^2')
    print('PASS N63 | rationale Intervallkontrolle | bedingt auf Freigabe')
