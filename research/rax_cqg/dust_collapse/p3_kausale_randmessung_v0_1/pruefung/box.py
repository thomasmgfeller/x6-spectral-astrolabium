# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q
class Box:
    """Abgeschlossene Intervalle. Alle Endpunkte sind exakte Brüche."""
    __slots__=('l','h')
    def __init__(self,l,h=None):
        self.l=Q(l)
        self.h=Q(l if h is None else h)
        assert self.l<=self.h
    def __neg__(self):return Box(-self.h,-self.l)
    def __add__(self,y):
        b=asbox(y)
        return Box(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        b=asbox(y)
        s=(self.l*b.l,self.l*b.h,self.h*b.l,self.h*b.h)
        return Box(min(s),max(s))
    __rmul__=__mul__
    def inv(self):
        if self.l<=0<=self.h:raise ZeroDivisionError('Nennerintervall trifft 0')
        return Box(1/self.h,1/self.l)
    def __truediv__(self,y):return self*asbox(y).inv()
    def __rtruediv__(self,y):return y*self.inv()
    def upper(self):return max(abs(self.l),abs(self.h))
    def covers(self,q):return self.l<=q<=self.h
def asbox(x):return x if isinstance(x,Box) else Box(x)
def around(x,r):return Box(x-r,x+r)
