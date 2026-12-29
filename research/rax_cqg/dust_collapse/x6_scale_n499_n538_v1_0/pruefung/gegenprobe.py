# SPDX-License-Identifier: Apache-2.0
"""N509–N518. Separate rational interval check of the two new columns."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import json

if not __debug__:
    raise SystemExit("Please remove -O and -OO")

class Box:
    def __init__(self, x, y=None):
        self.lo = Q(x)
        self.hi = Q(y) if y is not None else self.lo
        assert self.lo <= self.hi
    def __neg__(self):
        return Box(-self.hi, -self.lo)
    def __add__(self, other):
        z = box(other)
        return Box(self.lo+z.lo, self.hi+z.hi)
    __radd__ = __add__
    def __sub__(self, other):
        return self + (-other)
    def __rsub__(self, other):
        return -self + other
    def __mul__(self, other):
        z = box(other)
        ends = [u*v for u, v in product((self.lo, self.hi), (z.lo, z.hi))]
        return Box(min(ends), max(ends))
    __rmul__ = __mul__
    def __pow__(self, k):
        assert k == 2
        return self*self
    def inside(self, a, b):
        return a < self.lo <= self.hi < b
    def covers_zero(self):
        return self.lo <= 0 <= self.hi
    def export(self):
        # Enclose at 10^-18 by directed rounding.
        S = 10**18
        return [str(Q((self.lo*S)//1, S)), str(Q(-((-self.hi*S)//1), S))]

def box(a):
    return a if isinstance(a, Box) else Box(a)

A = Q(137, 2)
L = Q(280576, 531)
q, r = Q('1.7'), Q('2.5')
lm, vm = Q('1.65467793842674027029298210556638'), Q('1.13025358156932349256429537023698')
ell = Box(lm-Q('4e-23'), lm+Q('4e-23'))
v = Box(vm-Q('1e-23'), vm+Q('1e-23'))

def reduce_pair(n, j, e, d, l, k):
    s = (r-9*q+32*l-16*k)*Q(1,8)
    x = s+d
    a = 1-9*n+8*j
    y = s+(n*(9*(s-r)+16*(q-l))+d-9*e)*Q(1,a)
    def B(t):
        return (t-r)**2-9*(t-q)**2+32*(t-l)**2-16*(t-k)**2
    c = -9*(y-r)**2+16*(y-q)**2-16*(y-l)**2
    mx = A+n*B(x)-2*e*(x-r)+e**2
    my = A+(y-x)**2+n*c+j*B(y)+18*e*(y-r)-9*e**2
    F = (8*n*d-e)*mx-my*(y-x)
    return F, x, y, mx, my

def solve(n, j, e):
    # Midpoints generate proposals only. Check both bracket ends for the
    # entire uncertain input box before accepting a certificate.
    a, b = Q(0), Q(1,20)
    for _ in range(56):
        d = (a+b)/2
        if reduce_pair(n,j,e,d,lm,vm)[0] < 0:
            a = d
        else:
            b = d
    a -= Q('1e-16')
    b += Q('1e-16')
    assert reduce_pair(n,j,e,a,ell,v)[0].hi < 0
    assert reduce_pair(n,j,e,b,ell,v)[0].lo > 0
    d = Box(a,b)
    F,x,y,mx,my = reduce_pair(n,j,e,d,ell,v)
    assert F.covers_zero() and r+abs(e)<x.lo and x.hi<y.lo
    assert mx.inside(0,L) and my.inside(0,L) and 1-9*n+8*j > 1
    return dict(d=d, x=x, y=y, mX=mx, mY=my)

def columns(sender, coupled, j, E, point):
    # Direct reachability sets, without the reduction or the stem kernel.
    past, t = {}, {}
    def add(key, time, parents=()):
        past[key] = set(parents).union(*(past[p] for p in parents))
        t[key] = box(time)
        assert all(t[p].hi < t[key].lo for p in parents)
        return key
    for i in range(6):
        ll = [add(('l',i,h), ell, [add(('k',i,h),v)]) for h in range(2)]
        add(i, r+(Q(E,1000) if i==sender else 0), [add(('q',i),q,ll)])
    add('X', point['x'], [0,1] if coupled else [1-sender])
    add('Y', point['y'], ['X',*range(2,2+j)])
    m, reaction = {}, {k:Box(0) for k in t}
    for z in ('X','Y'):
        m[z] = Box(A)
        weights = {}
        for u in past[z]:
            depth = sum(u in past[h] for h in past[z])
            weights[u] = (1,-9,16,-8)[depth] if depth<4 else 0
            m[z] += weights[u]*(t[z]-t[u])**2
        assert m[z].inside(0,L)
        for u, w in weights.items():
            flow = w*(t[z]-t[u])*m[z]
            reaction[z] -= flow
            reaction[u] += flow
    assert sum(reaction.values()).covers_zero()
    return m, reaction

def main():
    assert (r-9*q+32*ell-16*v).lo > 8*r
    count = Counter()
    for parents in product((0,1,2),repeat=6):  # unused, X, extra Y
        n, j = parents.count(1), parents.count(2)
        if not (1 in parents[::2] and 1 in parents[1::2] and n<=5):
            continue
        count['excluded' if 1-9*n+8*j <= 0 else str((n,j))] += 1
    assert count == {'excluded':315,'(2, 3)':36,'(2, 4)':9}
    roots, tests = {}, []
    for j in (3,4):
        for n in (1,2):
            for E in ((-1,0,1) if n==2 else (0,)):
                roots[f'{n},{j},{E}'] = solve(n,j,Q(E,1000))
            baseline = roots[f'{n},{j},0']
            for sender,E in product((0,1),(-1,0,1)):
                coupled = n==2
                e = Q(E,1000) if coupled else Q(0)
                point = roots[f'{n},{j},{E if coupled else 0}']
                held, rh = columns(sender,coupled,j,E,baseline)
                m, rr = columns(sender,coupled,j,E,point)
                assert all(rr[z].covers_zero() and (m[z]-point['m'+z]).covers_zero()
                           for z in ('X','Y'))
                assert all(rr[z].hi-rr[z].lo<Q('1e-10') for z in ('X','Y'))
                fixed = 9*e*(2*(baseline['y']-r)-e)
                assert (held['Y']-baseline['mY']-fixed).covers_zero()
                if e:
                    change = m['Y']-baseline['mY']
                    assert (change*e).lo>0 and not rh['Y'].covers_zero()
                else:
                    # For the deleted edge, sender has no path to X or Y.
                    assert all((m[z].lo,m[z].hi)==(held[z].lo,held[z].hi) for z in m)
                    change = Box(0)
                tests.append(dict(j=j,n=n,sender=sender,E=E,
                                  fixed=fixed.export(),adjusted=change.export(),
                                  held_RY=rh['Y'].export(),residual_X=rr['X'].export(),
                                  residual_Y=rr['Y'].export()))
    out = dict(count=count,tests=tests,
               roots={key:{k:v.export() for k,v in root.items()} for key,root in roots.items()})
    print(json.dumps(out, sort_keys=True, indent=2))

if __name__ == '__main__':
    main()
