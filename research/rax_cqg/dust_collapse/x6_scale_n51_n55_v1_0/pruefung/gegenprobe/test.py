# SPDX-License-Identifier: Apache-2.0
"""Rationale Polynomidentitäten durch vollständige 35er-Ordnungen."""
from fractions import Fraction as Q
from itertools import combinations

if not __debug__:
    raise SystemExit('Bitte ohne -O ausführen')

H, b, k = Q(19,3528), Q(1,8), 2048
G = {'Prisma':'01 02 03 12 14 25 34 35 45', 'K33':'01 02 03 14 15 24 25 34 35'}
def prediction(r):
    s = 18-Q(3,8)*r
    w = (531+H*(198+8*r))/4096
    v = (531+H*(8*s*s+672+3*r*r))/4096
    return s,w,v,4*w-(s-r)*v

def direct(graph,r,other,old=False):
    # Only links, then transitive closure by topological order.
    L = [()] + [(0 if i%4==0 else i,) for i in range(24)]
    pairs = [tuple(map(int,p)) for p in graph.split()]
    L.extend(tuple(4*a+4 for a in p) for p in pairs)
    chosen = tuple(j for j,p in enumerate(pairs,25) if 0 in p)
    assert len(chosen)==3
    L.append(chosen)
    P = []
    for row in L:
        P.append(set(row).union(*(P[i] for i in row)))
    if old:
        u = [0]+[17,32,48,56]*6+[64]*9+[65]
    else:
        u = [0,Q(11,2),6,8,16]+[5,6,8,16]*5
        u.extend(16+(r if j in chosen else other) for j in range(25,34))
        u.append(16+prediction(r)[0])
    assert len(u)==len(P)==35 and all(u[i]<u[j] for j,R in enumerate(P) for i in R)
    # J is the gradient with respect to t divided by h, K that for w.
    J,K,W = [Q(0)]*35, [], []
    D,M,A = 35,Q(0),Q(0)
    for j,R in enumerate(P):
        C = {}
        for i in R:
            n = len([a for a in R if i in P[a]])
            C[i] = (1,-9,16,-8)[n] if n<4 else 0
        F = 19+H*sum(c*(u[j]-u[i])**2 for i,c in C.items())
        w = b+F/(2*k) if j>=25 else b
        assert 0<w<1
        W.append(w)
        D -= sum(C.values())
        M -= w*F/2
        if j>=25: A += k*(w-b)**2/2
        K.append((k*(w-b) if j>=25 else 0)-F/2)
        for i,c in C.items():
            d = w*c*(u[j]-u[i])
            J[i] += d
            J[j] -= d
    assert not any(K[25:]) and sum(J)==0
    if old:
        assert all(J[j]==W[-1]>0 for j in chosen)
        return
    s,w,v,R = prediction(r)
    assert W[-1]==v and J[-1]==0
    for j in range(25,34):
        if j in chosen:
            assert W[j]==w and J[j]==-R
        else:
            assert W[j]==(531+112*H)/4096 and J[j]==0
    assert sum(J[:25])==3*R
    return J[:25],K[:25],(D,M,A)

seen={}
for name,graph in G.items():
    direct(graph,8,8,True)
    for other in (8,11):
        print(name,'unselected increment',other)
        for r in (8,9,10,11,12):
            J,K,I = direct(graph,r,other)
            assert seen.setdefault((r,other),(J,K,I))==(J,K,I)
            print('D M A',*I)
            print('r',r,'R',prediction(r)[-1])
            # Five interpolation nodes encode exact reactions and action at the root.
            print('J/h',' '.join(map(str,J)))
            if r==8: print('K',' '.join(map(str,K)))
assert prediction(8)[-1]<0<prediction(12)[-1]
for i in (1,2):
    assert 0<prediction(8)[i]<1
    assert 0<prediction(12)[i]<1
a,c=Q(8),Q(12)
for _ in range(48):
    m=(a+c)/2
    if prediction(m)[-1]<0: a=m
    else: c=m
assert prediction(a)[-1]<0<=prediction(c)[-1]
print('8 <',a,'< root <=',c,'< 12')
print('PASS two graphs, two free choices, five interpolation nodes each, N50 controls')
