# SPDX-License-Identifier: Apache-2.0
"""N119–121. Rationale Tests für einen zusätzlich postulierten Streuspeicher."""
from fractions import Fraction as Q
from itertools import product

a, b = Q(3, 5), Q(4, 5)
zero = Q(0)


def step(z, u):
    new, y = a*z + b*u, -b*z + a*u
    assert new**2 - z**2 == u**2 - y**2
    assert 2*(new - z) == u + y and new + z == 2*(u - y)
    return new, y


def energy(state):
    return sum((x*x for x in state), zero) / 2


def open_test(depth):
    # A and B use identical decoupled maps. Enumerate every scalar prefix.
    layer = {(): (zero, zero)}
    cases = 0
    for n in range(depth):
        following = {}
        peak_z = peak_y = zero
        for word, (z, exported) in layer.items():
            reference = b*sum((a**k*x for k, x in enumerate(reversed(word))), zero)
            assert z == reference
            for u in map(Q, (-1, 0, 1)):
                new, y = step(z, u)
                key = word + (u,)
                out = exported + energy((y,))
                assert y == a*u - b*reference
                assert out + energy((new,)) == energy(key)
                following[key] = (new, out)
                peak_z, peak_y = max(peak_z, abs(new)), max(peak_y, abs(y))
                cases += 1
        assert peak_z == 2*(1 - a**(n+1))
        assert peak_y == a + 2*b*(1 - a**n)
        layer = following
    print(f"open: {cases} nonempty prefixes, {len(layer)} words of length {depth}")
    print(f"sharp maxima at depth {depth}: |z_{depth}|={peak_z}, |y_{depth-1}|={peak_y}")


def closed(s):
    # z_A, z_B, three slots A->B and three slots B->A, oldest first.
    za, ya = step(s[0], s[5])
    zb, yb = step(s[1], s[2])
    return za, zb, s[3], s[4], ya, s[6], s[7], yb


def feedback_test(horizon):
    basis = [tuple(Q(i == j) for j in range(8)) for i in range(8)]
    columns = list(map(closed, basis))
    for i, j in product(range(8), repeat=2):
        assert sum(x*y for x, y in zip(columns[i], columns[j])) == int(i == j)
    for initial in basis:
        s = initial
        for _ in range(horizon):
            s = closed(s)
            assert energy(s) == Q(1, 2)
    s = basis[5]
    first = []
    for t in range(7):
        first.append((s[5], s[2]))
        s = closed(s)
    assert first == [(1, 0), (0, 0), (0, 0), (0, a), (0, -b*b),
                     (0, -a*b*b), (a*a, -a*a*b*b)]
    print(f"closed: 64 Gram entries, {8*horizon} cuts, u_B(3)={first[3][1]}, u_A(6)={first[6][0]}")


def inherited_targets():
    # N110 targets taken from the N109–118 derivation, not inferred from a wave.
    h = (Q(293403, 1024), Q(577915, 2048), Q(737953, 2048), Q(8891, 64), zero)
    for targets in (h, h[1:]):
        c = (max(targets) + min(targets))/2
        assert max(abs(v-c) for v in targets) == Q(737953, 4096)
    assert Q(81, 5120000)/2 == Q(81, 10240000)
    print("N110: immediate minimax error 737953/4096 on A14 in H/(zk), including continuation only")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("please run without -O")
    open_test(8)
    feedback_test(48)
    inherited_targets()
    print("PASS N119–121 | normalized model energy only | physical supports and switch HOLD")
