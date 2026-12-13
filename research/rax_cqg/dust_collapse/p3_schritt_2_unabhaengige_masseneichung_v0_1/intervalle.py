"""Geschlossene Intervalle mit exakten rationalen Endpunkten."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


@dataclass(frozen=True)
class Intervall:
    lo: F
    hi: F

    def __post_init__(self):
        if self.lo > self.hi:
            raise ValueError("Leeres Intervall")

    def __add__(self, other):
        b = box(other)
        return Intervall(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Intervall(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-box(other))

    def __rsub__(self, other):
        return box(other) + (-self)

    def __mul__(self, other):
        b = box(other)
        x = [i*j for i in (self.lo, self.hi) for j in (b.lo, b.hi)]
        return Intervall(min(x), max(x))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = box(other)
        if b.lo <= 0 <= b.hi:
            raise ValueError("Nenner enthält null")
        return self * Intervall(1/b.hi, 1/b.lo)

    def sqrt(self):
        if self.lo < 0:
            raise ValueError("Negative Wurzel")
        def parts(t):
            n, d = isqrt(t.numerator), isqrt(t.denominator)
            if n*n == t.numerator and d*d == t.denominator:
                return F(n,d), F(n,d)
            scale = 10**30
            n = isqrt((t.numerator*scale**2)//t.denominator)
            assert F(n,scale)**2 <= t < F(n+1,scale)**2
            return F(n,scale), F(n+1,scale)
        return Intervall(parts(self.lo)[0], parts(self.hi)[1])

    def data(self):
        return [str(self.lo), str(self.hi)]


def box(value):
    if isinstance(value, Intervall):
        return value
    if isinstance(value, (list,tuple)):
        return Intervall(*map(F,value))
    return Intervall(F(value), F(value))


def band(x, target):
    lower, upper = F(49,50)*target, F(51,50)*target
    if lower <= x.lo and x.hi <= upper:
        return "PASS"
    if x.hi < lower or x.lo > upper:
        return "FAIL"
    return "HOLD"
