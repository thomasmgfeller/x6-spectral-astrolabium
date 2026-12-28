# SPDX-License-Identifier: Apache-2.0
"""N179, N184, N187. Rational interval certificates. Run python -IBS test.py."""
from fractions import Fraction as Q
if not __debug__:
    raise SystemExit("Ohne -O starten.")

class I:
    def __init__(self, a, b=None):
        self.lo = Q(a)
        self.hi = self.lo if b is None else Q(b)
        assert self.lo <= self.hi

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __add__(self, other):
        p = interval(other)
        return I(self.lo+p.lo, self.hi+p.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        p = interval(other)
        ends = [a*b for a in (self.lo, self.hi) for b in (p.lo, p.hi)]
        return I(min(ends), max(ends))

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n == 2
        return self*self

def interval(q):
    return q if isinstance(q, I) else I(q)

def check(name, value, low, high):
    p = interval(value)
    assert Q(low) < p.lo <= p.hi < Q(high), (name, p.lo, p.hi)
    print(low, '<', name, '<', high)

def root(name, fun, a, b, direction):
    p = I(a,b)
    assert (direction*fun(p.lo)).hi < 0 < (direction*fun(p.hi)).lo
    print(a, '<', name, '<', b)
    return p

def weight(name, value):
    assert 0 < value.lo <= value.hi < Q(4096*137,1062), name

matrix = '00020/02002/00600/20020/02000'.split('/')
arms = [(5-i,5-j) for i,row in enumerate(matrix)
        for j,m in enumerate(row) for _ in range(int(m))]
assert len(arms)==18 and arms.count((3,3))==6
x,t = Q(1,64),Q(1,4)
U,V = Q(45,2),Q(37,2)-12*x-x*x
def W(r):
    return Q(201,2)+x*x+(64-2*x)*r+8*r*r

y = root('y',lambda r: interval(2*U+x*V-9*r*W(r)),
         '0.048557575805280','0.048557575805281', -1)
assert x < y.lo < y.hi < t
for p in (I(U), I(V), W(y)):
    weight('e,f,g',p)
F0 = V*(6+x)+W(y)*(y-x)
G0 = -W(y)*(32-x+8*y)
H = Q(137,2)+2*((t-y)**2-9*(t-x)**2+16*t*t)
weight('h',H)
E = 16*t*H
F = F0-9*(t-x)*H
G = G0+(t-y)*H
for name, val, lo, hi in [
    ('H',H,'69.592388569','69.592388570'),
    ('E',E,'278.369554277','278.369554278'),
    ('F0',F0,113,114),('G0',G0,-3355,-3354),
    ('F',F,-34,-33),('G',G,-3341,-3340),
    ('D0',2*F0+G0,-3128,-3127),('Dh',3*E+2*F+G,-2573,-2571)]:
    check(name,val,lo,hi)

def K(v):
    return Q(137,2)+(v-t)**2+2*(-9*(v-y)**2+16*(v-x)**2-8*v*v)

for label,a,b,sign in [('kurz','0.508751616163','0.508751616164',1),
                       ('lang','8.140829698582','8.140829698583',-1)]:
    print(label)
    v = root('v',lambda r:r*K(r)-2*t*H,a,b,sign)
    assert v.lo>t
    weight('k',K(v))
    Fk = F+16*(v-x)*K(v)
    Gk = G-9*(v-y)*K(v)
    if sign<0:
        check('K',K(v),'4.27428','4.27429')
        check('Fk',Fk,522,523)
        check('Gk',Gk,-3652,-3651)
        continue
    check('K',K(v),'68.39525','68.39526')
    check('Fk',Fk,506,507)
    check('Gk',Gk,-3624,-3623)
    def L(w):
        return Q(137,2)+(w-v)**2-9*(w-t)**2+2*(16*(w-y)**2-8*(w-x)**2)
    w = root('w',lambda r:8*(r-x)*L(r)-Fk,
             '0.8603102102','0.8603102104',1)
    assert w.lo>v.hi
    weight('l',L(w))
    check('L',L(w),'74.94155','74.94156')
    check('Gl',Gk+16*(w-y)*L(w),-2651,-2650)

# d = Anzahl Zwischenorte über h. Linearer Ausdruck in u >= t.
c = (1,-9,16,-8,0,0,0,0)
for d in range(4):
    slope = 3*c[d+3]+2*c[d+2]+c[d+1]
    at_t = 3*c[d+3]*t+2*c[d+2]*(t-x)+c[d+1]*(t-y)
    assert slope <= 0
    assert at_t.hi < 0 if d < 3 else at_t.lo==at_t.hi==0
    print('d',d,'Steigung',slope,'bei t', '< 0' if d<3 else '= 0')

# Vorzeichenwechsel bei einem frei gewählten zweiten Abstand
v_alt = Q(3,4)
weight('k_alt',K(v_alt))
Ek_alt = E-8*v_alt*K(v_alt)
check('Ek_alt',Ek_alt,-131,-130)
# Bezug auf konstante Haltezeiten, T_v/T_h = E/(-Ek_alt)
assert 2 * (-Ek_alt.lo) < E.lo <= E.hi < Q(11,5) * (-Ek_alt.hi)
print('2 < Tv/Th < 2.2')
