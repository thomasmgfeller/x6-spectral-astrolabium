# SPDX-License-Identifier: Apache-2.0
"""Predetermined geometric insertions. No evolution of fields."""
from collections import Counter, defaultdict
from itertools import combinations, permutations
from fractions import Fraction as Q
from math import comb

# Explicit representatives in the independent countercheck (including repetitions).
from pathlib import Path
graphs=Path(__file__).with_name('Arme.txt').read_text().splitlines()
V=range(6)
C=(1,-9,16,-8)

def order(edges):
    past=[set()]
    for a in V:
        for j in range(4):
            past.append({0}|set(range(1+4*a,1+4*a+j)))
    for pair in edges:
        past.append({0}|{1+4*a+j for a in pair for j in range(4)})
    return past

def value(past):
    score=len(past)
    for down in past:
        for i in down:
            n=sum(i in past[j] for j in down)
            if n<4:
                score-=C[n]
    return score

def fast(sub):
    deg=Counter(a for e in sub for a in e)
    return 1-len(sub)+sum((0,1,-8,8)[d] for d in deg.values())

def hist(E, full):
    n=order(E)
    if full:
        assert value(n)==28
    result=[]
    for r in range(10):
        h=Counter()
        for ids in combinations(range(9),r):
            sub=[E[i] for i in ids]
            d=fast(sub)
            if full:
                past=set()
                for i in ids:
                    past|=n[i+25]|{i+25}
                assert value(n+[past])-28==d
                if r==3:
                    triangle=len(set(sub))==3 and len(set().union(*sub))==3
                    assert (d==-26)==triangle
            h[d]+=1
        assert h.total()==comb(9,r)
        result.append(tuple(sorted(h.items())))
    return tuple(result)

seen=set()
by=defaultdict(list)
for num,line in enumerate(graphs,1):
    E=tuple(tuple(map(int,x)) for x in line.split())
    assert Counter(a for e in E for a in e)==Counter({a:3 for a in V})
    H=hist(E,True)
    by[H].append(num)
    orbit={tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in E)) for p in permutations(V)}
    assert seen.isdisjoint(orbit)
    seen.update(orbit)
    for e in sorted(orbit):
        assert hist(e,False)==H
    print('rep',num,'orbit',len(orbit),'hits',dict(H[3]).get(-26,0),'of 84')
    if num==8:
        P=H
    if num==9:
        K=H
assert len(seen)==760
print('histogram partition',list(by.values()))
print('r | K | prism | common scores | TV')
for r in range(10):
    k,p=map(dict,(K[r],P[r]))
    shared=sorted(k.keys() & p.keys())
    tv=Q(sum(abs(k.get(x,0)-p.get(x,0)) for x in k.keys()|p.keys()),2*comb(9,r))
    print(r,k,p,shared,tv)
    if r<=2 or r==9:
        assert k==p
assert dict(K[3]).get(-26,0)==0 and dict(P[3])[-26]==2
print('PASS N50 | 4608 exact insertions | diagnostic only | P3 HOLD')
for r in range(10):
    groups=defaultdict(list)
    for h,reps in by.items():
        groups[h[r]].extend(reps)
    print('follow-up r',r,'classes',len(groups))
    for scores,reps in groups.items():
        print(reps,dict(scores))
print('PASS | exploratory partition check | physical scaling NOT_RUN')
