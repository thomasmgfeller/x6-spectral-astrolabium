# SPDX-License-Identifier: Apache-2.0
"""N872. Rational, sixth-degree reference for free output clocks, Z fixed."""
from fractions import Fraction as Q
import json


def product(a, b):
    out = [Q(0)] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def rhs(y, u):
    # y,u are the increments. Polynomials are in lam**2.
    h = [x-r for x, r in zip(y, u)]
    g = y.copy()
    h[0] += Q(2, 100)
    g[0] += Q(5, 100)
    m = [3*a-8*b for a, b in zip(product(h, h), product(g, g))]
    m[0] += Q(137, 2)
    return product(m, [8*b-3*a for a, b in zip(h, g)]), product(m, h)


def polynomial():
    y, u = [Q(0)], [Q(0)]
    for i in range(1, 4):
        a, b = rhs(y, u)
        d = (2*i)*(2*i-1)
        y.append(a[i-1]/d)
        u.append(b[i-1]/d)
    return y, u


def reference(lam):
    if isinstance(lam, float):
        raise TypeError("Use exact rational time")
    t = Q(lam)
    return sum(c*t**(2*i) for i, c in enumerate(polynomial()[0]))


def run():
    if not __debug__:
        raise SystemExit("Run without -O")
    end, radius = Q(1, 100), Q(1, 500)
    h, g = Q(2, 100)+2*radius, Q(5, 100)+radius
    assert 3*h+8*g < Q(1, 2) and h < Q(1, 2)
    assert Q(137, 2)+3*h*h+8*g*g < 69
    assert 69*Q(1, 2)*end**2/2 < radius
    # Norms of gradients of m, RHS_y, RHS_u in l1 on the box.
    assert 2*Q(1, 2)+6*h < 2
    L = 553
    assert 2*Q(1, 2)+69*8 <= L and 2*h+69*2 <= L
    y, u = polynomial()
    defects = []
    for a, p in zip(rhs(y, u), (y, u)):
        assert sum(abs(x)*end**(2*i) for i, x in enumerate(p)) < radius
        for i in range(1, 4):
            a[i-1] -= (2*i)*(2*i-1)*p[i]
        assert a[:3] == [0, 0, 0]
        defects.append(sum(abs(x)*end**(2*i+2)/((2*i+2)*(2*i+1))
                           for i, x in enumerate(a)))
    factor = L*end**2/2
    assert factor < 1
    trunc = max(defects)/(1-factor)
    assert trunc < Q("1e-11")
    skew, arithmetic, measurement = Q("3e-7"), Q("1e-8"), Q("1e-7")
    t = end + skew
    speed = sum(2*i*abs(y[i])*t**(2*i-1) for i in range(1, 4))
    assert speed < Q(1, 4)
    ref = Q("1e-11")+skew/4+arithmetic
    assert ref+measurement <= Q("2e-7")
    return dict(W_coefficients=list(map(str, y)), U_coefficients=list(map(str, u)),
                at_window_edges=[str(reference(t)) for t in (Q(1,200), end)],
                integrated_defects=list(map(str, defects)), contraction=str(factor),
                truncation_upper=str(trunc), polynomial_speed_upper=str(speed),
                time_error_limit=str(skew), computation_error_limit=str(arithmetic),
                reference_error_limit=str(ref), clock_increment_error_limit=str(measurement),
                total_error_limit=str(ref+measurement))


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
