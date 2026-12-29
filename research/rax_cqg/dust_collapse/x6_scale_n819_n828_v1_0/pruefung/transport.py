# SPDX-License-Identifier: Apache-2.0
"""Lift the 72 actions and transport every applicable input by its contact pair."""
from pathlib import Path
import sys
from itertools import product, permutations, combinations
from collections import Counter
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import leser as z


def main():
    o=z.stems()
    space=z.matrices()
    configs=Counter()
    for m in space:
        for p,q in combinations(z.edges(m),2):
            configs[p,q]+=1
    assert len(configs)==45
    permutations6=[]
    P=list(permutations(range(3)))
    for l,r,swap in product(P,P,(0,1)):
        f=list(range(198))
        for side,perm in enumerate((l,r)):
            for start,width in ((59,6),(77,7)):
                for i,j in enumerate(perm):
                    for ix in range(width):
                        f[99*side+start+i*width+ix]=99*side+start+j*width+ix
        if swap:
            f=[(i+99)%198 for i in f]
        assert sorted(f)==list(range(198))
        for i,j in enumerate(f):
            assert {f[t] for t in o.past[i]}==o.past[j]
            assert (o.t[i]-o.t[j]).zero() and (o.w[i]-o.w[j]).zero()
        g=tuple(o.rs.index(f[j]) for j in o.rs)
        permutations6.append(g)
        assert all(f[o.rs[i]-1]==o.rs[g[i]]-1 for i in range(6))
        for m in space:
            moved=[tuple(sorted((g[x],g[y]))) for x,y in z.edges(m)]
            image=tuple(moved.count(p) for p in product(range(3),range(3,6)))
            assert image in space
            # Compare all selected pairs with a direct enumeration in the target.
            def pairs(edges):
                return Counter(tuple(sorted(pair)) for pair in combinations(edges,2))
            assert pairs(moved)==pairs(z.edges(image))
    assert len(set(permutations6))==72
    count=total=0
    for (p,q),n in configs.items():
        used=set(p+q)
        assert used==set(q+p) and n==(67,31,24)[4-len(used)]
        for mask in z.masks(used):
            for g in permutations6:
                moved=tuple(sorted(tuple(sorted(g[x] for x in pair)) for pair in (q,p)))
                assert configs[moved]==n
                occupied=set(moved[0]+moved[1])
                assert len(occupied)==len(used)
                out=['0']*6
                for i,j in enumerate(g):
                    out[j]=mask[i]
                assert all(out[j]=='0' for j in occupied)
                assert out.count('q')==mask.count('q') and out.count('r')==mask.count('r')
                count+=1
                total+=n
    assert total==43416*72
    return dict(actions=len(permutations6),patterns=len(configs),pattern_maps=count,
                with_multiplicity=total,matrices=len(space))


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))
