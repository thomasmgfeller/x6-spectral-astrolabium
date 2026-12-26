"""Eigenständige Gegenrechnung zu den Gleichungen in N37, N39 und N40."""

from fractions import Fraction as Q
from itertools import product


def clocks():
    # L = a+b+c+d, R = b+c+d, S = c+d.
    lo, hi = Q(99, 100), Q(101, 100)
    L0, L1 = Q(394, 100), Q(406, 100)
    assert 8*L0**2 < 19 + 16*(3*lo)**2 - 9*(2*hi)**2 + lo**2
    assert 8*L1**2 > 19 + 16*(3*hi)**2 - 9*(2*lo)**2 + hi**2
    # 16R, 16R-9S = 16b+7c+7d, 16R-9S+d
    sizes = (48, 30, 31)
    bounds = [max(abs(n*lo/(8*L1)-1), abs(n*hi/(8*L0)-1)) for n in sizes]
    assert sum(bounds) < Q(3, 4)
    assert 8*lo - 8*hi + lo == Q(83, 100)
    print("inverse row bounds", *bounds, "sum", sum(bounds), "< 3/4")
    # Keine Gleitkomma-Logarithmen in der Austrittsschranke
    for exp in (2, 4, 6):
        k = 1
        while Q(3, 4)**k / 100 >= Q(1, 10**exp):
            k += 1
        print("initial distance >= 10^-%d, outside box or stopped by step" % exp, 3*k)

    # Lineare Variation von F bzw. der Reaktion einer inneren Uhr.
    col = (-8, 16, -9, 1)
    kernel = [v*(4-i) for i, v in enumerate(col)]
    assert sum(kernel) == -1
    poly = [1] + kernel[::-1]
    outgoing = [d*(1, -9, 16, -8)[d-1] for d in range(1, 5)]
    dual = ([-sum(outgoing)] + outgoing)[::-1]
    assert sum(poly) == sum(dual) == 0
    assert dual == poly[::-1]
    # (x-1) ausklammern
    cubic = [sum(poly[:i]) for i in range(1, 5)]
    assert cubic == [1, 2, -16, 32]
    _, a, b, c = cubic
    disc = a*a*b*b - 4*b**3 - 4*a**3*c - 27*c*c + 18*a*b*c
    assert disc < 0
    def value(x):
        return ((x+a)*x+b)*x+c
    assert value(-6) < 0 < value(-5)
    assert Q(c, 6) > 4
    print("cubic", cubic, "discriminant", disc, "signs", value(-6), value(-5))


def evaluate(old_only, a_count, delta, shift, reverse):
    # Index 0 ist die Wurzel. 1..4 und 5..9 tragen die beiden Ketten.
    times = [0, 17, 32, 48, 56, 8, 17, 32, 48, 56]
    weights = [Q(1, 8)] * 10
    edges = [(i-1 if i != 5 else 0, i) for i in range(1, 10)]
    if not old_only:
        for tip, n in ((4, a_count), (9, 3-a_count)):
            for offset in ([shift] if n == 1 else [-delta, delta]):
                edges.append((tip, len(times)))
                times.append(64 + offset)
                weights.append(Q(1, 4*n))
    N = len(times)
    name = list(reversed(range(N))) if reverse else list(range(N))
    t = dict(zip(name, times))
    w = dict(zip(name, weights))
    rel = {(name[i], name[j]) for i, j in edges}
    for k in range(N):
        rel |= {(i, j) for i, j in product(range(N), repeat=2)
                if (i, k) in rel and (k, j) in rel}
    maxima = sorted(sum((i, j) in rel for i in name)
                    for j in name if all((j, k) not in rel for k in name))
    D = N
    F = [Q(19)] * N
    J = [Q(0)] * N
    H = [[Q(0)] * N for _ in name]
    for i, j in sorted(rel):
        assert t[i] < t[j] and 0 < w[j] < 1
        n = sum((i, k) in rel and (k, j) in rel for k in name)
        c = (1, -9, 16, -8)[n] if n < 4 else 0
        D -= c
        dt = t[j] - t[i]
        F[j] += Q(19, 3528)*c*dt**2
        for l, sign in [(i, 1), (j, -1)]:
            J[l] += sign*w[j]*c*dt
            H[l][i] -= sign*w[j]*c
            H[l][j] += sign*w[j]*c
    assert sum(J) == 0
    assert all(F[k] == J[k] == 0 for k in name[10:])
    old = name[:10]
    return (maxima, D, -sum(w[k]*F[k] for k in name)/2, [J[k] for k in old],
            [[H[i][j] for j in old] for i in old])


def geometry():
    _, D, I, J, H = evaluate(True, 0, 0, 0, False)
    inc = [-94, 128, -36, 2]
    target = [j+x for j, x in zip(J, [0]+inc+[0]+inc, strict=True)]
    for i, c in zip([1, 2, 3, 4, 6, 7, 8, 9], [-8, 16, -9, 1]*2, strict=True):
        H[i][i] -= Q(c, 4)
    for a, delta, rev in product([1, 2], [0, Q(1, 2), 7], [False, True]):
        maxima, d, val, j, h = evaluate(False, a, delta, 0, rev)
        assert maxima == [5]*a + [6]*(3-a)
        assert (d, val, j, h) == (D+3, I, target, H)
        _, d2, v2, j2, h2 = evaluate(False, a, delta, Q(1, 2), rev)
        assert (d2, v2, h2) == (d, val, h)
        assert j2 != target and max(abs(x-y) for x, y in zip(j2, target)) == 2
    print("12 matches incl. full old Hessian, 12 negative controls, D", D+3, "dust", I)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    clocks()
    geometry()
    print("PASS | internal cross-check only | P3 HOLD")
