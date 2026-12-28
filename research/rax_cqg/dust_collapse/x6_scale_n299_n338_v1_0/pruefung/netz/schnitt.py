# SPDX-License-Identifier: Apache-2.0
"""Zweite Rechnung zu N318. Nur Ganzzahlen und Brüche bis zur Ausgabe."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

def mean(k,m):
    # äussere und innere rechte Knoten separat
    return F(k-m,k)*(2*F(m,k-1)+(k-2)*(1-F(comb(k-1-m,2),comb(k-1,2))))

def exact(k,m,ring=False):
    graph=[{i-1,i+1}&set(range(k)) for i in range(k)]
    if ring:
        graph[0].add(k-1)
        graph[-1].add(0)
    s=0
    for L in combinations(range(k),m):
        s+=sum(bool(n.intersection(L)) for j,n in enumerate(graph) if j not in L)
    return F(s,comb(k,m))

def counts(m):
    # Nach b Bällen gebe es d doppelte Ziele und b−2d einzelne.
    state={0:1}
    for b in range(2*m):
        nxt={}
        for d,v in state.items():
            free=m-b+d
            single=b-2*d
            if free:nxt[d]=nxt.get(d,0)+v*free
            if single:nxt[d+1]=nxt.get(d+1,0)+v*single
        state=nxt
        yield sum(state.values())

def bounds(k,m):
    mu=mean(k,m)
    cap=min(2*m,k-m)
    for t,n in enumerate(counts(m),1):
        if t-1>=mu:break
        if t<=m:continue
        lower=(mu-t+1)/(cap-t+1)
        assert 0<lower<=1
        yield min(F(1),F(n,m**t)/lower),m,t

for k in range(4,15):
    for m in range(1,k):
        assert exact(k,m)==mean(k,m)<=exact(k,m,True)
print('Pfad und Ring K4..14, alle nichtleeren echten Schnitte PASS')
for k in [8,15,16,24,32,64,128,256,512,1024]:
    m=k//8
    v=next(u for u,j,t in bounds(k,m) if t==(3*m+1)//2)
    print('N318',k,format(float(v),'.10e'))
    if k in (32,64,128,256):
        best,a,b=min(x for j in range(1,k) for x in bounds(k,j))
        assert best<=v
        print('minimum',k,a,b,best,format(float(best),'.10e'))
