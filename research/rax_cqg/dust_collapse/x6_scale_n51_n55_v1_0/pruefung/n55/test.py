# SPDX-License-Identifier: Apache-2.0
"""Rational intervals, square roots enclosed by integer square roots."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from runpy import run_path

class I:
    def __init__(self,l,h=None):
        self.l,self.h=Q(l),Q(h if h is not None else l)
        assert self.l<=self.h
    def __add__(self,b):
        b=iv(b)
        return I(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,b):return self+-b
    def __rsub__(self,b):return b+-self
    def __mul__(self,b):
        b=iv(b)
        p=[a*y for a in (self.l,self.h) for y in (b.l,b.h)]
        return I(min(p),max(p))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=iv(b)
        assert b.l*b.h>0
        return self*I(1/b.h,1/b.l)
    def sqrt(self):
        k=10**28
        return I(Q(isqrt(int(self.l*k*k)),k),Q(isqrt(int(self.h*k*k))+1,k))
    def zero(self):
        assert self.l<=0<=self.h and self.h-self.l<Q(1,10**6)
    def __str__(self):
        k=10**11
        def show(n):return ('-' if n<0 else '')+str(abs(n)//k)+'.'+str(abs(n)%k).zfill(11)
        return '['+show(self.l*k//1)+','+show(-((-self.h*k)//1))+']'
def iv(v):return v if isinstance(v,I) else I(v)
def sq(v):return v*v

prev=run_path(str(Path(__file__).resolve().parents[1]/'n53/test.py'))
_,d,(w1,w2,w3),roots=prev['result']((1,1,2,2,2,2))
H=Q(19,3528)
k=H*d*d
for j,bounds in enumerate(roots):
    x=I(*bounds)
    w4=(531+k*(-32*sq(x)-2*x-11))/4096
    (w1-18*w2+48*w3-8*x*w4).zero()
    P=w2-18*w3+16*(x-1)*w4
    # y=x5, W5(y)=a*y+b
    a=-2*k*(x-3)/4096
    # C=(-8,16,-9,1), sum C*i^2=-8+64-81+x*x = x*x-25
    b=(531+k*(sq(x)-25))/4096
    disc=sq(b-a)+4*a*(b+P/8)
    assert disc.l>0 and a.h<0
    vals=[(a-b+sign*disc.sqrt())/(2*a) for sign in (1,-1)]
    assert vals[0].h<vals[1].l
    ok=[]
    for y in vals:
        u=[I(1),I(2),I(3),x]
        def acts(t):
            return [c*(t-v) for v,c in zip(u,(-8,16,-9,1))]
        def W(t):return (531+k*sum(r*(t-v) for v,r in zip(u,acts(t))))/4096
        w=W(y)
        (w-a*y-b).zero()
        assert 0<w.l<=w.h<1
        z=[d*w*r for r in acts(y)]
        (P*d+z[0]).zero()
        z.append(-sum(z))
        sum(z).zero()
        (H*d*sum(v*r for v,r in zip(u+[y],z))-w*(531-4096*w)).zero()
        # Every original child has >=4 intermediate sites before this column.
        assert (y-x).l>0 or (y-x).h<0
        print(j+1,'x5',y,'u5',64+y*d,'w5',w,'ordered',y.l>x.h)
        if y.l>x.h:ok.append(y)
    if ok:
        t=ok[0]+Q(1,10)
        err=d*(P-8*(t-1)*W(t))
        assert err.l*err.h>0
        print('shift residual',err)
    if j==0:
        assert len(ok)>=1 and Q(53,10)<ok[0].l<=ok[0].h<7
        assert all(v.l>7 for v in ok[1:])
        print('chosen column reactions',*[str(v) for v in [d*W(ok[0])*r for r in acts(ok[0])]+[-d*W(ok[0])*sum(acts(ok[0]))]])
print('PASS N55 | conditional fifth layer | one local test case')
