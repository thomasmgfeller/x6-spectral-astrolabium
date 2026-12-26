# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter
from pathlib import Path
# Use a shared input file, independent interval sums.
rows=Path(__file__).resolve().parents[1].joinpath('n50/Arme.txt').read_text().splitlines()
times=[0]+[17,32,48,56]*6+[64]*9
links=(1,-9,16,-8)
checked=0
for num,row in enumerate(rows,1):
    future=[set() for _ in times]
    for i in range(1,25):
        future[0].add(i)
        future[i].update(range(i+1,1+4*((i-1)//4+1)))
    for j,e in enumerate(row.split(),25):
        future[0].add(j)
        for a in map(int,e):
            for i in range(1+4*a,5+4*a):
                future[i].add(j)
    count=Counter()
    for r in range(1,10):
        for sub in combinations(range(25,34),r):
            S=set(sub)
            past=S|{i for i,F in enumerate(future) if F&S}
            C={i:links[n] if (n:=len(future[i]&past))<4 else 0 for i in past}
            assert all(C[j]==1 for j in sub)
            checked+=1
            if r!=3:
                continue
            A=sum(C.values())
            B=sum(c*times[i] for i,c in C.items())
            if A:
                y=Q(B,A)
                if 1-A==-26: assert y==64
                assert sum(c*(y-times[i]) for i,c in C.items())==0
                F=19+Q(19,3528)*sum(c*(y-times[i])**2 for i,c in C.items())
                w=Q(1,8)+F/4096
                status='early' if y<=64 else 'weight' if not 0<w<1 else 'free'
                if status=='free':
                    assert all(w*C[j]*(y-64)>0 for j in sub)
            else:
                status='none' if B else 'degenerate'
            count[(1-A,status)]+=1
    print(num,sorted(count.items()),'free',sum(v for (d,s),v in count.items() if s=='free'))
    assert count.total()==84 and count[(-26,'free')]==0 and not any(s=='degenerate' for d,s in count)
assert checked==9*511
print('PASS',checked,'nonempty selections | frozen previous children incompatible with positive later probe')
