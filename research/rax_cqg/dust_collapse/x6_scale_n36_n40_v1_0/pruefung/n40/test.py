# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
from fractions import Fraction as Q
import runpy
from itertools import product
from collections import Counter
src=runpy.run_path(str(Path(__file__).resolve().parents[1]/'n37/test.py'))
advance,seed=src['advance'],src['seed']

def run(z,limit,uniform,bits=8192):
    t=list(z[:4])
    J=list(z[4:])
    total=sum(J)
    start=sum(x*a for x,a in zip(t,J))
    center=total/19
    weights=[]
    for n in range(limit):
        try: out,w=advance(z)
        except ValueError as e: return weights,str(e)
        if max(max(a.numerator.bit_length(),a.denominator.bit_length()) for a in out+(w,))>bits:
            return weights,'resource'
        if n<6 and uniform: assert abs(w-center)<min(center,1-center)
        y=out[3]
        assert y>t[-1] and 0<w<1
        F=19
        J.append(Q(0))
        for h,c in enumerate((1,-9,16,-8),1):
            d=y-t[-h]
            J[-1-h]+=c*d*w
            J[-1]-=c*d*w
            F+=c*d*d
        t.append(y)
        weights.append(w)
        assert F==0 and not any(J[:-4]) and tuple(J[-4:])==out[4:]
        assert sum(J)==total and sum(x*a for x,a in zip(t[-4:],J[-4:]))==start+19*sum(weights)
        if uniform:
            assert y==n+4
            if n>=3:
                assert 32*w-16*weights[-2]+2*weights[-3]+weights[-4]==total
                assert abs(w-center)<=Q(19,32)*max(abs(a-center) for a in weights[-4:-1])
        z=out
    return weights,'limit'

counts=Counter()
for base in (Q(1,16),Q(1,8),Q(1,2)):
    low,high=1,0
    for signs in [(0,)*4]+list(product((-1,1),repeat=4)):
        p=tuple(base*(a+abs(a)*Q(s,64)) for a,s in zip((32,-16,2,1),signs))
        z=seed[:4]+p
        W,status=run(z,128,True)
        assert len(W)==128 and W[:7]==run(z,7,True)[0]
        low,high=min(low,*W),max(high,*W)
        counts[status]+=1
    print('base',base,'17 x 128, extrema (approx.)',round(float(low),8),round(float(high),8))
print('uniform',dict(counts))
counts.clear()
for k,i,s in product((2,4,6),range(4),(-1,1)):
    z=tuple(a+(Q(s,10**k) if j==i else 0) for j,a in enumerate(seed))
    W,status=run(z,16,False)
    assert W[:2]==run(z,2,False)[0]
    counts[status]+=1
    print('10^',-k,'clock',i,'sign',s,'accepted',len(W),'end',status)
print('perturbed',dict(sorted(counts.items())))
for s in (-1,1):
    z=tuple(a+(Q(s,10**6) if j==3 else 0) for j,a in enumerate(seed))
    V,why=run(z,16,False,65536)
    assert V[:7]==run(z,16,False)[0]
    print('extended 65536 bits',s,len(V),why)
print('PASS N40 | audit only | geometry fixed | P3 HOLD')
