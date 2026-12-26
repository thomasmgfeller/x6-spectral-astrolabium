# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
from collections import Counter

def matrices():
    for line in Path(__file__).resolve().parents[1].joinpath("Arme.txt").read_text().splitlines():
        edges=line.split()
        groups=[g for g in combinations(range(9),5) if
                sorted(Counter("".join(edges[i] for i in g)).values())==[1,1,2,2,2,2]]
        gram=[[F(sum(i in g and j in g for g in groups)) for j in range(9)] for i in range(9)]
        a=[row+[F(i==j) for j in range(9)] for i,row in enumerate(gram)]
        det=1
        for i,row in enumerate(a):
            pivot=row[i]
            assert pivot>0
            det*=pivot
            a[i]=[v/pivot for v in row]
            for j,r in enumerate(a):
                if j!=i:
                    a[j]=[v-r[i]*q for v,q in zip(r,a[i])]
        Q=[[sum(a[i][9+j] for i in g) for j in range(9)] for g in groups]
        for i in range(9):
            for j in range(9):
                assert sum(r[j] for r,g in zip(Q,groups) if i in g)==int(i==j)
        yield groups,Q,det

if __name__=="__main__":
    H=F(19,3528)
    d=F(144,35)
    def slope(x):
        return -8*(531-H*d*d*(96*x*x+4*x+11))/4096
    for l,r in [(5,6),(9,11)]:
        print(l,r,float(slope(l)),float(slope(r)))
        assert slope(l)*slope(r)>0
    print("class groups det rank free max_row_abs_sum_Q")
    for i,(g,q,det) in enumerate(matrices(),1):
        print(i,len(g),det,9,len(g)-9,max(sum(map(abs,r)) for r in q))
    assert i==9
    print("PASS N57 | exact right inverses")
