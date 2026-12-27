# SPDX-License-Identifier: Apache-2.0
"""N128. Algebraic cross-check from the bulk action and finite input map."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Run without -O")


def hessian(sign):
    # (lag, weight, relative sign of the predecessor)
    edges = [(1, 1, 1), (2, -9, 1), (3, 16, 1), (4, -8, 1),
             (3, 1, sign), (4, 16, sign)]
    U = Q(137, 2) + sum(c * Q(d, 16)**2 for d, c, _ in edges)
    B = [0] * 5
    H = {lag: 0 for lag in range(-4, 5)}
    for d, c, e in edges:
        B[0] += c * Q(d, 16)
        B[d] -= e * c * Q(d, 16)
        H[0] += 2 * U * c
        H[d] -= e * U * c
        H[-d] -= e * U * c
    for i, bi in enumerate(B):
        for j, bj in enumerate(B):
            H[i-j] += 2 * bi * bj
    return [128 * H[d] for d in range(-4, 5)]


def growth(sign, threshold):
    h = hessian(sign)
    assert h == h[::-1] and h[0] != 0
    reference = {1: [310600, -8261, 80682, -154481, -73240],
                 -1: [318216, -14105, 82980, -136431, 219720]}
    assert h[4:] == reference[sign]
    a = [v/h[0] for v in h]
    s = [8]
    for n in range(1, 257):
        prev = sum(a[j]*s[n-j] for j in range(1, min(n, 9)))
        s.append(-prev - (n*a[n] if n <= 8 else 0))
    ratio = abs(s[-1]) / (8 * threshold**256)
    assert ratio > 1
    print("sector", sign, "128 H[0:5]", *h[4:])
    print("rho >", threshold, "| floor(1000 * Newton ratio)", int(1000*ratio))


def column(j, T):
    # Closed formula multiplied by D = 5**T.
    def out(t):
        if t < j:
            return 0
        if t == j:
            return 3 * 5**(T-1)
        return -16 * 3**(t-j-1) * 5**(T-(t-j)-1)
    return [out(t) for t in range(T)] + [4 * 3**(T-1-j) * 5**j]


def prefix(T):
    cols = [column(j, T) for j in range(T)]
    D = 5**T
    r = [u[-1] for u in cols]
    assert sum(x*x for x in r) == D**2 - 9**T
    for i, a in enumerate(cols):
        for j, b in enumerate(cols):
            dot = sum(x*y for x, y in zip(a, b))
            assert dot == D**2 * (i == j)
            # Embeddings u -> (u, sigma u) have squared norm factor 2.
            for sigma in (-1, 1):
                for tau in (-1, 1):
                    assert (1 + sigma*tau)*dot == 2*D**2*(i == j and sigma == tau)
    # Input along the final memory row attains the output-only minimum.
    visible = [sum(x*c[t] for x, c in zip(r, cols)) for t in range(T)]
    assert sum(x*x for x in visible) == 9**T * sum(x*x for x in r)


def loop(k):
    # Delayed same-arm feedback u(t+1) = k*y(t), initial seed (z,u)=(0,1).
    a, b = Q(3, 5), Q(4, 5)
    assert a*(k*a) + b*(k*b) == k
    z, u = 0, 1
    for t in range(64):
        E = z*z + u*u
        z, y = a*z + b*u, -b*z + a*u
        u = k*y
        assert z*z + u*u == E + (k*k-1)*y*y
    return z*z+u*u


for sign, threshold in ((1, Q(68, 25)), (-1, Q(113, 100))):
    growth(sign, threshold)
for length in [*range(1, 13), 32, 64]:
    prefix(length)
print("isometry with tail, output-only minimum and sectors | T=1..12,32,64")
assert loop(Q(4, 5)) < 1 and loop(1) == loop(-1) == 1
assert loop(Q(5, 4)) > 10**6
print("same-arm gain 5/4 | floor(E_64)", int(loop(Q(5, 4))))
print("PASS N128 | independent internal calculation only")
