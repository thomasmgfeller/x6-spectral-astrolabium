"""Exact independent engine. Uses integer pairs, no symbolic library."""
from math import gcd

MAX_TERMS = 200000
ZERO = (0, 1)
ONE = (1, 1)
IZERO = (ZERO, ZERO)


def require(criterion, why):
    if not criterion:
        raise ValueError(why)


def pair(n, d=1):
    require(type(n) is int and type(d) is int and d != 0, 'rational domain')
    divider = gcd(n, d)
    if d < 0:
        divider = -divider
    return n // divider, d // divider


def plus(x, y):
    a, b = x
    c, d = y
    shared = gcd(b, d)
    return pair(a * (d // shared) + c * (b // shared), (b // shared) * d)


def times(x, y):
    a, b = x
    c, d = y
    u, v = gcd(a, d), gcd(b, c)
    return (a // u) * (c // v), (b // v) * (d // u)


def rational_power(x, n):
    require(type(n) is int and n >= 0, 'power')
    return x[0] ** n, x[1] ** n


def less(x, y):
    return x[0] * y[1] < y[0] * x[1]


def enclosure(lo, hi):
    require(not less(hi, lo), 'unordered interval')
    return lo, hi


def spans_zero(iv):
    return iv[0][0] <= 0 <= iv[1][0]


def add_intervals(x, y):
    return plus(x[0], y[0]), plus(x[1], y[1])


def multiply_intervals(x, y):
    # Separate sign classes, with symmetry, to avoid an ordered-corner routine.
    if x[0][0] >= 0:
        if y[0][0] >= 0:
            return times(x[0], y[0]), times(x[1], y[1])
        if y[1][0] <= 0:
            return times(x[1], y[0]), times(x[0], y[1])
        return times(x[1], y[0]), times(x[1], y[1])
    if x[1][0] <= 0:
        if y[0][0] >= 0:
            return times(x[0], y[1]), times(x[1], y[0])
        if y[1][0] <= 0:
            return times(x[1], y[1]), times(x[0], y[0])
        return times(x[0], y[1]), times(x[0], y[0])
    if y[0][0] >= 0 or y[1][0] <= 0:
        return multiply_intervals(y, x)
    left1, left2 = times(x[0], y[1]), times(x[1], y[0])
    right1, right2 = times(x[0], y[0]), times(x[1], y[1])
    return (left1 if less(left1, left2) else left2,
            right2 if less(right1, right2) else right1)


def interval_power(iv, n):
    require(type(n) is int and n >= 0, 'interval power')
    if n == 0:
        return ONE, ONE
    left = rational_power(iv[0], n)
    right = rational_power(iv[1], n)
    if n % 2:
        return left, right
    if less(right, left):
        left, right = right, left
    return (ZERO if spans_zero(iv) else left), right


def add_term(table, exponent, value):
    old = table.get(exponent, ZERO)
    result = plus(old, value)
    if result == ZERO:
        table.pop(exponent, None)
    else:
        table[exponent] = result
    require(len(table) <= MAX_TERMS, 'monomial budget exceeded')
    return old, result


def primitive(polynomial):
    """Signed rational content and a canonical tuple of integer terms."""
    require(polynomial and any(any(e) for e in polynomial), 'zero or constant factor')
    numerator, denominator = 0, 1
    for n, d in polynomial.values():
        numerator = gcd(numerator, n)
        denominator *= d // gcd(denominator, d)
    if polynomial[max(polynomial)][0] < 0:
        numerator = -numerator
    content = pair(numerator, denominator)
    inverse = pair(denominator, numerator)
    terms = []
    for e in sorted(polynomial):
        c, d = times(polynomial[e], inverse)
        require(c != 0 and d == 1, 'factor integral conversion')
        terms.append((e, c))
        require(len(terms) <= MAX_TERMS, 'canonical monomial budget')
    require(terms[-1][1] > 0 and gcd(*(c for _, c in terms)) == 1, 'primitive sign/content')
    return content, tuple(terms)
