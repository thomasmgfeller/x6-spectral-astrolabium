"""Geschlossene rationale Intervalle. Nur Wurzeln benötigen eine äussere Rundung."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


@dataclass(frozen=True)
class I:
    lo: F
    hi: F

    def __post_init__(self):
        object.__setattr__(self, "lo", F(self.lo))
        object.__setattr__(self, "hi", F(self.hi))
        if self.lo > self.hi:
            raise ValueError("leeres Intervall")

    @staticmethod
    def of(x):
        return x if isinstance(x, I) else I(x,x)

    def __add__(self, other):
        b = I.of(other)
        return I(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi,-self.lo)

    def __sub__(self, other):
        return self + (-I.of(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        b = I.of(other)
        xs = [x*y for x in (self.lo,self.hi) for y in (b.lo,b.hi)]
        return I(min(xs),max(xs))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = I.of(other)
        if b.lo <= 0 <= b.hi:
            raise ValueError("Nenner enthält null")
        return self*I(1/b.hi,1/b.lo)

    def __rtruediv__(self, other):
        return I.of(other)/self

    def square(self):
        ends = [self.lo**2,self.hi**2]
        return I(0 if self.lo<=0<=self.hi else min(ends),max(ends))

    def sqrt(self):
        if self.lo < 0:
            raise ValueError("negative Wurzel")
        grid=2**72
        def lower(x):
            return F(isqrt(x.numerator*grid*grid//x.denominator),grid)
        high=lower(self.hi)
        return I(lower(self.lo),high if high*high==self.hi else high+F(1,grid))

    def intersect(self,b):
        return I(max(self.lo,b.lo),min(self.hi,b.hi))

    def report(self):
        grid=10**12
        return [str(F(self.lo*grid//1,grid)),str(F(-((-self.hi)*grid//1),grid))]
