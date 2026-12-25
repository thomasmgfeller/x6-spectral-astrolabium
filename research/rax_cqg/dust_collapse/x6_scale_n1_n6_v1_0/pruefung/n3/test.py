# SPDX-License-Identifier: Apache-2.0
"""Independent counts and a necessary volume resolution. Only standard library."""
from fractions import Fraction as Q
from pathlib import Path
import sys
from itertools import product
if not __debug__:
    raise SystemExit("Run without -O")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ref'))
from a36.test import box, point, system, schalte, sym

def counts(s):
    e,c,*_ = system(s,schalte('L',Q(1941),s,0)[:3],Q(1941),Q(),Q(2049),sym(35+s)-3)
    groups = [{i for i,k in c if k==j} for j in (16,19)]
    assert groups == [{0,1,2,15},{0,1,2,15,16}]
    return e+3, [len(g) for g in groups]

def outward(lo,hi):
    scale=10**9
    return f'[{lo*scale//1}, {-((-hi*scale)//1)}] x 10^-9'

for s in (-1,1):
    size, past = counts(s)
    bounds=box(s)
    a,b=[point(*bounds,v) for v in (-1,1)]
    for j,n,(l,h),(L,H) in zip((16,19),past,a,b,strict=True):
        assert 0<l<h<L<H
        # V(+)/V(-) must equal w(-)/w(+) if all other factors are common.
        low,high=1-h/L,1-l/H
        if s==-1 and j==16:
            assert Q('17.33')<10**6*low<=10**6*high<Q('17.35')
        assert 0<low<=high<Q(1,size)
        assert all(not low<=1-Q(i,k)<=high for i,k in product(range(1,size+1),repeat=2))
        needed = -((-1/high)//1)
        # exact relative minimax error of a single common weight
        assert (L-h)/(L+h) > high/3
        print(f'N{size-2} j={j} | decrease in ppm',outward(low*10**6,high*10**6),
              '| equal past counts',n,n,'| excluded pairs',size**2,
              '| baseline count >=',needed,'| minimax relative error ppm',
              outward((L-h)/(L+h)*10**6,(H-l)/(H+l)*10**6))
# Independent kinematic control. Volumes from determinants and full bounding box.
def det(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))
for X,Y,Z in [(Q(1),Q(1),Q(1)),(Q(1,2),Q(3,4),Q(1))]:
    cells=[]
    for i,j,k in product(range(2),repeat=3):
        edges=[]
        for di,dj,dk in [(1,0,0),(0,1,0),(0,0,1)]:
            edges.append(((i+di)*X-i*X,(j+dj)*Y-j*Y,(k+dk)*Z-k*Z))
        cells.append(det(*edges))
    V=2*X*2*Y*2*Z
    assert sum(cells)==V and all(Q(1,8)/v==1/V for v in cells)
    print('8 cells | volume',V,'| density',1/V)
print('PASS N3 | count hypothesis excluded, geometric control conditional')
