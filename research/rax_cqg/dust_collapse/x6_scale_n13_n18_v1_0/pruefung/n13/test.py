# SPDX-License-Identifier: Apache-2.0
"""N13. Natürliche Beschriftungen, Rollen und Symmetrien."""
from fractions import Fraction as Q
from itertools import product,permutations
from math import factorial as fac,comb
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import runpy

if not __debug__:
    raise SystemExit("Ohne Optimierung starten.")
r=runpy.run_path(str(Path(__file__).resolve().parents[1]/'ref/ref/ref/a36/test.py'))

def counts(n,C):
    past=[set() for _ in range(n)]
    future=[set() for _ in range(n)]
    for i,j in C:
        past[j].add(i)
        future[i].add(j)
    # Extreme-element removals in opposite directions.
    def count(pre):
        masks=[sum(1<<j for j in row) for row in pre]
        @lru_cache(None)
        def visit(rem):
            if not rem:
                return 1
            return sum(visit(rem^(1<<i)) for i,s in enumerate(masks)
                       if rem>>i&1 and not rem&s)
        return visit((1<<n)-1),visit.cache_info().currsize
    ways,ideals=count(past)
    assert count(future)==(ways,ideals)
    # Exhaust permutations within classes invariant under every automorphism.
    groups=defaultdict(list)
    for i in range(n):
        groups[len(past[i]),len(future[i])].append(i)
    order=sorted(groups.values(),key=len)
    aut=weighted=0
    for images in product(*(permutations(block) for block in order)):
        p=dict(zip(sum(order,[]),sum(images,())))
        if all((p[i],p[j]) in C for i,j in C):
            aut+=1
            weighted+=int(all(C[p[i],p[j]]==v for (i,j),v in C.items()))
    assert 0<weighted<=aut and ways%aut==ways%weighted==0
    links=sum(not (past[j]&future[i]) for i,j in C)
    return ways,ideals,aut,weighted,links

def star(m,b,k):
    # Initial vertex 0, siblings 1..m, then chain and terminal vertex.
    n=m+b+2
    C={(i,j):1 for i,j in combinations_all(n)
       if i==0 or j==n-1 or j>m and (i<=k or i>m)}
    ways,_,aut,_,links=counts(n,C)
    assert links==2*m+b and comb(n,2)-len(C)==comb(m,2)+b*(m-k)
    assert aut==fac(k)*fac(m-k)
    assert ways==fac(m+b)//(fac(b)*comb(k+b,b))
    assert ways//aut==comb(m+b,m-k)
    return ways,aut,links

def combinations_all(n):
    return ((i,j) for i in range(n) for j in range(i+1,n))

tests=0
for m,b in product(range(1,6),range(2,5)):
    direct=[0]*(m+1)
    for seq in permutations(range(1,m+b+1)):
        # Chain order is fixed. The initial uninterrupted sibling block
        # must contain each of the k prescribed predecessors.
        if any(seq.index(i)>seq.index(i+1) for i in range(m+1,m+b)):
            continue
        first=seq.index(m+1)
        for k in range(1,m+1):
            if seq.index(k)>first:
                break
            direct[k]+=1
    for k in range(1,m+1):
        ways,aut,L=star(m,b,k)
        assert ways==direct[k]
        tests+=1
        if (m,b)==(3,2):
            print('N5 k',k,'links',L,'extensions',ways,'aut',aut,
                  'natural',ways//aut,'role choices',comb(m,k))
    if m>1:
        for p in (Q(1,4),Q(1,2)):
            q=1-p
            u=comb(m+b,m-1)*q**(b*(m-1))
            v=m*q**(b*(m-1))
            if (m,b) in ((3,2),(4,2),(5,4)):
                print('m,b',m,b,'p',p,'ratio natural / fixed roles',u,v)
            if (m,b,p)==(3,2,Q(1,4)):
                assert u>1>v
print('Family tests',tests)
for s in (-1,1):
    M=r['schalte']('L',1941,s,0)[:3]
    e,C,*_=r['system'](s,M,1941,0,2049,r['sym'](-3))
    n=e+3
    p=lambda i:(11-i)%n
    data=counts(n,C)
    assert counts(n,{(p(i),p(j)):v for (i,j),v in C.items()})==data
    ways,ideals,A,B,L=data
    print('N'+str(n-2),'+ 2 | links',L,'ideals',ideals,'extensions',ways,
          'aut C',A,'aut c',B,'natural C',ways//A,'natural c',ways//B)
    assert ideals==(1402 if s<0 else 1546)
print('PASS N13 | counting only | P3 HOLD')
