# SPDX-License-Identifier: Apache-2.0
"""Independent interval counts and direct variation of the combined orders."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
from pathlib import Path
from functools import cache
from collections import Counter

getcontext().prec = 80
H = Q(19, 3528)
h2 = D(19)/3528
tol = D('1e-55')
T = [0]+[17, 32, 48, 56]*6+[64]*9
C = (1, -9, 16, -8)


def append(P, parents):
    past = set(parents)
    for i in parents:
        past.update(P[i])
    P.append(past)


def col(P, j):
    counts = Counter(i for k in P[j] for i in P[k])
    return {i: C[counts[i]] for i in sorted(P[j]) if counts[i] < 4}


def extend(P, group):
    append(P, group)
    for _ in range(3):
        append(P, [len(P)-1])


def sturm(p):
    # Descending coefficients. Count distinct real roots in (3,+infinity).
    seq = [p, [p[0]*3, p[1]*2, p[2]]]
    while len(seq[-1]) > 1:
        r, b = list(seq[-2]), seq[-1]
        while len(r) >= len(b):
            m = r[0]/b[0]
            for i, v in enumerate(b):
                r[i] -= m*v
            while r and not r[0]:
                r.pop(0)
        assert r
        seq.append([-v for v in r])

    def changes(vals):
        s = [v > 0 for v in vals if v]
        return sum(a != b for a, b in zip(s, s[1:]))
    vals = [sum(v*3**j for j,v in enumerate(reversed(b))) for b in seq]
    assert vals[0]
    return changes(vals)-changes([b[0] for b in seq])


@cache
def solve(key):
    # key stores triples (source label, count multiplier, coefficient)
    # Negative labels are strand positions, 0 denotes children.
    rows = [[(i, n*c) for i, n, c in line] for line in key]
    d = Q(-sum(i*c for i,c in rows[0]), sum(c for i,c in rows[0]))
    if d <= 0:
        return 'early'
    def weight(k,x):
        S = sum(v*(x*d - (-i if i >= 0 else -i*d))**2 for i,v in rows[k])
        return (531 + H*S)/4096
    w = [weight(k,k+1) for k in range(3)]
    if not all(0 < v < 1 for v in w):
        return 'weight'
    def reaction(x):
        return sum(v*c*j for j,(c,v) in enumerate(zip(C,w),1)) + C[3]*x*weight(3,x)
    e = reaction(0)
    b = (reaction(1)+reaction(-1))/2-e
    ac = reaction(1)-e-b
    a = (reaction(2)-e-4*b-2*ac)/6
    c = ac-a
    assert a
    n = sturm([a,b,c,e])
    if not n:
        return 'none'
    assert n == 2 and d == Q(144,35)
    for t in (52642987,100146491):
        l,r = Q(t-1,10**7),Q(t+1,10**7)
        assert reaction(l)*reaction(r) < 0
        assert 0 < weight(3,r) < weight(3,l) < 1
    return 'two'


def screen(P, row):
    groups = []
    for mask in range(1,512):
        g = tuple(i for i in range(25,34) if mask >> (i-25) & 1)
        A = P.copy()
        extend(A,g)
        def label(i):
            return 64-T[i] if i < 34 else -(i-33)
        # Nonnegative labels are distances backwards (64-u).
        key = []
        for j in range(34,38):
            counts = Counter((label(i),c) for i,c in col(A,j).items())
            key.append(tuple(sorted((i,n,c) for (i,c),n in counts.items())))
        status = solve(tuple(key))
        stats[status] += 1
        deg = Counter(a for i in g for a in row[i-25])
        assert (status=='two') == (sorted(deg.values()) == [1,1,2,2,2,2])
        if status=='two':
            groups.append(g)
    return groups


def fifth(P,t,p,k):
    # Post-hoc N55 check. Append a complete layer to the preceding full order.
    n = len(P)
    for j in range(37,n,4):
        append(P,[j])
    cols = [col(P,i) for i in range(len(P))]
    assert all(set(cols[j])==set(range(a,a+4))
               for j,a in enumerate(range(34,n,4),n))
    def w(j,y):
        return (531+h2*sum(c*(y-t[i])**2 for i,c in cols[j].items()))/4096
    def R(y):
        return p[34]+cols[n][34]*w(n,y)*(y-t[34])
    lo,hi = t[37],t[37]+(t[35]-t[34])
    assert R(lo)>0>R(hi)
    for _ in range(230):
        y=(lo+hi)/2
        if R(y)>0:
            lo=y
        else:
            hi=y
    t.extend([(lo+hi)/2]*(len(P)-n))
    assert all(t[i]<t[j] for j,past in enumerate(P) for i in past)
    q = [D(0)]*len(P)
    moment = D(0)
    for j,row in enumerate(cols):
        v = D(1)/8 if j<25 else w(j,t[j])
        assert 0<v<1
        F=D(19)
        for i,c in row.items():
            J=v*c*(t[j]-t[i])
            q[i]+=J
            q[j]-=J
            F+=h2*c*(t[j]-t[i])**2
        if j>=25:
            assert abs(-F/2+2048*(v-D(1)/8))<tol
        moment+=v*(19-F)
    assert q[:34]==p[:34]
    assert max(map(abs,q[25:34]+q[34:n:4]))<tol
    assert abs(sum(q))<tol
    assert abs(h2*sum(u*r for u,r in zip(t,q))-moment)<tol
    for j,a in enumerate(range(34,n,4),n):
        opened=q[a+1:a+4]+[q[j]]
        assert all(abs(v)>tol for v in opened)
        assert all(abs(v-r)<tol for v,r in zip(opened,q[35:38]+[q[n]]))
        assert abs(sum(opened)-sum(p[a:a+4]))<tol
    if k==1:
        extra.append('u5 w5 p2 p3 p4 p5: '+' '.join(
            f'{v:.12f}' for v in [t[n],w(n,t[n])]+q[35:38]+[q[n]]))
    extra.append(f'{k} {len(P)} {len(P)-n} {sum(q[:25]):.9f} {sum(q[34:]):.9f}')


def direct(P, groups, k):
    for g in groups:
        extend(P,g)
    cols = [col(P,i) for i in range(len(P))]
    t = list(map(D,T))
    d = D(144)/35
    def weight(j,y):
        return (531+h2*sum(c*(y-t[i])**2 for i,c in cols[j].items()))/4096
    t.extend([64+d,64+2*d,64+3*d])
    # Determine the first root by sign bisection on the actual first strand.
    child = groups[0][0]
    def res(y):
        return sum(cols[j][child]*weight(j,v)*(v-64)
                   for j,v in enumerate(t[34:37]+[y],34))
    lo,hi = 64+4*d,64+6*d
    assert res(lo)*res(hi)<0
    side = res(lo)>0
    for _ in range(230):
        m = (lo+hi)/2
        if (res(m)>0)==side:
            lo=m
        else:
            hi=m
    t.append((lo+hi)/2)
    t.extend(t[34:38]*(len(groups)-1))
    assert len(t)==len(P)
    assert all(t[i]<t[j] for j,past in enumerate(P) for i in past)
    w = [D(1)/8]*25+[weight(j,t[j]) for j in range(25,len(t))]
    assert all(0<v<1 for v in w)
    p = [D(0)]*len(P)
    moment = D(0)
    for j,line in enumerate(cols):
        F = D(19)
        for i,c in line.items():
            v = w[j]*c*(t[j]-t[i])
            p[i] += v
            p[j] -= v
            F += h2*c*(t[j]-t[i])**2
        if j>=25:
            assert abs(-F/2+2048*(w[j]-D(1)/8))<tol
        moment += w[j]*(19-F)
    assert abs(sum(p))<tol
    assert abs(h2*sum(u*v for u,v in zip(t,p))-moment)<tol
    assert max(map(abs,p[25:34]))<tol
    assert all(abs(v)>tol for v in p[34:])
    assert all(abs(v-p[34+j%4])<tol for j,v in enumerate(p[34:]))
    if k==1:
        for key,vals in [('u',t),('w',w),('reaction',p)]:
            print(key, *(f'{v:.12f}' for v in vals[34:38]))
    print(k,len(groups),len(t),f'{sum(p[:25]):.9f}',f'{sum(p[34:]):.9f}',
          ' '.join(f'{v:.6f}' for v in p[:25]))


    fifth(P,t,p,k)


extra = []
stats = Counter()
for k,row in enumerate(Path(__file__).resolve().parents[1].joinpath('Arme.txt').read_text().splitlines(),1):
    P = [set()]
    for a in range(6):
        append(P,[0])
        for _ in range(3):
            append(P,[len(P)-1])
    pairs = row.split()
    for pair in pairs:
        append(P,[4*(int(a)+1) for a in pair])
    direct(P,screen(P,pairs),k)
print('PASS',sorted(stats.items()))

print('N55 post-hoc | class total added input open')
print(*extra, sep='\n')
print('PASS N55 combined orders')
