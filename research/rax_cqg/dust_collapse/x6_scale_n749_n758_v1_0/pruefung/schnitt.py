# SPDX-License-Identifier: Apache-2.0
"""Independent N757 negative/positive control using contact multiplicities only."""
import json
from itertools import combinations, permutations, product
from pathlib import Path

ABC='ABC'
edges=tuple(a+b for a in ABC for b in ABC)
groups=(('ABC','BCA','CAB'),('ACB','BAC','CBA'))
def block(p):
    return {a+b for a,b in zip(ABC,p)}
def signatures(seen):
    M={x:int(x in seen)+int(x[0]==x[1]) for x in edges}
    totals={(axis,s):sum(m for e,m in M.items() if e[axis]==s)
            for axis in range(2) for s in ABC}
    triples=tuple(sorted((m,*sorted((totals[0,e[0]],totals[1,e[1]])))
                         for e,m in M.items()))
    # Neither the side nor the initial contact set is marked.
    key=min(''.join(str(M[x+y if not swap else y+x]) for x in a for y in b)
            for a,b,swap in product(permutations(ABC),permutations(ABC),(0,1)))
    return key,triples

def control(k,parts):
    full,left=divmod(k,3)
    cuts=set()
    for seq in permutations(parts):
        used=set().union(*(block(p) for p in seq[:full]))
        choice=sorted(block(seq[full])) if left else []
        for s in combinations(choice,left):
            cuts.add(tuple(sorted(used.union(s))))
    return {signatures(x) for x in cuts}

def main():
    results=[]
    for k in range(10):
        a,b=[control(k,p) for p in groups]
        merged=a|b
        # Direct cross-check: the triple invariant classifies this finite sample.
        assert len(merged)==len({t for _,t in merged})==len({m for m,_ in merged})
        assert bool(a&b)==(k in (0,1,8,9))
        results.append(dict(k=k,positive=sorted(m for m,t in a),negative=sorted(m for m,t in b),
                            common=sorted(m for m,t in a&b),
                            invariant=dict(sorted(merged))))
    Path('schnitt.json').write_text(json.dumps(results,sort_keys=True,indent=2)+'\n',encoding='utf-8')
    print('PASS N757 | unmarked cuts | two independent invariants')

if __name__=='__main__':
    if not __debug__:raise SystemExit("Run without -O")
    main()
