# SPDX-License-Identifier: Apache-2.0
"""Construct all decompositions. Compare invariance, serial cuts and batches."""
from itertools import permutations, combinations, product
from collections import Counter
from functools import lru_cache
from math import prod
import json
from pathlib import Path

V=range(3)
names='ITSCDR'
pairs={a:frozenset(3*i+j for i,j in enumerate(p)) for a,p in zip(names,permutations(V))}
board=frozenset(range(9))
initial=pairs['I']
def sign(a):
    p=[v%3 for v in sorted(pairs[a])]
    return (-1)**sum(i>j for i,j in combinations(p,2))

def transform(es,p,q):
    return frozenset(3*p[e//3]+q[e%3] for e in es)
G=list(product(permutations(V),repeat=2))
H=[g for g in G if transform(initial,*g)==initial]
def matchings():
    return [''.join(w) for w in permutations(names,3) if frozenset.union(*(pairs[c] for c in w))==board]

def spread(cells):
    return [sum(e//3==i for e in cells) for i in V]+[sum(e%3==i for e in cells) for i in V]

@lru_cache(None)
def batches(used):
    # Filter next nonempty disjoint subsets directly by the N616 minima.
    if used==board:
        return Counter({0:1})
    h=spread(used)
    rest=sorted(board-used)
    ans=Counter()
    for n in (1,2,3):
        for block in combinations(rest,n):
            if max(spread(block))!=1: continue
            if not all(h[e//3]==min(h[:3]) and h[3+e%3]==min(h[3:]) for e in block):continue
            for length,count in batches(used.union(block)).items():
                ans[length+1]+=count
    return ans

def prefix_data(word):
    es=frozenset()
    out=[]
    for c in word:
        for n in range(3):
            for subset in combinations(sorted(pairs[c]),n):
                x=es.union(subset)
                out.append((len(x),tuple(sorted(x)),tuple(spread(x))))
        es=es.union(pairs[c])
    return out+[(9,tuple(sorted(board)),tuple(spread(board)))]

def main():
    words=matchings()
    assert len(words)==12 and len(H)==6
    audit={}
    partial={s:[set() for i in range(10)] for s in (-1,1)}
    for w in words:
        z=prod(sign(c) for c in w)
        hist=sorted((len(initial & pairs[c]) for c in w),reverse=True)
        assert hist==([3,0,0] if z==1 else [1,1,1])
        grouped={pairs[c] for c in w}
        assert all({transform(p,*g) for p in grouped}==grouped for g in H)
        assert all(len(pairs[c]&pairs[d])==1 for c in w for d in set(names)-set(w))
        for g in G:
            signs={v:sign(k) for k,v in pairs.items()}
            assert prod(signs[transform(pairs[c],*g)] for c in 'I'+w)==z
        # Observe all previously ordered blocks separately, including the prefix.
        subgroup=H
        sizes=[]
        for c in w:
            sizes.append(len({transform(pairs[c],*g) for g in subgroup}))
            subgroup=[g for g in subgroup if transform(pairs[c],*g)==pairs[c]]
        assert any(a>1 for a in sizes)
        for n,x,h in prefix_data(w):
            partial[z][n].add((x,h))
        audit[w]=dict(sign=z,repeats=hist,next_orbit_sizes=sizes)
    cuts=[]
    for n,(u,v) in enumerate(zip(partial[1],partial[-1])):
        left,right=({x for x,h in s} for s in (u,v))
        a,b=(Counter(h for x,h in s) for s in (u,v))
        assert a==b
        assert bool(left & right)==(n in (0,1,8,9))
        cuts.append(dict(n=n,positive=len(left),negative=len(right),common=len(left & right),distinct_counts=len(a)))
    bylength=batches(frozenset())
    polynomial=Counter(sum(t) for t in product([1]+[2]*6+[3]*6,repeat=3))
    assert bylength=={k:12*v for k,v in polynomial.items()}
    assert sum(bylength.values())==26364 and bylength[9]==2592
    result=dict(ordered_partitions=audit,cuts=cuts,successful_batches=bylength,
                protocol_count=sum(bylength.values()),prefix_stabilizer=len(H),
                simultaneous_renamings=len(G))
    Path('runden.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n',encoding='utf8')
    print('PASS 12 decompositions in order, 10 cuts and 26364 batch histories')

if __name__=='__main__':
    if not __debug__:raise SystemExit('Use assertions')
    main()
