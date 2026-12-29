# SPDX-License-Identifier: Apache-2.0
"""N751. Automorphism bounds by individualisation and refinement on the raw order."""
import importlib.util
import json
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path

spec=importlib.util.spec_from_file_location('kern',Path(__file__).with_name('kern.py'))
k=importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)
I=(0,1,2)
G=list(permutations(I))
K=2**26
zeroes=(0,0,0)

def build(n):
    o=k.Order()
    o.stem(6)
    o.stem(6)
    time=(k.r-9*k.q+32*k.ell-16*k.v)*k.Q(1,8)
    for p in (I,I,(1,2,0),(2,0,1))[:n]:
        for i,j in enumerate(p):
            o.add('X',time,[o.pins[0][i+1],o.pins[1][j+1]],late=True,bridge=True)
    o.check()
    return o

def check(o,f):
    assert sorted(f)==list(range(len(o.past)))
    for i,j in enumerate(f):
        assert {f[x] for x in o.past[i]}==o.past[j]
        for a in (o.t,o.w,o.R):
            assert (a[i].a,a[i].b)==(a[j].a,a[j].b)

def internal(o):
    # Precursor arms, six old pairs, three twin e-f-g pairs and three k-l pairs.
    for s in (0,99):
        arms=[(5,14,9)]+[(23+b+u,23+b+v,3) for b in (0,18)
                         for u,v in ((0,9),(6,15))]
        others=[(23+i,41+i,3) for i in range(0,18,3)]
        others+=[(59+6*i,62+6*i,3) for i in I]+[(78+7*i,80+7*i,2) for i in I]
        for moves in [arms]+[[t] for t in others]:
            f=list(range(len(o.t)))
            for a,b,w in moves:
                for j in range(s,s+w):
                    f[a+j],f[b+j]=f[b+j],f[a+j]
            check(o,f)

def refine(past):
    # Invariant colours of strict past and future. A point stabiliser preserves
    # every colour after individualisation, so the product bounds the order.
    future=[[] for _ in past]
    for j,row in enumerate(past):
        for i in row:
            future[i].append(j)
    def stable(c):
        while True:
            labels={}
            def code(i):
                key=(c[i],tuple(sorted(c[x] for x in past[i])),tuple(sorted(c[x] for x in future[i])))
                return labels.setdefault(key,len(labels))
            new=[code(i) for i in range(len(c))]
            if len(labels)==len(set(c)):
                return new
            c=new
    c=stable([0]*len(past))
    chain=[]
    for i in [0,83,90]+list(range(198,len(c)))+list(range(198)):
        size=c.count(c[i])
        if size>1:
            chain.append([i,size])
            c[i]=len(c)
            c=stable(c)
    assert len(set(c))==len(c)
    return chain

def effective(o):
    # Contacts ordered by parent pair and copy, with copy 0 first.
    contacts=[]
    for x in range(198,len(o.past)):
        i,j=[next(i for i in I if side[i+1] in o.past[x]) for side in o.pins]
        contacts.append((i,j,int((i,j,0) in contacts)))
    maps=[]
    for swap,p in product((0,1),G):
        for bits in (product((0,1),repeat=3) if len(contacts)==12 else [zeroes]):
            f=list(range(len(o.past)))
            for s in (0,99):
                for i in I:
                    for a,w in [(59,6),(77,7)]:
                        for j in range(s+a,s+a+w):
                            f[j+w*i]=j+w*p[i]
            if swap:
                f[:198]=[(a+99)%198 for a in f[:198]]
            for u,(i,j,b) in enumerate(contacts):
                a,d=(p[j],p[i]) if swap else (p[i],p[j])
                f[198+u]=198+contacts.index((a,d,b^(bits[i] if i==j else 0)))
            check(o,f)
            maps.append(f)
    assert len(set(tuple(f) for f in maps))==len(maps)
    return contacts,maps

def audit(n):
    o=build(n)
    internal(o)
    cells,maps=effective(o)
    chain=refine(o.past)
    bound=prod(s for i,s in chain)
    assert bound==K*len(maps)
    result=dict(chain=chain,raw=bound,side_preserving=bound//2,kernel=K)
    if n==1:
        return result
    groups={}
    for z in combinations(range(12),3):
        if all({cells[x][i] for x in z}==set(I) for i in (0,1)):
            t=sum(cells[x][0]==cells[x][1] for x in z)
            groups.setdefault(t,[]).append(tuple(198+x for x in z))
    assert {t:len(v) for t,v in groups.items()}=={3:8,1:6,0:2}
    for t,v in groups.items():
        for pool in (maps[:48],maps):
            for z in v:
                images=[tuple(sorted(f[i] for i in z)) for f in pool]
                assert set(images)==set(v)
                assert images.count(z)*len(v)==len(pool)
                point=sum(all(f[i]==i for i in (*range(198),*z)) for f in pool)
                assert point==2**(3-t)
    result.update(ideals=groups,side_preserving_embeddings=16*6*K,
                  free_embeddings=16*12*K,contact_order=cells)
    return result

if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Run without -O")
    data=dict(initial=audit(1),final=audit(4))
    Path('symmetrie.json').write_text(json.dumps(data,sort_keys=True,indent=2)+'\n',encoding='utf-8')
    print("PASS N751 | raw bounds, lifts, 16 initial ideals, 3 orbits")
