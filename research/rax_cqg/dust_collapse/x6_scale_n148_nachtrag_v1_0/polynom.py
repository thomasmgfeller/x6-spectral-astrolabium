# SPDX-License-Identifier: Apache-2.0
"""N146, Gabel mit 41 Orten. Direkte Summation über die vier Schichten."""
from fractions import Fraction as Q
from collections import defaultdict

if not __debug__:
    raise SystemExit("Bitte ohne -O ausführen.")

# Koeffizienten von x^5 y^5 (x-1)^2 (y-1)^2 (x-y)^2 durch Faltung.
C = {(5, 5): 1}
# Jedes Paar kodiert die Exponenten von positivem und negativem Monom.
faktoren = [((1, 0), (0, 0)), ((0, 1), (0, 0)), ((1, 0), (0, 1))]
for (a, b), (d, e) in faktoren * 2:
    neu = defaultdict(int)
    for (i, j), n in C.items():
        neu[i + a, j + b] += n
        neu[i + d, j + e] -= n
    C = dict(neu)

R = range(5, 10)
assert all(i in R and j in R for i, j in C)
for s in range(10, 19):
    assert sum(n for (i, j), n in C.items() if i + j == s) == 0
for i in R:
    for p in (0, 1):
        assert sum(C.get((i, j), 0) * j**p for j in R) == 0
        assert sum(C.get((j, i), 0) * j**p for j in R) == 0

z = Q(1062, 137)
c = (1, -9, 16, -8)


def bilanz(vorzeichen):
    # Eine neue Spitze bei Zeit 13. Am Elternrang k steht die Uhr auf 3+k.
    zuwachs = 0
    lasten = [[0] * 9 for _ in range(2)]
    spitzen = []
    for (i, j), anzahl in C.items():
        n = max(0, vorzeichen * anzahl)
        D = linear = 0
        for k in (i, j):
            for r, faktor in enumerate(c):
                abstand = 10 - k + r
                D += faktor * abstand**2
                linear += faktor * abstand
        assert D == 2 * (i + j) - 74
        b = (19 + z * D) / 2
        w = Q(1, 8) + b / 2048
        assert w == z * (2 * (i + j) - Q(11, 2)) / 4096
        assert 2048 * (w - Q(1, 8)) - b == 0
        zuwachs += n * (1024 * (w - Q(1, 8))**2 - w * b)
        assert -z * w * linear == 2 * z * w
        spitzen.extend([(i + j, w, -z * w * linear)] * n)
        for arm, k in enumerate((i, j)):
            for r, faktor in enumerate(c):
                lasten[arm][k - r - 1] += n * z * w * faktor * (10 - k + r)
    return zuwachs, lasten, sorted(spitzen)


I, II = bilanz(1), bilanz(-1)
assert I == II and len(I[2]) == 18
assert I[0] == Q(39088750887, 153755648)
print(f"PASS N146 | 18 Spitzen je Variante | ΔS = {I[0]} | gleiche Randlasten und erste Ableitungen")
