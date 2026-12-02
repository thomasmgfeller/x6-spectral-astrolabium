"""Dezimaleinschliessungen mit gerichteter Rundung für die optische Inversion."""
from dataclasses import dataclass
from decimal import Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING, ROUND_HALF_EVEN, getcontext
getcontext().prec=60
LOW=Context(prec=52,rounding=ROUND_FLOOR)
HIGH=Context(prec=52,rounding=ROUND_CEILING)
NEAR=Context(prec=52,rounding=ROUND_HALF_EVEN)


@dataclass(frozen=True)
class I:
    lo:D
    hi:D

    def __post_init__(self):
        if self.lo>self.hi:raise ValueError("Leeres Intervall")

    def __add__(self, other):
        b=iv(other)
        return I(LOW.add(self.lo,b.lo),HIGH.add(self.hi,b.hi))
    __radd__=__add__

    def __neg__(self):return I(self.hi.copy_negate(),self.lo.copy_negate())
    def __sub__(self,b):return self+(-iv(b))
    def __rsub__(self,b):return iv(b)+(-self)
    def __mul__(self,b):
        v=iv(b)
        pairs=[(x,y) for x in (self.lo,self.hi) for y in (v.lo,v.hi)]
        return I(min(LOW.multiply(x,y) for x,y in pairs),max(HIGH.multiply(x,y) for x,y in pairs))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=iv(b)
        if b.lo<=0<=b.hi:raise ValueError("Division durch Nullintervall")
        return self*I(LOW.divide(D(1),b.hi),HIGH.divide(D(1),b.lo))
    def __rtruediv__(self,b):return iv(b)/self
    def __pow__(self,n):
        if n not in (2,3,4):raise ValueError("Nur kleine ganzzahlige Potenzen")
        result=self
        for _ in range(n-1):result=result*self
        return result

    def _monoton(self,op):
        # Decimal sqrt/ln/exp sind korrekt gerundet. Je ein Nachbar schliesst den Realwert ein.
        return I(NEAR.next_minus(op(self.lo)),NEAR.next_plus(op(self.hi)))
    def sqrt(self):return self._monoton(NEAR.sqrt)
    def log(self):return self._monoton(NEAR.ln)
    def exp(self):return self._monoton(NEAR.exp)
    def trifft(self,b):
        b=iv(b)
        return self.lo<=b.hi and b.lo<=self.hi
    def umfasst(self,b):
        b=iv(b)
        return self.lo<=b.lo and b.hi<=self.hi
    def bericht(self,stellen=10):
        step=D(1).scaleb(-stellen)
        return [str(c.quantize(x,step)) for c,x in ((LOW,self.lo),(HIGH,self.hi))]

def iv(value):
    if isinstance(value,I):return value
    if isinstance(value,(tuple,list)):return I(D(value[0]),D(value[1]))
    t=D(value)
    return I(t,t)
