# SPDX-License-Identifier: Apache-2.0
"""Exact FLRW comparison, rational sample and finite-bin tests. No data fit."""
from fractions import Fraction as Q
from itertools import product
from math import comb

assert __debug__
one, mid, end = Q(1), Q(3, 2), Q(2)
# u=t^(1/3), a=u^k. The receiver lies at t=8.
def eta(k, u):
    return Q(3, 3-k) * (u**(3-k)-1)

def radius(k, u):
    return eta(k, end)-eta(k, u)

def vol(k, j, l, h):
    # j = power of proper-time rate. Integrate r dt, then r chi^3 dt
    # omitting constant factors. No numerical quadrature.
    b = 3-k
    def integral(p,upper=False):
        if p == -1:
            # log(h/l) from 2*atanh(z), stop before degree 9.
            z=(h-l)/(h+l)
            assert 0 < z < 1
            low=2*sum(z**i/i for i in (1,3,5,7))
            return low+(2*z**9/(9*(1-z*z)) if upper else 0)
        assert p >= 0
        return (h**(p+1)-l**(p+1))/(p+1)
    events = 3*integral(3*j+2)
    def cone(upper):
        total=Q(0)
        for i in range(4):
            w=3*Q(3,b)**3*(-1)**i*comb(3,i)*end**(b*(3-i))
            total += w*integral(3*j+2+b*i, upper == (w>0))
        return total
    lo,hi=cone(False),cone(True)
    assert events == (h**(3*(j+1))-l**(3*(j+1)))/(j+1)
    assert radius(k,h)**3 < lo/events <= hi/events < radius(k,l)**3
    return events,lo,hi

def order(ts, points):
    return {(i,j) for i,(t,x) in enumerate(zip(ts,points))
            for j,(s,y) in enumerate(zip(ts,points))
            if t < s and sum((a-b)**2 for a,b in zip(x,y)) <= (s-t)**2}

# Past cones of a fixed receiver. Comoving cube side 16.
# Test several exact clock slices and compare the complete induced orders.
grid = list(product([one, Q(5,4), mid, Q(7,4), end],
                    list(product([-1,0,1],repeat=3))))
xs = [x for _,x in grid]
stat = order([u**3 for u,x in grid], xs)
eps = Q(1,128)
for k,expected in [(0,one),(2,Q(37,28)),(6,Q(27,8))]:
    p = Q(k,3)
    # Independently using the effective scale a from C'=-t^(-p),
    # C''=p t^(-p-1), C'''=-p(p+1)t^(-p-2).
    for u,x in grid:
        t = u**3
        D1 = -u**(-k)
        D2 = p*u**(-k-3)
        D3 = -p*(p+1)*u**(-k-6)
        assert -D2/D1 == p/t
        if k:
            assert D3*D1/D2**2-2 == {2:Q(1,2),6:Q(-1,2)}[k]
        else:
            assert D2 == D3 == 0
        assert 0 <= radius(k,u) < 8
        # Unit FLRW density becomes a^4 per d-eta in the flat reference.
        assert u**(4*k)*(3*u**(2-k)) == 3*u**(2+3*k)
        for j in (2,6):
            rho = u**(3*j-3*k)
            assert rho*u**(3*k) == t**j
    conformal = order([eta(k,u) for u,x in grid],xs)
    # Integrate null reach between pairs in proper time, separating cases.
    def reach(u,v):
        return {0:v**3-u**3, 2:3*(v-u), 6:1/u**3-1/v**3}[k]
    direct = {(i,j) for i,(u,x) in enumerate(grid) for j,(v,y) in enumerate(grid)
              if u < v and sum((a-b)**2 for a,b in zip(x,y)) <= reach(u,v)**2}
    assert direct == conformal
    assert direct <= stat and (direct == stat) == (k == 0)
    g = radius(k,one)/radius(k,mid)*Q(37,56)
    assert g == expected
    print('k',k,'events',len(grid),'relations',len(direct),
          'changed vs equal proper time in flat space',len(stat-direct),'G',g)
    for j in (2,6):
        ea,ca,da=vol(k,j,one,one+eps)
        eb,cb,db=vol(k,j,mid,mid+eps)
        lower=(ca/ea)/(db/eb)*Q(37,56)**3
        upper=(da/ea)/(cb/eb)*Q(37,56)**3
        lo,hi={0:(Q(9,10),Q(11,10)), 2:(Q(6,5),Q(7,5)),
               6:(Q(3),Q(4))}[k]
        left=(radius(k,one+eps)/radius(k,mid)*Q(37,56))**3
        right=(radius(k,one)/radius(k,mid+eps)*Q(37,56))**3
        assert lo**3 < left < lower <= upper < right < hi**3
        print('  r=t^%d finite G^3 x 10^6 between'%j, (lower*10**6)//1, (upper*10**6)//1+1)
# Fixed cube versus expanding light-cone section in Minkowski.
# Counts in the latter measured in units pi*rho/3 and unit start time 0.
assert [n**4-(n-1)**4 for n in range(1,5)] == [1,15,65,175]
assert [16**3*(n-(n-1)) for n in range(1,5)] == [4096]*4
print('PASS N84-N85 | conformal and proper-time controls | external geometry only')
