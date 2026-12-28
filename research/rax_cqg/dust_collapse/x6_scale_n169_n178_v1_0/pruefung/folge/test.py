# SPDX-License-Identifier: Apache-2.0
"""N174–177. Exakte Intervallschranken, Multiplizitäten, Elternwahl."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod
from collections import Counter
if not __debug__:
    raise SystemExit('Ohne -O starten.')
M = ('00101/00220/12021/02200/10100','00020/02002/00600/20020/02000',
     '00101/01030/10401/03010/10100')
z = Q(1062,137)
X = Q(21,1000)
t = Q(1,4)
T = 10**10
def B(a,b,x,y):
    return (69-4*(a+b) + x*(Q(73,2)-a*a-b*b-2*(a+b)*x-x*x)
            -9*y*(Q(73,2)+(y-x)**2-9*y*y+8*((a+y-1)**2+(b+y-1)**2)))
def bounds(a,b,x):
    l,r = 0,T//4
    while r-l>1:
        mid = (r+l)//2
        if B(a,b,x,Q(mid,T))>0:
            l=mid
        else:
            r=mid
    yl,yr = Q(l,T),Q(r,T)
    assert x<yl<yr<t and B(a,b,x,yl)>0>B(a,b,x,yr)
    def add(y):
        return ((t-y)**2 - 9*(t-x)**2 + 16*t*t)*T**2
    low,high=add(yr),add(yl)
    assert 0<low<high<T*T and low.denominator==high.denominator==1
    return int(low),int(high)
assert B(2,2,0,Q(1,10))>0
assert Q(137,2)-64+Q(1,16)-(64-18*X)/10<0
assert Q(137,2)-80+Q(1,16)<0
assert 87*z/4096<1
def single(a,b):
    if a*a+b*b>=8:
        return False
    assert (a,b) in ((1,1),(1,2),(2,1))
    assert Q(137,2)-8*((a+t)**2+(b+t)**2)>0
    return True
def visit(types,n):
    x=Q(1,n)
    vals=[bounds(a,b,x) for a,b,m in types]
    hist=Counter()
    margin=None
    counts=Counter()
    for ns in product(*(range(m+1) for a,b,m in types)):
        k=sum(ns)
        if not k: continue
        selected=[(a,b,r) for (a,b,m),r in zip(types,ns) if r]
        mult=prod(comb(m,r) for (_,_,m),r in zip(types,ns))
        counts[k]+=mult
        aa,bb=[min(row[j] for row in selected) for j in [0,1]]
        d=137*T*T//2
        for j,c in enumerate((aa,bb)):
            if sum(row[2] for row in selected if row[j]==c)==1:
                d-=8*(T*c+T//4)**2
        lo=d+sum(r*u for r,(u,v) in zip(ns,vals))
        hi=d+sum(r*v for r,(u,v) in zip(ns,vals))
        assert hi<0 or 0<lo<hi<87*T*T
        margin=min(margin if margin is not None else 87*T*T, lo if lo>0 else -hi)
        if lo>0: hist[k,52+aa+bb-3*k]+=mult
    assert all(counts[k]==comb(18,k) for k in range(1,19))
    assert sum(counts.values())==2**18-1
    assert min(k for k,u in hist)==2
    assert Q(margin,T*T)>Q(69,10) and Q(69,10)-18*Q(9,2)*X>5
    print("Abstand H von null",n,"mindestens",margin*10000//(T*T),"/ 10000")
    return hist
def chance(hist,p):
    return sum(m*p**k*(1-p)**u for (k,u),m in hist.items())
seq=[]
for label,m in zip(('I','II','III'),M):
    types=[(5-i,5-j,int(mij)) for i,row in enumerate(m.split('/'))
           for j,mij in enumerate(row) if int(mij)]
    assert sum(d for a,b,d in types)==18 and all(not single(a,b) for a,b,d in types)
    seq.append(factorial(18)//prod(factorial(d) for a,b,d in types))
    assert sum(d*(a+b) for a,b,d in types)==108
    hist=visit(types,64)
    assert hist==visit(types,128)
    print(label,'zulässig',sum(hist.values()),'von',2**18-1)
    print('nach k',*[sum(m for (k,u),m in hist.items() if k==j) for j in range(1,19)])
    for p in [Q(1,2),Q(1,4)]:
        q=chance(hist,p)
        assert 0<q<1
        print('p',p,'P',q,'Boden in 10^-12',int(q*10**12))
    assert chance(hist,Q(1,2))!=chance(hist,Q(1,4))
assert seq[0]==720*seq[1]
p=Q(4,29)
assert sum(seq)*p**36*(1-p)**225<Q(36020,10**36)
print('N166 Perkolation | W',*seq,'| I/II',seq[0]//seq[1])
for k in [1,2,4,8]:
    print('N177 Skalenfaktor',k,'| relative Dichte',Q(1,k**3))
print('PASS N174–177')
