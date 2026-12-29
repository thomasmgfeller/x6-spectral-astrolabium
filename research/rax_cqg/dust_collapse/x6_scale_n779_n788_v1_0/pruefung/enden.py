# SPDX-License-Identifier: Apache-2.0
"""N784–787. Exact pushforwards of two measures on 3 by 3 count matrices."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial as fac, prod
import json

R = range(3)
P = tuple(permutations(R))
G = tuple(tuple(int(p[i] == j) for i in R for j in R) for p in P)
I = G[0]
ZERO = (0,)*9


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b,strict=True))


def matrices(k):
    # First two entries in each of the first two rows determine all others.
    for a,b,c,d in product(range(k+1), repeat=4):
        e,f,g,h = k-a-b,k-c-d,k-a-c,k-b-d
        z = k-g-h
        if min(e,f,g,h,z) >= 0:
            yield (a,b,e,c,d,f,g,h,z)


def laws(k, previous):
    x = Counter()
    for a,n in previous.items():
        for g in G:
            x[plus(a,g)] += n
    c = {a:fac(3*k)//prod(map(fac,a)) for a in matrices(k)}
    assert set(x)==set(c) and sum(x.values())==6**k
    assert sum(c.values())==(fac(3*k)//fac(k)**3)**2
    return x,c


def orientations(a):
    return a, a[::3]+a[1::3]+a[2::3]


def marked(a):
    return min(tuple(b[3*i+j] for i in p for j in p) for b in orientations(a) for p in P)


def free(a):
    # For each column permutation, lexicographic row sorting minimizes over S3.
    return sum(min(sorted(tuple(b[3*i+j] for j in p) for i in R)
                   for b in orientations(a) for p in P), ())


def collisions(a):
    return sum(v*(v-1)//2 for v in a)


def tv(law):
    return sum(abs(p-q) for p,q in law.values())/2


def project(law, key):
    out = {}
    for a,(p,q) in law.items():
        z = key(a)
        u,v = out.get(z,(0,0))
        out[z] = (u+p,v+q)
    assert tuple(map(sum,zip(*out.values())))==(1,1)
    return out


def table(law):
    return [[''.join(map(str,a)),str(p),str(q)] for a,(p,q) in sorted(law.items())]


def evaluate(H,k,x,c,full=False):
    h = sum(H)//3
    assert all(sum(H[3*i:3*i+3])==sum(H[i::3])==h for i in R) and h+k<=37
    u,v = sum(x.values()),sum(c.values())
    law = {plus(H,a):(Q(x[a],u),Q(c[a],v)) for a in x}
    bare = project(law,free)
    means = [sum(collisions(a)*pair[i] for a,pair in bare.items()) for i in (0,1)]
    assert means[0]==collisions(H)+h*k+Q(k*(k-1),2)
    assert means[0]-means[1]==Q(k*(k-1),3*k-1)
    assert 0<=tv(bare)<=tv(law)<=1
    result = dict(k=k, H=H, named=len(law), free=len(bare), tv_named=tv(law),
                  tv_free=tv(bare), mean_D=means, totals=[u,v])
    if full:
        mid = project(law,marked)
        assert H==I and k==2 and tv(bare)<=tv(mid)<=tv(law)
        assert bare[(1,)*9]==(Q(1,18),Q(4,45))
        result.update(named_law=table(law), marked_law=table(mid), free_law=table(bare),
                      D_law=[[d,p,q] for d,(p,q) in sorted(project(bare,collisions).items())])
    return result


def main():
    x = {ZERO:1}
    scan = []
    for k in range(1,9):
        x,c = laws(k,x)
        scan.append(evaluate(I,k,x,c,k==2))
        if k==2:
            preparations = [ZERO,*G,plus(I,I),plus(I,G[1]),plus(I,G[3]),(1,)*9]
            variants = [evaluate(H,k,x,c) for H in preparations]
            assert len({(r['tv_free'],r['free']) for r in variants[1:7]})==1
    print(json.dumps(dict(scan=scan,preparations=variants),default=str,separators=(',',':')))


if __name__=='__main__':
    main()
