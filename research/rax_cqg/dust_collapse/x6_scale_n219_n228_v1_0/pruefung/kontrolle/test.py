# SPDX-License-Identifier: Apache-2.0
"""N228. Uneliminierte Einzelwirkung auf dem N218-Zeitgitter."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from collections import Counter

if not __debug__:
    raise SystemExit('Ohne -O ausführen')
D=10**40
B=4096*137*D**2
v,w,u=(11302535815693234925642953702369783303949,
       16546779384267402702929821055663844881126,
       46956479011719660864534192950407365185382)

def out(x):
    return format(float(x),'.8f')

@lru_cache(None)
def gap(a,b):
    x=F(1,64)
    U=F(69,2)-2*(a+b)
    V=F(73,2)-a*a-b*b-2*(a+b)*x-x*x
    def res(i):
        y=F(i,D)
        W=F(73,2)+(y-x)**2-9*y*y+8*((a+y-1)**2+(b+y-1)**2)
        return 2*U+x*V-9*y*W
    i,j=D//64,D//4
    assert res(i)>0>res(j)
    while j>i+1:
        m=(i+j)//2
        if res(m)>0:i=m
        else:j=m
    return i

@lru_cache(None)
def side(width):
    if width==6:return u
    def needs(number,n):
        return n*(137*D**2+2*number*n*n)
    lo,hi=3*D,55*D//10
    budget=needs(6,u)
    assert needs(width,lo)<budget<needs(width,hi)
    while hi-lo>1:
        m=(lo+hi)//2
        if needs(width,m)<budget:lo=m
        else:hi=m
    return lo

def build(early=False,dups='',fork=False,end=550,m=6,blocks=None):
    t,edge={},{}
    def add(k,z,*ps):
        t[k]=z
        edge[k]=ps
        assert all(t[i]<z for i in ps)
    for i,j in enumerate((-5*D//4,0,D,2*D,3*D)):
        add(i,j,*([i-1] if i else []))
    for a in 'AB':
        prev=4
        for i in range(1,10):
            add(a+str(i),(3+i)*D,prev)
            prev=a+str(i)
    arms=[(7,7)]*m+[(5,8),(6,6),(6,9),(8,5),(8,8),(9,6)]*2
    for i,(a,b) in enumerate(arms):
        j=str(i)
        add('e'+j,13*D,'A'+str(a),'B'+str(b))
        add('f'+j,13*D+D//64,'e'+j)
        add('g'+j,13*D+gap(10-a,10-b),'f'+j)
    assert len(t)==59+3*m
    if not early:
        for i in range(m//2):
            j=str(i)
            add('h'+j,13*D+D//4,'g'+str(2*i),'g'+str(2*i+1))
            for a in range(2):
                k=str(2*i+a)
                add('k'+k,13*D+v,'h'+j)
                add('l'+k,13*D+w,'k0' if fork and k=='1' else 'k'+k)
            add('q'+j,147*D//10,'l'+str(2*i),'l'+str(2*i+1))
            add('r'+j,148*D//10,'q'+j)
        if blocks is None:blocks=[tuple(range(m))]
        for i,block in enumerate(blocks):
            add('p'*(i+1),13*D+side(len(block)),*('e'+str(j) for j in block))
        add('s',13*D+end*D//100,*('p'*(i+1) for i in range(len(blocks))),
            *('r'+str(i) for i in range(m//2)))
        for i,role in enumerate(dups):
            key=role if role in 'ps' else role+'0'
            add('copy'+str(i),t[key],*edge[key])
    return t,edge

def inspect(**kwargs):
    t,edges=build(**kwargs)
    @lru_cache(None)
    def ancestors(j):
        return set(edges[j]).union(*(ancestors(i) for i in edges[j]))
    future={i:{j for j in t if i in ancestors(j)} for i in t}
    coeff={}
    for j in t:
        coeff[j]={}
        for i in ancestors(j):
            n=len(future[i]&ancestors(j))
            if n<4: coeff[j][i]=(1,-9,16,-8)[n]
    def H(j):
        return 19*137*D**2+1062*sum(c*(t[j]-t[i])**2 for i,c in coeff[j].items())
    W={j:B//8 if j in range(4) else B//8+H(j) for j in t}
    def term(j):
        return 4096*(W[j]-B//8)**2-8192*W[j]*H(j)
    def shift(i,step):
        t[i]+=step
        z=sum(term(j) for j in future[i]|{i})
        t[i]-=step
        return z
    S={j:F(term(j),4*B**2) for j in t}
    R={i:F((shift(i,D)-shift(i,-D))*4096*137**2,8*B**2*1062**2) for i in t}
    assert sum(R.values())==0
    for j in list(t)[4:]:
        assert S[j]==16-1024*F(W[j],B)**2
        assert 1062*D**2<F(W[j])*10**14
    assert all(0<t[j]-t[i]<21*D for j in t for i in ancestors(j))
    P={j:frozenset(ancestors(j)) for j in t}
    return W,R,S,P

def allowed(W):
    return all(B//10**12<a<B-B//10**12 for a in W.values())

old,ori,_,_=inspect(early=True)
W,R,S,P=inspect()
targets={s+str(i) for i in range(6) for s in 'efg'}
held=old.keys()-targets
assert len(held)==59 and len(W)==100 and allowed(W)
assert max(abs(R[i]) for i in targets)<F(1,10**30)
assert all(R[i]==ori[i] for i in held)
assert all(old[j]==W[j] for j in old)
assert len(P['s'])==59 and len(P['p'])==25
assert P['k0']==P['k1'] and W['k0']==W['k1']
assert all(abs(R[i])>1 for i in W.keys()-old.keys())
print("100 Orte, 18 Ziele < 10^-30 am Gitter, 59 unverändert")
print('Ort Gewicht M Wirkung Reaktion')
def line(j,W,S,R):
    print(j,out(F(W[j],B)),out(F(W[j],1062*D**2)),out(S[j]),out(R[j]))
for j in W:
    if j in targets or j not in old:line(j,W,S,R)
for case,nzero in (('p',12),('pp',12),('k',12),('kl',12),('q',18),('r',18),('s',18),
                  ('pkk',8),('pppkkk',8),('qrs',18)):
    a,b,c,d=inspect(dups=case)
    assert allowed(a)
    assert len(d)==100+len(case)
    assert all((a[i],c[i],d[i])==(W[i],S[i],P[i]) for i in W)
    assert all(b[i]==ori[i] for i in held)
    assert b['s']==R['s']
    new=['copy'+str(i) for i in range(len(case))]
    diff=sum(c.values())-sum(S.values())
    assert diff==sum(S[tag if tag in 'ps' else tag+'0'] for tag in case)
    zeros=sum(abs(b[i])<F(1,10**30) for i in targets)
    assert zeros==nzero,(case,zeros)
    assert all(abs(b[i])<F(1,10**30) or abs(b[i])>1 for i in targets)
    print('Kopien',case,len(a),'Zielnullen',zeros,'Delta S',out(diff))
    for i,j in enumerate(new):
        key=case[i] if case[i] in 'ps' else case[i]+'0'
        assert d[j]==P[key] and a[j]==W[key] and j not in d['s']
        line(j,a,c,b)
    for j in W:
        if b[j]!=R[j]:print(j,'Delta R',out(b[j]-R[j]))
for end in (550,549):
    a,b,c,d=inspect(fork=True,end=end)
    assert (a['s']>B if end==550 else allowed(a))
    assert all(abs(b[i])<F(1,10**30) for i in targets)
    assert all(b[i]==ori[i] for i in held)
    print('Beide l über k0, s bei',end,'/100, zulässig',allowed(a))
    for j in a.keys():
        if a[j]!=W[j] or b[j]!=R[j]:line(j,a,c,b)
x,y=D//64,gap(3,3)
det=F(W['k0']*W['l0']*(256*(v-x)*(w-y)-72*(v-y)*(w-x)),1062**2*D**6)
assert det>10**6
print('Determinante k,l',out(det))
# Alle 35 ungeordneten Zerlegungen in zwei Vierergruppen.
o,r0,_,_=inspect(m=8,early=True)
U=set(range(8))
aim={k+str(i) for i in U for k in 'efg'}
def audit(blocks):
    a,b,c,d=inspect(m=8,blocks=blocks)
    assert allowed(a) and len(o.keys()-aim)==59
    assert all(a[i]==o[i] for i in o)
    assert all(b[i]==r0[i] for i in o.keys()-aim)
    assert all(abs(b[i])<F(1,10**30) for i in aim)
    assert all(abs(b[i])>1 for i in a.keys()-o.keys())
    return a,b,c,d
cases=Counter()
for group in combinations(range(1,8),3):
    left={0,*group}
    crossing=sum((i in left)!=(i+1 in left) for i in range(0,8,2))
    pair=audit([left,U-left])
    if cases:assert pair[:3]==stored[:3]
    stored=pair
    cases[crossing]+=1
assert cases=={0:3,2:24,4:8}
print('8 Zweige, geteilte Paare',sorted(cases.items()))
joint=audit([U])
for a,b,c,d in (joint,stored):
    print('8 Zweige, Orte',len(a),'Zielnullen 24, 59 unverändert, S',out(sum(c.values())))
    for i in a:
        if i not in o:line(i,a,c,b)
print('Delta S geteilt minus gemeinsam',out(sum(stored[2].values())-sum(joint[2].values())))
print('PASS N228')
