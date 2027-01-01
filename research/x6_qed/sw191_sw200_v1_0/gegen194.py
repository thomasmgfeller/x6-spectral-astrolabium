"""SW194. Rationale Gegenrechnung zu SW191, Zeit in ps. Nur Standardbibliothek."""
from fractions import Fraction as Q
from itertools import pairwise
import json

A = Q(13, 25)
STEPS = ((0, 1, 3), (1, 3, -2), (3, 4, 1))
JUMPS = {0: 3, 1: -5, 3: 3, 4: -1}


def overlap(a, b, c, e):
    return max(Q(0), min(b, e) - max(a, c))


def area_abs(a, b, width):
    """Integral des Absolutwerts eines linearen Segments samt Nulldurchgang."""
    if a * b < 0:
        return width * (a * a + b * b) / (2 * abs(a - b))
    return width * (abs(a) + abs(b)) / 2


def step_test(d):
    # Faltung direkt über die Schnittlängen der beiden Stromabschnitte.
    def y(t):
        return A / d * sum(k * (overlap(t-b, t-a, -d, 0)
                                - overlap(t-b, t-a, 0, d))
                           for a, b, k in STEPS)

    def p(t):
        return A * max(0, 1 - abs(t) / d)

    def h(t):
        return sum(k for a, b, k in STEPS if a <= t < b)

    nodes = sorted({x + u for x in JUMPS for u in (-d, Q(0), d)})
    for t in nodes:
        assert y(t) == sum(k * p(t-x) for x, k in JUMPS.items())
    modulus = total = mixed = before = signed = Q(0)
    for a, b in pairwise(nodes):
        w = b-a
        m = (a+b)/2
        modulus += w * abs(h(m-d) - h(m))
        total += area_abs(y(a), y(b), w)
        signed += w * (y(a)+y(b))/2
        term = area_abs(y(a)-2*p(a), y(b)-2*p(b), w)
        mixed += term
        if b <= 0:
            before += term
    peak = max(abs(y(t)) for t in nodes)
    assert modulus == 12*d and signed == 0 and total <= 2*A*modulus
    assert mixed <= total + 2*A*d and before == A*d/2
    if 2*d <= 1:
        assert total == 12*A*d and peak == 5*A and mixed == 10*A*d
    else:
        assert total < 12*A*d
    return dict(d=d, shift_L1=modulus, output_L1=total, peak_abs=peak,
                mixed_L1=mixed, mixed_pre=before)


def staircase(n):
    # Stufe k trägt Masse 2/(k(k+1)), die Restmasse ab k ist exakt 2/k.
    def height(k):
        return Q(2**(k+2), k*(k+1))

    d = Q(1, 2**n)
    assert all(height(k) <= height(k+1) for k in range(2, n+10))
    # Unabhängige Summation ab 2 bis n+9 inkl. analytischem Rest.
    masses = {k: height(k) / 2**(k+1) for k in range(2, n+10)}
    rest = Q(2, n+10)
    assert sum(masses.values()) + rest == 1
    mass = sum(masses[k] for k in range(n, n+10)) + rest
    assert mass == Q(2, n)
    lower = A/2 * (mass - masses[n])
    upper = 2*A * (2*mass)
    assert lower == A/(n+1) and lower < upper
    return dict(n=n, shift_L1=2*mass, output_L1_lower=lower,
                output_L1_upper=upper, point_outside_F=A*mass/d)


def root(n):
    # h(t)=sqrt(t)-t auf [0,1]. Nur gerade Exponenten, daher exakt.
    assert n > 0 and n % 2 == 0
    r = Q(1, 2**(n//2))
    point = A * (Q(2, 3)*r - r*r/2)
    bound = 2*A*(r + r*r)
    assert 0 < point < bound
    return dict(n=n, point=point, peak_upper=bound)


def adaptive():
    # Lokaler Test am Nullplateau. Zweite Messzeit folgt der ersten Antwort.
    eta = (Q(1, 2**48), Q(1, 2**30))
    n = 64
    d = Q(1, 2**n)
    first = step_test(d)['mixed_pre']
    second = root(n)['point']

    def primitive(t):
        # Stammfunktion zum festen Kern r(t-1) + 2 r(t-4).
        def integral_r(u):
            x = min(Q(1), max(Q(0), u))
            assert x in (0, d, 1)
            sqrt_x = Q(1, 2**(n//2)) if x == d else x
            return Q(2, 3)*x*sqrt_x - x*x/2
        return integral_r(t-1) + 2*integral_r(t-4)

    def trace(active, errors):
        value = (first if active else 0) + errors[0]
        time = 1 if value == 0 else 4
        point = A/d * (primitive(time+d) - 2*primitive(time) + primitive(time-d))
        assert point == (second if time == 1 else 2*second)
        return [value, time, (point if active else 0) + errors[1]]

    zero = (Q(0), Q(0))
    offset = (-first, -second)
    assert all(abs(e) < limit for e, limit in zip(offset, eta))
    clean = trace(False, zero)
    changed = trace(True, zero)
    shared = trace(True, offset)
    assert changed[1] != clean[1] and clean == shared
    return dict(n=n, halfwidths=eta, errors=offset, shared=shared,
                fault_without_errors=changed)


def main():
    indices = [4, 8, 16, 32, 64, 128]
    data = dict(height=A,
                signed_steps=[step_test(d) for d in (Q(1), Q(3, 4), Q(1, 2),
                                                     Q(1, 8), Q(1, 2**24))],
                unbounded=[staircase(n) for n in indices],
                continuous=[root(n) for n in indices],
                adaptive=adaptive())
    print(json.dumps(data, default=str, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
