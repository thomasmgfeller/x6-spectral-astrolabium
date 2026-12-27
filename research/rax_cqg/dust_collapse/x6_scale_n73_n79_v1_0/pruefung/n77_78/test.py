"""Gabel und ideale Entfernungsverhältnisse. Nur rationale Kontrollrechnungen."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial

assert __debug__
e_lo = sum(F(1, factorial(k)) for k in range(5))
e_hi = e_lo + F(1, factorial(5)) / (1-F(1,6))
assert F(5,2) < e_lo < e_hi < 3
assert 1 - 1/e_lo > F(1,4) and 1/e_lo < F(1,2)
assert 1 - 1/e_lo**2 > F(9,20)
assert 1/e_hi - 1/e_lo**2 > F(1,5) > 1/e_lo**2
assert 1/e_lo < F(7,10)

# Zeiten in der N69-Eichung, Ortskomponente in Einheiten c/H0.
N = 16
stem = [(x,0) for x in (-F(17,4),-3,-2,-1,0)]
arms = [(x,y) for x in range(1,N+1) for y in (F(-1,4),F(1,4))]
points = stem+arms
Y = (2,F(9,20))

def relation(p,q,d):
    x,a = p
    y,b = q
    if x >= y:
        return False
    distance2 = sum(t*t for t in (a-b,)+(0,)*(d-1))
    if a == b:
        return True
    # Vom Stamm aus genügt das Teilintervall ab x=0.
    x = max(x,0)
    lo = 1/e_hi**x - 1/e_lo**y
    hi = 1/e_lo**x - 1/e_hi**y
    if lo > 0 and lo**2 >= distance2:
        return True
    assert hi**2 < distance2
    return False

for d in range(1,5):
    events = points+[Y]
    R = {(p,q) for p in events for q in events if relation(p,q,d)}
    assert {p for p,q in R if q==Y} == set(stem+[(1,F(1,4))])
    assert not any(p==Y for p,q in R)
    R = {(p,q) for p,q in R if q!=Y}
    assert R == {(p,q) for p in points for q in points
                 if p[0]<q[0] and (p[1]==0 or p[1]==q[1])}
    tested = 0
    for p,q in R:
        inside = [u for u in points if (p,u) in R and (u,q) in R]
        if len(inside)>=2:
            pairs = sum((u,v) in R or (v,u) in R for u,v in combinations(inside,2))
            assert 2*pairs == len(inside)*(len(inside)-1)
            tested += 1
    print('N77 d',d,'events',len(points),'relations',len(R),'intervals',tested,'ratio 1')

# x_1(1) = 3 ln(2) - 10/3. Integral-Obergrenze aus Trapezregel
# für 1/t auf [1,2] wegen strikter Konvexität.
assert 3*F(3,4)-F(10,3) < -1
assert 1/e_lo**3 < F(8,125) < F(1,8)

a,b = F(1,4), F(1,2)
def Q(h):
    return ((1+a)*h(a)/((1+b)*h(b)))**2
assert Q(lambda z:1)==F(25,36)
assert Q(lambda z:1/(1-z))==F(25,81)
print('N70 Q 25/36 25/81')
def ratios(k):
    def h(z):
        return 1+4*k*z**3
    def dm(z):
        # Simpson ist für die kubische Funktion h exakt.
        val = z*(h(0)+4*h(z/2)+h(z))/6
        assert val == z+k*z**4
        return val
    return Q(h), ((1+b)*dm(b))/((1+a)*dm(a))
assert ratios(0)==(F(25,36),F(12,5))
assert ratios(1)==(F(85,144)**2,F(864,325))
assert (ratios(1)[1]-ratios(0)[1])/2==F(42,325)
for k in [F(i,32) for i in range(33)]:
    q,r = ratios(k)
    assert F(85,144)**2 <= q <= F(25,36)
    assert F(12,5)<=r<=F(864,325)
print('N78 V(-1)/V(0) < 8/125 vs > 1/8')
for k in (0,1):
    print('N78 lambda',k,'Q and DL ratio',*ratios(k))
def third_h(z):
    return 1-z**3*(4+z)/(2*(1+z)**4)
def third_dm(z):
    return z-z**4/(2*(1+z)**3)
for i in range(1,101):
    z=F(i,10)
    assert F(1,2)<third_h(z)<third_h(z-F(1,10))<=1
    assert third_h(z)==1-2*z**3/(1+z)**3+F(3,2)*z**4/(1+z)**4
third_ratio = ((1+b)*third_dm(b))/((1+a)*third_dm(a))
assert third_ratio == F(5300,2241) < F(12,5)
print('N78 nonincreasing H(t) control DL ratio',third_ratio)
print('PASS N77-N78 | kinematic controls only | no data fit')
