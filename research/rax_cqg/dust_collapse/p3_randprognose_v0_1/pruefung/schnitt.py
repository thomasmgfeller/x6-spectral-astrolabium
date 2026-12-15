# SPDX-License-Identifier: Apache-2.0
from frueh import P,L,A,B,Z,S,H,K,C21,C23,D25,D26,I
from fractions import Fraction as Q

def environment(qs):
    sides={}
    for n,q in qs.items():
        T=n-1
        assert tuple(sorted([i for i,j in q.c if j==7]+[7]))==P
        assert set(range(n))-set(P)=={8,9,10,21,*range(23,n)}
        assert q.x[n+7]==S and q.x[n+T]==H
        assert q.x[:3]==[0,1,2+Q(32,K)] and q.x[n:n+4]==[Q(1,8)]*4
        assert all(q.x[n+j]==0 for j in Z)
        c={ij:u for ij,u in q.c.items() if u}
        assert all(i in P for i,j in q.c if j in P)
        assert all(j in (8,9,10) for i,j in q.c if i in (8,9,10))
        assert not any(i in (11,12,13,14,18,7) and j not in (*P,8,9,10) for i,j in c)
        for i in P:
            expected=(-8,0,0) if i in L else (16,-8,0) if i in A else (-9,16,-8) if i in B else (1,-9,16) if i==7 else (0,0,0)
            assert tuple(c.get((i,j),0)for j in (8,9,10))==expected
        for j,column in [(21,C21),(23,C23),(T,D25 if n==25 else D26)]:
            assert tuple(c.get((i,j),0)for i in I)==column
        for j in range(23,T):
            assert [(i,u) for (i,h),u in c.items()if h==j]==[(i,u)for (i,h),u in c.items()if h==23]
            assert [(h,u) for (i,h),u in c.items()if i==j]==[(T,1)]
        assert not any(i==T for i,j in c)
        sides[n]=c
    past=[{ij:u for ij,u in c.items()if ij[1]in P}for c in sides.values()]
    assert past[0]==past[1] and qs[25].tau==qs[26].tau
    return dict(past=past[0],tau=qs[25].tau,couplings=sides)

def packet(n,x,r,places=30,W=2048):
    return dict(t={str(i):r.dec(x[i],places)for i in P if i>2},
                w={str(i):r.dec(x[n+i],places)for i in P if i not in (*Z,0,1,2,3,7)},
                digits=places,W=W)
