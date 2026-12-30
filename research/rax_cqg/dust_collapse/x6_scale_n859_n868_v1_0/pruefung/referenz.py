# SPDX-License-Identifier: Apache-2.0
"""N862. Constant-Z reference for the W increment, independent of the input."""
from fractions import Fraction as Q
import json

gap_u = Q(2,100)
gap_z = Q(5,100)
m = Q(137,2) + 3*gap_u**2 - 8*gap_z**2
f = 3*gap_u - 8*gap_z
r0, r1, r2, r3 = -m*f, 5*m-2*f*f, 15*f, Q(-25)


def reference(lam):
    """Fourth-order reference polynomial, evaluated at a rational time."""
    if isinstance(lam, float):
        raise TypeError("Use exact rational time")
    lam = Q(lam)
    return r0*lam**2/2 + r0*r1*lam**4/24


def run():
    if not __debug__:
        raise SystemExit('Run without -O')
    end, radius = Q(1,100), Q(1,800)
    a, b, c = 24, 343, 6
    assert abs(r2)+abs(r3)*radius < c
    assert abs(r1)+c*radius < b
    assert abs(r0)+b*radius < a
    assert a*end**2/2 < radius
    # Integral bounds from zero start:
    # |x| <= a t²/2 and |x-r0 t²/2| <= a b t⁴/24.
    trunc = (abs(r1)*a*b/24+Q(c*a*a,4))*end**6/30
    assert trunc < Q('4e-9')
    skew = Q('3e-7')
    max_t = end+skew
    speed = abs(r0)*max_t + abs(r0*r1)*max_t**3/6
    assert speed < Q(1,4)
    arithmetic = Q('1e-8')
    reference_budget = Q('4e-9')+Q(1,4)*skew+arithmetic
    w_budget = Q('1e-7')
    assert reference_budget+w_budget <= Q('2e-7')
    return dict(force_coefficients=list(map(str,(r0,r1,r2,r3))),
                polynomial_coefficients=list(map(str,(r0/2,r0*r1/24))),
                at_window_edges=[str(reference(t)) for t in (Q(1,200), end)],
                truncation_upper=str(trunc),time_error_limit=str(skew),
                computation_error_limit=str(arithmetic),
                reference_error_limit=str(reference_budget),
                clock_increment_error_limit=str(w_budget),
                total_error_limit=str(reference_budget+w_budget))


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
