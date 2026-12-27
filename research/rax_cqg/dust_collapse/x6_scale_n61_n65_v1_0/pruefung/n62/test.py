# SPDX-License-Identifier: Apache-2.0
"""N62. Integer intervals. Decimal is used only to propose brackets."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import product
from collections import Counter

getcontext().prec = 300
S = 10**250

class Box:
    def __init__(self, l, h):
        self.l, self.h = l, h
        assert l <= h
    def __add__(self, t):
        t = bound(t)
        return Box(self.l+t.l, self.h+t.h)
    __radd__ = __add__
    def __neg__(self):
        return Box(-self.h, -self.l)
    def __sub__(self, t):
        return self + (-t)
    def __rsub__(self, t):
        return (-self) + t
    def __mul__(self, t):
        if isinstance(t, int):
            return Box(*sorted((self.l*t, self.h*t)))
        t = bound(t)
        a = [x*y for x in (self.l, self.h) for y in (t.l, t.h)]
        return Box(min(a)//S, -((-max(a))//S))
    __rmul__ = __mul__
    def zero(self):
        assert self.l <= 0 <= self.h and self.h-self.l < 10**230
    def mid(self):
        return D(self.l+self.h)/(2*S)


def bound(x):
    if isinstance(x, Box):
        return x
    x = F(x)*S
    return Box(x//1, -((-x)//1))

d = F(144,35)
K = bound(F(19,3528)*d*d)
C = (1,-9,16,-8)
# Indices -1..-5: arms with 1 child then 2 children at all coupled depths.
# Index -6: one of five identical children, multiplicity 5.
past = {-6: bound(0), -1: bound(-8/d), -2: bound(-16/d), -3: bound(-32/d),
        -4: bound(-8/d), -5: bound(-16/d)}


def incoming(t):
    n = len(t)
    for i,v in enumerate(t[::-1][:4]):
        yield n-1-i, v, C[i], 1
    if n < 4:
        yield -6, past[-6], C[n], 5
        for key, lag, m in [(-1,1,2),(-2,2,2),(-3,3,2),(-4,2,4),(-5,3,4)]:
            if lag+n < 4:
                yield key, past[key], C[lag+n], m


def weight(t, x):
    return (531 + K*sum(m*c*(x-v)*(x-v) for _,v,c,m in incoming(t)))*F(1,4096)


def add(t, p, x):
    w = weight(t,x)
    q = p.copy()
    n = len(t)
    q[n] = bound(0)
    moment = bound(0)
    for j,v,c,m in incoming(t):
        r = c*w*(x-v)
        q[j] = q.get(j, bound(0)) + r
        q[n] -= m*r
        moment += m*(v-x)*r
    # Changes to old arms, children, tail and the new event.
    dz = [(q[j]-p.get(j,0),v,m) for j,v,c,m in incoming(t)] + [(q[n],x,1)]
    sum(m*dp for dp,v,m in dz).zero()
    (sum(m*v*dp for dp,v,m in dz)-moment).zero()
    if n == 0:
        q[0].zero()
    if n >= 3:
        q[-6].zero()
        for j in range(n-3):
            q[j].zero()
    return t+[x],q


def one(i,j):
    t,p = [],{}
    for x in (1, 1+F(i,4), 1+F(i+j,4)):
        x = bound(x)
        assert 0 < weight(t,x).l <= weight(t,x).h < S
        t,p = add(t,p,x)
    counts, reasons = [], Counter()

    def visit(t,p):
        n = len(t)
        if n == 8:
            print('witness',i,j,'x',*(f'{v.mid():.10f}' for v in t))
            print('w',*(f'{weight(t[:k],v).mid():.10f}' for k,v in enumerate(t)))
            print('delta_p',*(f'{p[k].mid():.10f}' for k in [-1,-2,-3,-4,-5,-6,*range(n)]))
        if n == 24:
            return
        if len(counts) == n-3:
            counts.append(0)
        if n == 3:
            # 4096 times child reaction after release
            def f(x):
                return 4096*(p[-6]-8*x*weight(t,x))
            a = 256*K
            b = 16*K*sum(c*m*v for _,v,c,m in incoming(t))
            c = -8*4096*weight(t,bound(0))
            e = p[-6]*4096
            assert a.l > 0 and c.h < 0 and e.l > 0
            dis = 18*a*b*c*e-4*b*b*b*e+b*b*c*c-4*a*c*c*c-27*a*a*e*e
            assert dis.l*dis.h > 0
            assert f(bound(-100)).h < 0
            reasons['negative'] += 1
            if dis.h < 0:
                reasons['cubic_complex_pair'] += 1
                return  # the sole real root is negative
            A,B,L,E = [z.mid() for z in (a,b,c,e)]
            m = ((B*B-3*A*L).sqrt()-B)/(3*A)
            def g(x):
                return ((A*x+B)*x+L)*x+E
            roots = []
            for l,h in [(D(0),m),(m,D(100))]:
                assert g(l)*g(h)<0
                sign = g(l)>0
                for _ in range(920):
                    x = (l+h)/2
                    if (g(x)>0) == sign:
                        l = x
                    else:
                        h = x
                roots.append(x)
            prev = 0
        else:
            v = t[-4]
            def f(x):
                return p[n-4]-8*(x-v)*weight(t,x)
            a = -2*K*sum(c*z for _,z,c,_ in incoming(t))*F(1,4096)
            b = weight(t,v)
            dis = b*b+a*p[n-4]*F(1,2)
            assert a.h*a.l > 0 and dis.l*dis.h > 0
            if dis.h < 0:
                reasons['quadratic_complex_pair'] += 1
                return
            roots = sorted(v.mid()+(-b.mid()+s*dis.mid().sqrt())/(2*a.mid()) for s in (-1,1))
            prev = None
        for r in roots:
            mid = int(r*S)
            e = 10**(10+10*(n-3))
            x = Box(mid-e,mid+e)
            assert prev is None or x.l > prev
            prev = x.h
            fl,fh = f(Box(x.l,x.l)),f(Box(x.h,x.h))
            assert (fl.h<0<fh.l) or (fh.h<0<fl.l), (n,r,fl.mid(),fh.mid(), fl.h-fl.l)
            w = weight(t,x)
            if x.h < t[-1].l:
                reasons['early'] += 1
            elif w.h < 0 or w.l > S:
                reasons['weight'] += 1
            else:
                assert x.l > t[-1].h and 0 < w.l <= w.h < S
                counts[n-3] += 1
                visit(*add(t,p,x))
    visit(t,p)
    return counts,reasons


ends, rejected = Counter(),Counter()
for i,j in product(range(1,9), repeat=2):
    a,r = one(i,j)
    if i == j == 4:
        assert a == [2,3,1,2,0]
    print(i,j, '|', *a)
    rejected.update(r)
    ends[len(a)+3 if a[-1] else len(a)+2] += 1
print('last populated layer (cap 24)', sorted(ends.items()))
print('excluded', sorted(rejected.items()))
print('PASS N62 | 64 local gap pairs | rational brackets')
