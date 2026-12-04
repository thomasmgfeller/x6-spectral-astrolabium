"""Directed fixed-point intervals. Every elementary result is rounded outwards."""
from dataclasses import dataclass
from fractions import Fraction as F

GRID = 1 << 72


@dataclass(frozen=True, slots=True)
class I:
    lo: int
    hi: int

    def __post_init__(self):
        if self.lo > self.hi:
            raise ArithmeticError("Empty interval")

    def __add__(self, other):
        return I(self.lo+other.lo, self.hi+other.hi)

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        values = [a*b for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return I(min(values)//GRID, -((-max(values))//GRID))

    def scale(self, n, divisor=1):
        assert divisor>0
        a,b=sorted((n*self.lo,n*self.hi))
        return I(a//divisor, -((-b)//divisor))

    def hull(self, other):
        return I(min(self.lo,other.lo),max(self.hi,other.hi))

    def contains(self, other):
        return self.lo<=other.lo and self.hi>=other.hi

    def magnitude(self):
        return max(abs(self.lo),abs(self.hi))

    def distance(self):
        return max(0,self.lo,-self.hi)

    def record(self):
        return [str(F(self.lo,GRID)),str(F(self.hi,GRID))]


def box(left,right=None):
    left=F(left)*GRID
    right=F(right)*GRID if right is not None else left
    return I(left.numerator//left.denominator,-((-right.numerator)//right.denominator))


ZERO=box(0)
