"""Rebuild every admissible relation from covers by a bit-set transitive closure."""
import json
from collections import Counter
from itertools import combinations_with_replacement
from ordnung import OLD, LAYERS, PROBES, mixed_order, placements

def main():
    if not __debug__: raise RuntimeError("Ohne -O ausführen.")
    groups={g:[] for g in (7,8,9,10)}
    for p,u,g in placements():
        groups[g].append(p)
    assert [len(groups[g]) for g in groups]==[32,33,34,35]
    oldlinks=[(i,j) for i,j in OLD if not any((i,k) in OLD and (k,j) in OLD for k in range(23))]
    report={}
    for gate,ps in groups.items():
        u=set(range(gate,11))
        for m in (1,2):
            counts=Counter()
            for family in combinations_with_replacement(ps,m):
                n=23+m
                relations=[0]*n
                for i,j in oldlinks: relations[i]|=1<<j
                for b,p in enumerate(family,23):
                    for i in p:
                        if not any((i,j) in OLD for j in p): relations[i]|=1<<b
                    relations[b]|=1<<gate
                for k in range(n):
                    for i in range(n):
                        if relations[i]&(1<<k): relations[i]|=relations[k]
                assert not any(row&(1<<i) for i,row in enumerate(relations))
                reconstructed={(i,j) for i,row in enumerate(relations) for j in range(n) if row&(1<<j)}
                order,edges=mixed_order(family,u)
                assert reconstructed==order
                inherited={(i,j) for i,j in order if i<23 and j<23}
                assert inherited==OLD|{(21,j) for j in u}
                disrupted=[(i,j) for i,j in PROBES if any((i,k) in order and (k,j) in order for k in range(n))]
                assert bool(disrupted)==(gate==7)
                if gate==7:
                    assert (22,7) in disrupted
                    counts["Messlink_verloren"]+=1
                    continue
                for b,p in enumerate(family,23):
                    for i in p:
                        depth=sum((i,a) in OLD for a in p)
                        assert edges.get((i,b),0)==LAYERS[min(4,depth)]
                    for j in u:
                        depth=sum((a,j) in OLD for a in u)
                        assert edges.get((b,j),0)==LAYERS[min(4,depth)]
                # The two elimination rows used for all families with the same gate.
                if family==(ps[0],)*m:
                    reference={e:k for e,k in edges.items() if max(e)<23 and (e[0] in (21,22) or e[1]==21)}
                assert reference=={e:k for e,k in edges.items() if max(e)<23 and (e[0] in (21,22) or e[1]==21)}
                counts["Messlinks_erhalten"]+=1
            report[f"{gate}_{m}"]=dict(counts)
    print(json.dumps(report,sort_keys=True,indent=2))

if __name__=='__main__':
    main()
