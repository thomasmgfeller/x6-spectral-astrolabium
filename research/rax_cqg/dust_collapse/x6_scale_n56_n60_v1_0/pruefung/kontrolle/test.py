# SPDX-License-Identifier: Apache-2.0
"""Exact integer bounds for the early mean root. No module from N56 or N57."""
from itertools import combinations
from pathlib import Path
from decimal import Decimal

T = 350000 * 2**160
U = 3528 * T**2
L = 4096 * U
P = L * T


def geometry(line):
    arms = [tuple(map(int, edge)) for edge in line.split()]
    groups = []
    for g in combinations(range(9), 5):
        ends = sum((arms[i] for i in g), ())
        if sorted(ends.count(a) for a in range(6)) == [1, 1, 2, 2, 2, 2]:
            groups.append(tuple(i+25 for i in g))
    gram = [[sum(i in g and j in g for g in groups) for j in range(25, 34)]
            for i in range(25, 34)]
    # Fraction-free elimination, no pivoting on positive definite Gram matrices.
    pivot = 1
    for k in range(9):
        a = gram[k][k]
        assert a > 0
        for i in range(k+1, 9):
            for j in range(k+1, 9):
                z = a*gram[i][j] - gram[i][k]*gram[k][j]
                assert z % pivot == 0
                gram[i][j] = z // pivot
        pivot = a

    past = []
    def append(parents):
        past.append(set(parents).union(*(past[i] for i in parents)))
    append([])
    for a in range(6):
        append([0])
        for _ in range(3):
            append([len(past)-1])
    for edge in arms:
        append([4*a+4 for a in edge])
    for g in groups:
        append(g)
        for _ in range(3):
            append([len(past)-1])
    future = [set() for _ in past]
    for j, pred in enumerate(past):
        for i in pred:
            future[i].add(j)
    columns = []
    for pred in past:
        col = {}
        for i in pred:
            n = len(pred & future[i])
            if n < 4:
                col[i] = (1, -9, 16, -8)[n]
        columns.append(col)
    return groups, past, columns, pivot


def div(a, b):
    assert a % b == 0
    return a // b


def check(groups, past, cols, delta):
    t = [x*T for x in [0] + [17,32,48,56]*6] + [64*T+i*(T//10000) for i in delta]
    right = {}
    def sq(col, y):
        return sum(c*(y-t[i])**2 for i,c in col.items())
    def w(col, y):
        return 531*U + 19*sq(col,y)
    for g in groups:
        s = len(t)
        m = div(sum(t[i] for i in g), 5)
        col = cols[s]
        d = div(sum(c*t[i] for i,c in col.items()), sum(col.values())) - m
        assert d > 0
        t.extend(m+k*d for k in (1,2,3))
        assert sum(c*(t[s]-t[i]) for i,c in col.items()) == 0
        for j in range(s,s+4):
            assert len({cols[j][i] for i in g}) == 1
        fixed = sum(w(cols[j], t[j])*cols[j][g[0]]*(t[j]-m) for j in range(s,s+3))
        last = cols[s+3]
        # w(last, m+z) = a*z^2 + b*z + c0
        a = 19*sum(last.values())
        b = 38*sum(c*(m-t[i]) for i,c in last.items())
        c0 = w(last,m)
        assert a < 0 and b <= 0 and last[g[0]] == -8
        def r(z):
            return fixed - 8*z*((a*z+b)*z+c0)
        lo, hi = 4*d, 6*d
        assert r(3*d) > 0 and r(lo) > 0 > r(hi)
        while hi-lo > 1:
            mid = (hi+lo)//2
            if r(mid) > 0:
                lo = mid
            else:
                hi = mid
        assert r(lo) > 0 >= r(hi)
        # Bound the coefficient of the child time in a single strand.
        S = sum(w(cols[j], t[j])*cols[j][g[0]] for j in range(s,s+3))
        assert (S - 8*w(last, m+lo))*100 > 38*L
        assert (S - 8*w(last, m+hi))*100 < 41*L
        t.append(m+lo)
        right[s+3] = m+hi
    def upper(i):
        return right.get(i, t[i])
    low = [0]*len(t)
    high = [0]*len(t)
    point = [0]*len(t)
    moment = 0
    for j,col in enumerate(cols):
        assert all(t[j] > upper(i) for i in past[j])
        assert not any(i in right for i in past[j])
        F = 19*(U+sq(col,t[j]))
        wh = L//8 if j < 25 else w(col,t[j])
        wl = wh if j not in right else w(col,upper(j))
        assert 0 < wl <= wh < L
        if j >= 25:
            assert wh - L//8 == F
        if 25 <= j < 34:
            assert wh == 493*U
        moment += wh*(19*U-F)
        for i,c in col.items():
            q = c*wh*(t[j]-t[i])
            point[i] += q
            point[j] -= q
            x,y = sorted((c*wl*(t[j]-t[i]), c*wh*(upper(j)-t[i])))
            low[i] += x
            high[i] += y
            low[j] -= y
            high[j] -= x
    assert sum(point) == 0
    assert 19*sum(v*p for v,p in zip(t,point)) == moment
    assert all(x <= p <= y for x,p,y in zip(low,point,high))
    assert max(y-x for x,y in zip(low,high))*10**40 < P
    assert sum(low[25:34]) <= 0 <= sum(high[25:34])
    bound = max(max(abs(x),abs(y)) for x,y in zip(low[25:34], high[25:34]))
    floor = max(max(0,x,-y) for x,y in zip(low[25:34], high[25:34]))
    assert bound*10**30 < P or floor*10**30 > P
    if any(delta):
        # Upper bound for the contraction with the child perturbation.
        assert sum(max(k*x,k*y) for k,x,y in zip(delta,low[25:34],high[25:34])) < 0
        assert floor*10**30 > P
    else:
        assert bound*10**30 < P
    return bound, sum(point[:25]), sum(point[34:]), point[25:34]


def fmt(v):
    return format(Decimal(v)/P, '.12f')


cases = [('sync', [0]*9)]
for name, v in [('single',[1]+[0]*8), ('ramp',range(-4,5)), ('alternating',[1,-1]*4+[0])]:
    for step in (100,1):
        cases.append((name+str(step), [k*step for k in v]))
print('class groups rank det(B B^T)')
print('case max_abs input open p_children[0..8] (step in .0001)')
for number, row in enumerate(Path(__file__).resolve().parents[1].joinpath('Arme.txt').read_text().splitlines(),1):
    groups,past,cols,det = geometry(row)
    print(number,len(groups),9,det)
    for name,delta in cases:
        bound,old,opened,p = check(groups,past,cols,delta)
        print(name,*map(fmt,[bound,old,opened]+p))
print('PASS interval audit, local mean rule only')
