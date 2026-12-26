# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q
from itertools import product
from runpy import run_path
from pathlib import Path
from collections import Counter
if not __debug__:
    raise SystemExit("assertions required")
p=run_path(str(Path(__file__).resolve().parents[1]/"n33/test.py"))["p"]
H=Q(19,3528)
coeff=(1,-9,16,-8)
chains=((17,32,48,56),(8,17,32,48,56))

def terms(i,j):
    # Ancestors of the test child, distances measured in u.
    rows=[(64,1)]*(i+j)
    for k,chain in zip((i,j),chains):
        if k:
            rows.extend((u,coeff[d]) for d,u in enumerate(reversed(chain),k) if d<4)
    # Root is too remote whenever selected.
    return rows

def free(rows):
    a=sum(c for u,c in rows)
    b=sum(c*u for u,c in rows)
    d=3528+sum(c*u*u for u,c in rows)
    if not a:
        return not b and not d
    return a*d==b*b and Q(b,a)>64

assert all(free(list(zip(chain[-4:],reversed(coeff)))) for chain in chains)
out=Counter()
for m in range(2,9):
    before=out.copy()
    for a in range(1,m):
        for mask in product((0,1),repeat=m):
            if not sum(mask):
                continue
            i,j=sum(mask[:a]),sum(mask[a:])
            delta=[Q(72-64,8)*v for v in mask]
            assert sum(delta)==i+j and max(delta)>0
            rows=terms(i,j)
            assert len([u for u,c in rows if u==64 and c==1])==sum(mask)
            out[free(rows)]+=1
    print("m",m,"trials",sum((out-before).values()),"free new",out[True]-before[True])
print("total",out.total(),"old J broken",out.total(),"free new",out[True])
assert out[True] == 0
assert out.total()==sum((m-1)*(2**m-1) for m in range(2,9))
for n in [3,4,8,16,32,64]:
    for k in [0,1]:
        add=[]; tree=[]
        for i in range(n+1):
            for j in range(n-i+1):
                x,y=Q(i,n),Q(j,n)
                add.append(abs(p(x+y,k)-p(x,k)-p(y,k)))
                if i*j*(n-i-j):
                    tree.append(abs(p(x+y,k)*p(x/(x+y),k)-p(x,k)))
        assert bool(max(add))==bool(max(tree))==bool(k)
        print("n",n,"k",k,"violations/max",sum(map(bool,add)),max(add),sum(map(bool,tree)),max(tree))
print("PASS N35 | mathematical controls | physical scaling NOT_RUN | P3 HOLD")
