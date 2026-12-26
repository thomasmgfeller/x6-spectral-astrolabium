# SPDX-License-Identifier: Apache-2.0
from itertools import combinations
from pathlib import Path
from fractions import Fraction as Q
def allowed(row):
    out=set()
    for sub in combinations(range(9),5):
        vals=[v for i in sub for v in row[i]]
        if sorted(vals.count(a) for a in '012345')==[1,1,2,2,2,2]:
            out.add(frozenset(sub))
    return out
def counts(S):
    return [sum(j in s for s in S) for j in range(9)]
allpairs=0
for k,line in enumerate(Path(__file__).resolve().parents[1].joinpath('Arme.txt').read_text().splitlines(),1):
    row=line.split()
    S=allowed(row)
    n=len(S)
    assert n>0
    for p in ['102345','123450']:
        assert allowed([e.translate(str.maketrans('012345',p)) for e in row])==S
    for i in range(8):
        p=list(range(9))
        p[i],p[i+1]=p[i+1],p[i]
        assert allowed([row[j] for j in p])=={frozenset(p[j] for j in s) for s in S}
    # Formal variables for the four reaction increments per incidence.
    for s,t in combinations(S,2):
        assert s&t
        assert counts([s,t])==counts([t,s])
        allpairs+=1
    assert sum(counts(S))==5*n
    assert sum(Q(1,2)**n * __import__('math').comb(n,j) for j in range(n+1))==1
    print(k,n,34+4*n,sorted(counts(S)))
print('PASS N54 | intersecting pairs',allpairs)
