# SPDX-License-Identifier: Apache-2.0
"""N16. Exhaustive fixed-size tail family, plus order and degree checks."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from itertools import combinations
import runpy

if not __debug__:
    raise SystemExit('Run without -O')
base=Path(__file__).resolve().parent
a=runpy.run_path(str(base.parent/'n15'/'test.py'))
seed,step,bonds,defect=[a[x] for x in ('seed','step','bonds','defect')]


def iterate(m,d):
    G=seed(m,d)
    rename={x:-(1+x) for x in G}
    H={rename[x]:{rename[y] for y in G[x]} for x in reversed(G)}
    n=[]
    D=[]
    for t in range(6):
        assert {rename[x]:{rename[y] for y in G[x]} for x in G}==H
        n.append(len(G))
        D.append(defect(G))
        if t==5:
            break
        # Identify new vertices by the induced map, including all neighbour sets.
        rename={p:frozenset(rename[x] for x in p) for p in bonds(G)}
        predicted_degree=Counter(len(G[x])+len(G[y])-2 for x,y in bonds(G))
        G=step(G)
        assert Counter(map(len,G.values()))==predicted_degree
        # Independent pair comparison after renaming
        E=bonds(H)
        H={p:set() for p in E}
        for p,q in combinations(E,2):
            if p&q:
                H[p].add(q)
                H[q].add(p)
    assert n[:2]==[m,m]
    assert D[0]==int(d>0)
    dn=[b-c for c,b in zip(n,n[1:])]
    dd=[b-c for c,b in zip(dn,dn[1:])]
    assert dd==[dn[t]+D[t] for t in range(4)]
    if d:
        assert all(v>0 for v in dn[1:]+dd)
    else:
        assert not any(D+dn+dd)
    return n,D,dn,dd


def main():
    assert sha256((base/'Plan.md').read_bytes()).hexdigest()=="5508e2973f3d7980838883f057f2ec223544aa583a6bea996c25b736f2eaa7c2"
    total=0
    for m in a['sizes']:
        alln=[]
        for d in range(m-3):
            n,D,dn,dd=iterate(m,d)
            alln.append(tuple(v-m for v in n))
            if d in (0,1,3):
                print(m,'Pfad',d,'n',*n,'D',*D,'dn',*dn,'dd',*dd,'rel5',F(n[5]-m,m))
                actual=a['recover'](a['history'](seed(m,d)))
                assert [len(g) for g in actual]==n and [defect(g) for g in actual]==D
        counts=Counter(alln[1:])
        for delta,frequency in sorted(counts.items()):
            print(m,'Verlauf n-m',*delta,'Häufigkeit',frequency)
        print(m,'Spanne n5-m',min(z[-1] for z in counts),max(z[-1] for z in counts))
        total+=len(alln)-1
    print('PASS N16 |',total,'Defekte plus 4 Kreise | dimensionslose Reaktion | P3 HOLD')


if __name__=="__main__":
    main()
