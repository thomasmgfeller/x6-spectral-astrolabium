# SPDX-License-Identifier: Apache-2.0
"""I1.28. Identische Vergangenheit, Gewichtsvariation, bedingte Uhrregel."""
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Ohne Optimierung starten.")

REF = Path(__file__).resolve().parents[1] / "ref"
sys.path.insert(0, str(REF / "ref/ref/bestand22"))
import bestand as b

B, S, U = b.B, b.S, Q(1, 8)
assert S == 2**21 and B == 2 + Q(1, 65536)
P, V = b.P, b.var
early = {0: Q(0), 1: Q(1), 2: B}
prefix = (*early, 3, 15)
t15 = B + 1
# Der gesamte Suchbereich aus I1.20 genügt, unabhängig vom Lösungsverfahren.
low, high = (Q(19, 6) + Q(z, S) for z in (-32, 34))


def parents(couplings, j):
    return {i: v for (i, k), v in couplings.items() if k == j}


def relabel(couplings, rho):
    return {(rho[i], rho[j]): v for (i, j), v in couplings.items()}


def reading(couplings, j, times, previous_weights):
    """Nur die eigene Uhr und die Kette der drei strikten Vorgänger."""
    past = parents(couplings, j)
    a, m, n = sorted(past, key=lambda v: len(parents(couplings, v)))
    assert [set(parents(couplings, v)) for v in (a, m, n)] == [set(), {a}, {a, m}]
    assert (past[a], past[m], past[n]) == (16, -9, 1)
    return previous_weights[n] if times[j] - times[n] > times[n] - times[m] else Q()


def check(s):
    # Reproduziert alle Variationszeilen inklusive Quellen, danach freie Symbole.
    b.zweig(s)
    D, a, z = (b.sym(i) for i in (-1, -2, -3))
    e, c, f, t, w, *_ = b.system(s, [0, 0, 0], D, a, 2049, z)
    assert {j for j in t if parents(c, j) == {0: 16, 1: -9, 2: 1}} == {3, 15}
    assert all(t[i] == b.Poly(x) and w[i] == b.Poly(U) for i, x in early.items())
    assert t[3] == b.Poly(Q(19, 6)) + z / S and t[15] == b.Poly(t15)
    assert w[3] == b.Poly(U) and not w[15] and not {3, 15}.intersection(f)
    assert 15 in b.Z and 3 not in b.Z and not b.quelle(15, D, a)
    cp = {ij: k for ij, k in c.items() if ij[1] in prefix}
    swap = {**{i: i for i in early}, 3: 15, 15: 3}
    assert relabel(cp, swap) == cp and w[swap[3]] != w[3]
    assert max(abs(U / 2 - ref) for ref in (U, 0)) == Q(1, 16)

    # Wirkung bei festgehaltenen übrigen Variablen. Die Gewichte kommen
    # jeweils nur in der eigenen Eingangsspalte vor.
    def F(j, x):
        return 19 + sum(k * (x - early[i]) * (x - early[i])
                        for i, k in parents(c, j).items())

    x, y, eta = V(3), V(15), V(300)
    minimum = 10 + B * B - (9 - B)**2 / 8
    assert minimum > Q(63, 8)
    for j in (3, 15):
        assert F(j, x) == 8 * b.quadrat(x + (9 - B) / 8) + minimum
    I = -Q(1, 2) * (V(103) * F(3, x) + V(115) * F(15, y))
    assert -2 * I.d(103) == F(3, x) and -2 * I.d(115) == F(15, y)
    transfer = I.setze({103: U - eta, 115: eta}).d(300)
    assert 2 * transfer == (x - y) * (8 * (x + y) + 18 - 2 * B)
    assert low > t15 > B and 8 * (low + t15) + 18 - 2 * B > 0
    slope = (F(3, low) - F(15, t15)) / 2
    assert transfer.setze({3: low, 15: t15}) == P(slope) and slope > Q("5.27")

    # Strenge Wahl mit Null als Gleichheitsfall. Scharfer gemeinsamer
    # Fehlerbetrag pro Anzeige. Das Argument gilt für das ganze Z-Intervall.
    eps = Q(1, 262144)
    assert t15 - 2 * B + 1 == -4 * eps and low - 2 * B + 1 > 4 * eps
    for j, tj, expected in ((3, low, U), (3, high, U), (15, t15, Q())):
        for dj, dn, dm in product((-eps, eps), repeat=3):
            obs = {j: tj + dj, 2: B + dn, 1: 1 + dm}
            assert reading(cp, j, obs, {2: U}) == expected
    larger = eps + Q(1, 10**12)
    assert reading(cp, 15, {15: t15 + larger, 2: B - larger, 1: 1 + larger}, {2: U}) == U

    # Alle 5! Umbenennungen, beide Randwerte und zwei affine Eichungen.
    count = 0
    for perm in permutations(prefix):
        rho = dict(zip(prefix, perm, strict=True))
        renamed = relabel(cp, rho)
        for t3, (scale, offset) in product((low, high), ((1, 0), (Q(5, 9), -13))):
            for j, tj, expected in ((3, t3, U), (15, t15, Q())):
                obs = {rho[i]: scale * val + offset for i, val in {**early, j: tj}.items()}
                assert reading(renamed, rho[j], obs, {rho[2]: U}) == expected
                count += 1
    assert count == 960
    print(f"PASS N{e+1} | Tausch im Präfix | F > 63/8 | dI/dη > 5,27 | {count} Uhrtests, 24 Fehlerecken")


if __name__ == "__main__":
    for branch in (-1, 1):
        check(branch)
    print("PASS I1.28 | Gewichtsregel bedingt auf vorhandene Zieluhr | P3 HOLD")
