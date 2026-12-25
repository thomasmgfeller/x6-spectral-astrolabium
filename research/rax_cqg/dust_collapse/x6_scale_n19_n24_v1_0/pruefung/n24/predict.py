# SPDX-License-Identifier: Apache-2.0
"""Inputs only on stdin. Output in units 10^-14."""
from decimal import Decimal as D, getcontext
import json, sys
from math import prod
from itertools import permutations
getcontext().prec=85

def weights(idx,t):
    for i in idx:
        other=[k for k in idx if k!=i]
        den=prod(i-k for k in other)
        w=D(prod(8*t-k for k in other))/den
        a=-64*D(sum(prod(8*t-k for k in other if k not in (u,v))
                    for u,v in permutations(other,2)))/den
        yield i,w,a

def forecast(rows):
    out=[]
    for key,n,*values in rows:
        r=[D(x)/10**n for x in values]
        assert r[0]==10
        for t in (1,3,6):
            for label,subset in [('G',[0,3]),('P',[0,1,3]),('K',[0,1,2,3]),('Y',[])]:
                if subset:
                    w=list(weights(subset,t))
                    # R0 is itself an observation
                    path=sum((int(i==0)-b)*r[i] for i,b,c in w)
                    acc=sum(c*r[i] for i,b,c in w)
                else:
                    y=r[0]*r[0].sqrt()
                    s=(r[3]*r[3].sqrt()-y)*8/3
                    assert y+s*t>0
                    R=(y+s*t)**(D(2)/3)
                    path=r[0]-R
                    acc=2*s*s/(9*R**2)
                out.append([key,n,t,label,round(path*10**14),round(acc*10**14)])
    return out

if __name__=='__main__':
    print(json.dumps(forecast(json.load(sys.stdin))))
