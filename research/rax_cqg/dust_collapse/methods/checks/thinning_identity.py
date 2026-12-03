"""Exact thinning identity on a fixed eight-event order, using only Python's standard library.

The probe x is adjoined deterministically. Each of the other seven events is
retained with probability p=lambda/rho, independently, where lambda is the
target density and rho the fine density. The inherited relation is the
restriction of the transitive order, including across discarded events.

All operator values below are divided by the same physical prefactor
4*sqrt(lambda)/sqrt(6) = 4/(sqrt(6)*l_k^2). The diagonal term is -f(x);
it is never multiplied by p. For g(y)=(T(y)-T(x))^2, g(x)=0 and
Gamma divided by that same prefactor is one half of the operator on g.
This finite identity test does not generate a Poisson sample or measure variance.
"""

from fractions import Fraction
from itertools import combinations
from math import comb


PROBE = 7
EVENTS = tuple(range(PROBE))
# Chain 0<1<2<3<4<5<x, with the extra branch 6<4<5<x.
ORDER = ({(i, j) for i in range(6) for j in range(i + 1, 6)}
         | {(i, PROBE) for i in EVENTS} | {(6, 4), (6, 5)})
LAYERS = (1, -9, 16, -8)
CLOCK = tuple(map(Fraction, ("-9/2", "-7/2", "-3", "-2", "-1", "-1/3", "-8/3", "1/2")))


def open_size(source, retained):
    return sum((source, z) in ORDER and (z, PROBE) in ORDER for z in retained)


def unsmeared(field, retained):
    value = -field[PROBE]
    for source in retained:
        n = open_size(source, retained)
        if n < len(LAYERS):
            value += LAYERS[n] * field[source]
    return value


def smeared(field, p):
    value = -field[PROBE]
    for source in EVENTS:
        n = open_size(source, EVENTS)
        # Conditional on retaining the source, its n interior events thin independently.
        kernel = sum(LAYERS[k] * comb(n, k) * p**k * (1 - p)**(n - k)
                     for k in range(min(n + 1, len(LAYERS))))
        value += p * kernel * field[source]
    return value


def check_equal(a, b, context):
    if a != b:
        raise ValueError(f"{context}: {a} != {b}")


def check(p):
    centered_square = [(v - CLOCK[PROBE])**2 for v in CLOCK]
    total_probability = average_clock = average_gamma = Fraction(0)
    count = 0
    for k in range(len(EVENTS) + 1):
        probability = p**k * (1 - p)**(len(EVENTS) - k)
        for kept in combinations(EVENTS, k):
            count += 1
            total_probability += probability
            average_clock += probability * unsmeared(CLOCK, kept)
            average_gamma += probability * unsmeared(centered_square, kept) / 2
    check_equal(total_probability, 1, "total probability")
    check_equal(average_clock, smeared(CLOCK, p), f"clock operator at p={p}")
    check_equal(average_gamma, smeared(centered_square, p) / 2, f"Gamma at p={p}")
    print(f"p={p}, {count} subsets: normalized B(T)={average_clock}, Gamma={average_gamma}; exact")


if __name__ == "__main__":
    for probability in (Fraction(1), Fraction(1, 2), Fraction(2, 7)):
        check(probability)
