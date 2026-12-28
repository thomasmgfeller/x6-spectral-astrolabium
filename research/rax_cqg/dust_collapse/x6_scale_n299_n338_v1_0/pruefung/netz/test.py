# SPDX-License-Identifier: Apache-2.0
"""N329–338. Präparierte Zeitmarken, paarweise Entscheidung und Ordnungszählung."""
import sys
from pathlib import Path
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import factorial, prod
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from kern import Order, Q, D, iv, band, r
step=Q(1,10000)
err=step/5
limit=25000*D

class Coded(Order):
    def add(self,name,time,*args,**kw):
        if name=='r':
            time=band(self.code,self.radius)
        return super().add(name,time,*args,**kw)

def read(a,b):
    x=a-b
    low,high=iv(step/2),iv(3*step/2)
    if x.b<0:x=-x
    if x.a>low.b and x.b<high.a:return True
    if x.b<=low.a or x.a>=high.b:return False
    return None

def build(word,radius=0,control='normal'):
    K=len(word)
    g=Coded()
    g.radius=radius
    observed=[]
    for mark in word:
        g.code=r+(mark-Q(K-1,2))*step
        g.stem(6)
        observed.append(sum(g.t[i] for i in g.pins[-1][1:])*Q(1,3))
    g.check()
    edges=[]
    for i,j in combinations(range(K),2):
        decision=read(observed[i],observed[j])
        assert decision==(abs(word[i]-word[j])==1)
        if decision:edges.append((i,j))
    if control=='reverse':edges.reverse()
    if control=='cut':edges.pop(K//2-1)
    if control=='all':edges=list(combinations(range(K),2))
    if control=='split':edges=[(0,1),(1,2),(3,4),(4,5),(3,5)]
    comp=list(range(K))
    deg=Counter()
    worst=0
    for i,j in edges:
        z=g.finish([i,j],Q('4.8'))
        deg.update([i,j])
        comp=[comp[i] if c==comp[j] else c for c in comp]
        # Nur alte Vorfahren und der neue Ort können sich ändern.
        worst=max(worst,max(g.R[h].mag() for h in g.past[z]|{z}))
        assert not g.warn
    g.check()
    peak=g.peak()[1]
    passed=peak.mag()<limit
    assert passed==(max(deg.values(),default=0)<=2)
    if passed:assert worst<limit
    else:assert peak.a>limit or peak.b< -limit
    assert len(g.held)==59*K and len(g.targets)==18*K and len(g.t)==99*K+len(edges)
    return g,len(set(comp)),passed

def geometry(g,check=False):
    heights=[]
    hist=Counter()
    for j,past in enumerate(g.past):
        heights.append(1+max((heights[i] for i in past),default=0))
        counts=dict.fromkeys(past,0)
        for h in past:
            for i in g.past[h]:counts[i]+=1
        hist.update(counts.values())
    if check:
        future=[set() for _ in heights]
        for j,past in enumerate(g.past):
            for i in past:future[i].add(j)
        assert hist==Counter(len(future[i]&g.past[j]) for i,F in enumerate(future) for j in F)
    return hist,max(heights)

print('word multiplicity components loadPass peak S')
tab=Counter()
for word in combinations_with_replacement(range(4),4):
    g,c,ok=build(word)
    mult=24//prod(factorial(j) for j in Counter(word).values())
    tab[c==1,ok]+=mult
    print(''.join(map(str,word)),mult,c,int(ok),g.peak()[1].dec(6),g.S.dec(6))
assert sum(tab.values())==256
print('classes (connected,loadPass)',sorted(tab.items()))
assert read(iv(r+step/4),iv(r+3*step/4)) is False
assert read(iv(r-step/4),iv(r+step+step/4)) is False
print('controls N, components, peak, S')
for name,word,mode in [('star',[0,1,1,1],'normal'),('equal',[0]*4,'normal'),
                        ('all',range(4),'all'),('cut',range(8),'cut')]:
    g,c,ok=build(word,0,mode)
    assert (c,ok)=={'star':(1,False),'equal':(4,True),'all':(1,False),'cut':(2,True)}[name]
    print(name,len(g.t),c,g.peak()[1].dec(6),g.S.dec(6))
a,c,_=build(range(6))
b,t,_=build(range(6),0,'reverse')
assert (a.S-b.S).zero() and all((a.R[i]-b.R[i]).zero() for i in range(594))
assert all((x-y).zero() for x,y in zip(a.R[594:],reversed(b.R[594:]),strict=True))
u,h=geometry(a,True)
f,c2,_=build(range(6),0,'split')
assert c==1 and c2==2 and (u,h)==geometry(f,True)
print('K6 components',c,c2,'relations',sum(u.values()),'height',h)
base,he=geometry(build([0,0])[0],True)
assert all(v%2==0 for v in base.values())
stem=Counter({k:v//2 for k,v in base.items()})
two,ht=geometry(build(range(2))[0],True)
bridge=two-base
assert two==base+bridge
print('hist stem',sorted(stem.items()),'height',he)
print('hist bridge',sorted(bridge.items()),'height with bridge',ht)
print('K N M height links peak S maxBoundJitter')
for K in (2,4,8,16,32,64,128):
    g,c,ok=build(range(K))
    assert c==1 and ok
    hist,height=geometry(g,K<=8)
    assert hist==Counter({i:K*stem[i]+(K-1)*bridge[i] for i in set(stem)|set(bridge)}) and height==ht
    j,c,ok=build(range(K),err)
    assert c==1 and ok
    print(K,len(g.t),sum(hist.values()),height,hist[0],g.peak()[1].dec(6),g.S.dec(6),
          (j.peak()[1].mag()+D-1)//D)
print('PASS N329–338 | feste Präparation | kein Autonomienachweis')
