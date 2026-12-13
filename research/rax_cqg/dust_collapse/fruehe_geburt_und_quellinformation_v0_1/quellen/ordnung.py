"""Finite strict orders represented by one predecessor bit mask per vertex."""
from collections import Counter
from functools import lru_cache
import json

def bits(mask):
    while mask:
        bit=mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def read(path):
    d=json.loads(path.read_bytes())
    vertices=d['nodes']
    assert vertices==list(range(len(vertices)))
    pred=[0]*len(vertices)
    for a,b in d['edges']:
        pred[b] |= 1<<a
    for z in vertices:
        for b in vertices:
            if pred[b] & (1<<z):
                pred[b] |= pred[z]
    assert all(not (pred[i] & (1<<i)) for i in vertices)
    return tuple(pred)


def induce(order, kept):
    renumber={v:i for i,v in enumerate(kept)}
    return tuple(sum(1<<renumber[p] for p in bits(order[v]) if p in renumber) for v in kept)


def join(prefix, old):
    mask=(1<<len(prefix))-1
    return prefix+tuple(mask | (past<<len(prefix)) for past in old)


@lru_cache(maxsize=2048)
def future(order):
    return tuple(sum(1<<j for j,past in enumerate(order) if past & (1<<i)) for i in range(len(order)))


def maxima(order,mask):
    return [i for i in bits(mask) if not future(order)[i] & mask]


@lru_cache(maxsize=2048)
def ideals(order):
    items=sorted(range(len(order)),key=lambda i:order[i].bit_count())
    masks=[0]
    for i in items:
        masks += [m | (1<<i) for m in masks if order[i] & m==order[i]]
    return tuple(masks)


def shape(order):
    return tuple(sorted((a.bit_count(),b.bit_count()) for a,b in zip(order,future(order))))


@lru_cache(maxsize=16384)
def isomorphisms(a,b,fixed=0):
    """Number of bijections preserving the strict order and the first fixed names."""
    if len(a)!=len(b) or shape(a)!=shape(b):
        return 0
    n=len(a)
    if a==b and fixed==n:
        return 1
    f,g=future(a),future(b)
    ca=cb=tuple(range(1,fixed+1))+(0,)*(n-fixed)
    while True:
        def signatures(p,q,col):
            return [(col[i],tuple(sorted(col[v] for v in bits(p[i]))),
                     tuple(sorted(col[v] for v in bits(q[i])))) for i in range(n)]
        xa,xb=signatures(a,f,ca),signatures(b,g,cb)
        if Counter(xa)!=Counter(xb):
            return 0
        palette={v:i for i,v in enumerate(sorted(set(xa)))}
        na,nb=tuple(palette[v] for v in xa),tuple(palette[v] for v in xb)
        stable=len(set(na))==len(set(ca))
        ca,cb=na,nb
        if stable:
            break
    options={i:tuple(j for j in range(n) if cb[j]==ca[i]) for i in range(n)}
    sequence=sorted(range(n),key=lambda i:len(options[i]))
    assigned={}
    def count(index,used):
        if index==n:
            return 1
        i=sequence[index]; total=0
        for j in options[i]:
            if used & (1<<j):
                continue
            if any(((a[i]>>u)&1)!=((b[j]>>v)&1) or ((f[i]>>u)&1)!=((g[j]>>v)&1)
                   for u,v in assigned.items()):
                continue
            assigned[i]=j
            total+=count(index+1,used|(1<<j))
            del assigned[i]
        return total
    return count(0,0)
