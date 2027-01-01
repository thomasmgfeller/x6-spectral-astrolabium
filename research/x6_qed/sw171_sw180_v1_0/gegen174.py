"""SW174: direct integration of the net current. Python stdlib, deterministic."""
from fractions import Fraction as Q
from math import fsum
import json

# (name, peak voltage, half support [ps], cubic polynomial or triangle)
PROFILES = [
    ('SW155', Q(3, 4), Q(3, 32), False),
    ('SW155_short', Q(3, 4), Q(3, 2000000), False),
    ('smooth155', Q(3, 4), Q(1, 10), True),
    ('small', Q(13, 25), Q(3, 50), False),
    ('smooth', Q(13, 25), Q(3, 50), True),
    ('narrow', Q(13, 25), Q(1, 1000000), True),
]
NOISE, TRIP = Q(1, 200), Q(1, 10)
N = 1024


def left_integral(x, smooth):
    """Exact primitive of the normalized pulse, anchored at x = -1."""
    x = min(Q(1), max(-Q(1), x))
    if smooth:
        return Q(16, 35) + x - x**3 + Q(3, 5)*x**5 - x**7/7
    return Q(1, 2) + x - x*abs(x)/2


def quadrature(H, d, smooth, a, shift):
    """Direct midpoint quadrature in x = s/d of h(d*x)*dp/dx."""
    def current(x):
        if smooth:
            return -6*H*x*(1-x*x)**2
        return H if x < 0 else -H

    def integrate(c):
        cuts = sorted({min(1., max(-1., u/d)) for u in (c-a, c, c+a)} | {-1., 0., 1.})
        parts = []
        for lo, hi in zip(cuts, cuts[1:]):
            step = (hi-lo)/N
            grid = (lo+(i+.5)*step for i in range(N))
            parts.append(step*fsum(current(x)*max(0., 1-abs(d*x-c)/a) for x in grid))
        return fsum(parts)

    return (integrate(shift-a), integrate(shift+a))


def check(name, H, d, smooth):
    def exact(a, shift):
        assert d+abs(shift) < a
        return (H*d*left_integral(shift/d, smooth)/a,
                -H*d*left_integral(-shift/d, smooth)/a)

    nominal = exact(Q(1, 4), 0)
    lower = exact(Q(26, 100), 0)[0]
    upper = exact(Q(24, 100), Q(2, 100))[0]
    # At the plateau the ignored term has magnitude below 2*2**(-500).
    eps = Q(2, 2**500)
    assert nominal[0] == -nominal[1]
    if lower-NOISE-eps > TRIP:
        label = 'always_veto'
    elif upper+NOISE+eps < TRIP:
        label = 'always_quiet'
    else:
        assert lower-NOISE+eps < TRIP < upper+NOISE-eps
        label = 'both_possible'
    rows = []
    deviation = 0.
    for i in range(240, 261, 5):
        a = Q(i, 1000)
        for j in range(-20, 21, 5):
            shift = Q(j, 1000)
            ideal = exact(a, shift)
            grid = quadrature(float(H), float(d), smooth, float(a), float(shift))
            deviation = max(deviation, *(abs(float(z)-x) for z, x in zip(ideal, grid)))
            for sign in (-1, 1):
                for n1 in (-NOISE, 0, NOISE):
                    for n2 in (-NOISE, 0, NOISE):
                        values = sign*ideal[0]+n1, sign*ideal[1]+n2
                        rows.append(max(map(abs, values)) >= TRIP)
    assert deviation < 1e-6
    assert all(rows) == (label == 'always_veto')
    assert not any(rows) if label == 'always_quiet' else any(rows)
    return dict(name=name, nominal_23=list(map(str, nominal)),
                nominal_26=[str(-z) for z in nominal],
                max_abs_interval_no_noise=[str(lower), str(upper)],
                envelope=label, grid_count=len(rows), grid_trip_plateau=sum(rows))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    cases = [check(*args) for args in PROFILES]
    assert [r['envelope'] for r in cases] == [
        'always_veto', 'always_quiet', 'always_veto',
        'both_possible', 'both_possible', 'always_quiet']
    print(json.dumps(dict(subintervals_per_piece=N, quadrature_error_below='1e-6',
                          profiles=cases), sort_keys=True, indent=2))
