"""SW144: rational checks for a C1 perturbation. No imports from any reader."""
from fractions import Fraction as Q
import json


def pulse(x, d):
    r = abs(x) / d
    return Q(3, 4)*(1-r)**2*(1+2*r) if r < 1 else Q(0)


def slope(x, d):
    r = abs(x) / d
    return -Q(9, 2)*x*(1-r)/d**2 if r < 1 else Q(0)


def primitive(x, d):
    """Oriented area from zero."""
    r = min(abs(x) / d, Q(1))
    return (1 if x >= 0 else -1)*d*Q(3, 4)*(r-r**3+r**4/2)


def clip(a, b, d):
    """Independent Simpson integral, exact on each cubic side."""
    assert a < b
    points = [a] + [x for x in (-d, Q(0), d) if a < x < b] + [b]
    total = sum((q-p)*(pulse(p,d)+4*pulse((p+q)/2,d)+pulse(q,d))/6
                for p,q in zip(points,points[1:]))
    assert total == primitive(b,d)-primitive(a,d)
    return total


def check(d):
    assert 0 < 2*d <= 1
    area = clip(-1, 1, d)
    assert area == Q(3,4)*d
    for x in [-d, d]:
        assert pulse(x,d) == slope(x,d) == 0
    assert pulse(0,d) > Q(1,2) and slope(0,d) == 0
    assert abs(slope(d/2,d)) == Q(9,8)/d
    assert pulse(16,d) == 0 and 2*d < 2 < 40
    # Bound on the healthy deviation from either rail in the full windows.
    tail = Q(1, 2**1380)
    assert tail + Q(3,4) < 1
    maxima = {}
    count = 0
    for width,ends,error,limit in [(8,range(-8,17),Q(2,100),Q(1,4)),
                                   (32,[16],Q(1,100),Q(1,16))]:
        changes = []
        for k in ends:
            for delta in (-4, -d/2, 0, d/2, 4):
                end = k+delta
                mean = clip(end-width,end,d)/width
                changes.append(mean)
                for b in (0,1):
                    change = (1-2*b)*mean
                    for e in (-error,error):
                        assert abs(change+e)+tail < limit
                        count += 1
        assert max(changes) == area/width
        maxima[str(width)] = str(max(changes))
    return dict(d_ps=str(d),area_ps=str(area),max_mean_change=maxima,
                comparisons=count)


def stress(n):
    # Unit time ps. Deliberately oppose large gain and very small error.
    gain = Q(10**n)
    radius = 1/gain
    d = radius/(2*gain)
    full = clip(-d,d,d)
    # Test both plateaus, a clipped integral, and a sign-changing kernel.
    controls = 0
    for b in (0,1):
        left = clip(-d,0,d)
        right = clip(0,d,d)
        for diff in (full, (1-2*b)*full, (1-2*b)*left, left-right):
            error = -gain*diff
            assert abs(error) < radius and gain*diff + error == 0
            controls += 1
        # Revoking the error allowance or sampling the actual point can separate.
        assert gain*full > 0 and pulse(0,d) > Q(1,2)
    return dict(gain=str(gain),epsilon=str(radius),d_ps=str(d),
                max_fraction=str(gain*full/radius),equal_inputs=controls)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    print(json.dumps(dict(apertures=[check(Q(1,2**n)) for n in (1,4,10,32,64)],
                          stress=[stress(n) for n in (0,2,8,18,40)]),
                     sort_keys=True,indent=2))
