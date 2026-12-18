# SPDX-License-Identifier: Apache-2.0
"""Rationale Intervallgrenzen. sqrt wird ganzzahlig eingeschlossen."""
from fractions import Fraction as Q
from math import isqrt

def iv(x):return x if isinstance(x,I) else I(x)
class I:
    __slots__=('l','h')
    def __init__(self,x,y=None):
        assert not isinstance(x,float) and not isinstance(y,float)
        self.l=Q(x);self.h=Q(x if y is None else y);assert self.l<=self.h
    def __neg__(a):return I(-a.h,-a.l)
    def __add__(a,b):
        b=iv(b);return I(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __sub__(a,b):return a+-iv(b)
    def __rsub__(a,b):return -a+iv(b)
    def __mul__(a,b):
        b=iv(b);v=[x*y for x in (a.l,a.h)for y in (b.l,b.h)]
        return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=iv(b)
        if b.l<=0<=b.h:raise ArithmeticError('Null im Nenner')
        return a*I(1/b.h,1/b.l)
    def __rtruediv__(a,b):return iv(b)/a
    def sqrt(a):
        assert a.l>0
        u=10**60
        def floor(x):return isqrt(x.numerator*u*u//x.denominator)
        return I(Q(floor(a.l),u),Q(floor(a.h)+1,u))
    def raster(a,s=10**32):return I(Q(a.l*s//1,s),Q(-(-a.h*s//1),s))
    def ints(a,s=10**18):return [a.l*s//1,-(-a.h*s//1)]
    def __repr__(a):return repr((float(a.l),float(a.h)))
def roots(row,t):
    A=sum(row.values())
    B=sum(c*t[i] for i,c in row.items())
    D=19+sum(c*t[i]*t[i]for i,c in row.items())
    if A==0:return [(D/(2*B)).raster()]
    r=(B*B-A*D).sqrt()
    # Bei kleinem A vermeidet die Produktformel die Auslöschung.
    if B.l>0:u,v=D/(B+r),(B+r)/A
    elif B.h<0:u,v=(B-r)/A,D/(B-r)
    else:u,v=(B-r)/A,(B+r)/A
    return sorted([u.raster(),v.raster()],key=lambda a:a.l)
