# SPDX-License-Identifier: Apache-2.0
"""N169/N170. Signed rational brackets and uniform bounds, no float."""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict

if not __debug__:
    raise SystemExit("Ohne -O starten.")

SCALE = 10**12
X = Q(21, 1000)
Y = Q(1, 4)
z = Q(1062, 137)


def bracket(F, lo, hi):
    """Minimal decimal grid interval containing the crossing strictly."""
    i, j = int(lo * SCALE), int(hi * SCALE)
    assert F(Q(i, SCALE)) > 0 > F(Q(j, SCALE))
    while i + 1 < j:
        k = (i+j)//2
        if F(Q(k, SCALE)) > 0:
            i = k
        else:
            j = k
    assert lo < Q(i, SCALE) < Q(j, SCALE) < hi
    assert F(Q(i, SCALE)) > 0 > F(Q(j, SCALE))
    return i, j


def model(s, q):
    U = Q(69, 2) - 2*s
    V0 = Q(73, 2) - q
    C = Q(73, 2) + 8*(q-2*s+2)
    d = 16*(s-2)

    def V(x):
        return V0 - 2*s*x - x*x

    def W(x, y):
        return C + x*x + (d-2*x)*y + 8*y*y

    def B(x, y):
        return 2*U + x*V(x) - 9*y*W(x, y)

    def G(x):
        return 2*U + (V0-9*C)*x - (2*s+9*d)*x*x - 64*x**3

    assert 2 <= s <= 8 and 0 < U < 31 and 0 <= d <= 96
    assert 2 < V(X) < V0 < 35 and Q(73, 2) <= C <= Q(393, 2)
    assert 2*U + X*V0 < 9*Y*C
    assert C+X*X+d*Y+8*Y*Y < 222 and 222*z/4096 < 1
    assert V0 < 9*C and G(Y) < 0
    # Uniform bounds for the derivative dy/dx on 0 < x < X, x < y < Y.
    assert V0-4*s*X-3*X*X > 0 and V0+18*Y*Y < C
    assert d + 16*Y < 18*s
    # The two cubics agree at four points and are thus identical.
    for x in (0, Q(1, 64), X, Y):
        assert B(x, x) == G(x)
    return U, V, W, B, G


cuts = {}
groups = defaultdict(set)
pairs = {}
for a, b in product(range(1, 6), repeat=2):
    s, q = a+b, a*a+b*b
    if q >= Q(73, 2):
        assert Q(73, 2) - q < 0
        continue
    U, V, W, B, G = model(s, q)
    groups[s].add(q)
    cut = bracket(G, Q(0), Y)
    cuts[a, b] = cut
    if (a, b) in ((3, 5), (5, 3)):
        for t in (0, X, 1, Y):
            assert G(t) == 37-1766*t-880*t*t-64*t**3
    for n in (64, 128):
        x = Q(1, n)
        assert (Q(69, 2)-U)/2 == s
        assert Q(73, 2) - V(x) - 2*s*x - x*x == q
        i, j = bracket(lambda y: B(x, y), x, Y)
        assert Q(i, SCALE)-x > Q(1, 200)
        # Check the rearranged derivative identity on both sides of the root.
        for k in (i, j):
            y = Q(k, SCALE)
            w = W(x, y)
            v = V(x)
            K = 16*(s-2) - 2*x + 16*y
            H = w + y*K
            slope = (v - 2*x*(s+x) + 18*y*(y-x))/(9*H)
            direct = v*(s+x) + w*(y-x) - w*K*slope/2
            grouped = v*(s+x-w*K/(18*H)) + w*K*x*(s+x)/(9*H) + w*w*(y-x)/H
            assert 0 < slope < Q(1, 9) and direct == grouped > 0
        pairs[n, a, b] = (i, j)

assert len(cuts) == 22 and len(pairs) == 44
critical = min(cuts.values())
assert critical == (20736704256, 20736704257)
assert {p for p, (i, j) in cuts.items() if i < critical[1]} == {(3, 5), (5, 3)}
assert Q(1, 64) < Q(critical[0], SCALE) < Q(critical[1], SCALE) < X
assert groups[6] == {18, 20, 26} and max(map(len, groups.values())) == 3
print("N169 | a+b=6 | q =", *sorted(groups[6]), "| maximal 3 Klassen je Summe")
print("N170 | x* in 10^-12", *critical, "| (3,5) (5,3)")
print("y-Spalten | Nenner von x=1/n, a, b, untere und obere Grenze in 10^-12")
for (n, a, b), (i, j) in sorted(pairs.items()):
    assert (i, j) == pairs[n, b, a]
    print("y", n, a, b, i, j)
for n in (64, 128):
    assert len({v for (k, a, b), v in pairs.items() if k == n}) == 13
    for a, b in cuts:
        assert pairs[128, a, b][1] < pairs[64, a, b][0]
print("PASS N169/N170 | 22 Paare | 44 Intervalle | y-x > 1/200 bei beiden Tests")
