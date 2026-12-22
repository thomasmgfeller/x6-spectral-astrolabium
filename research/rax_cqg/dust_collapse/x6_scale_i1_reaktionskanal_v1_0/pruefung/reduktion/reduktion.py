# SPDX-License-Identifier: Apache-2.0
"""I1.12. Krümmungen bei virtueller Variation nach Nachstellen der Relativuhr."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Ohne -O starten.")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ref"))
from antwortkanal import graph, maxel

L = (4, 5, 6, 7, 11, 12, 13, 14, 16, 18, 21, 23)
U = (4, 6, 11, 13, 18, 21)
V = (6, 0, 1, 0, 2, 2)
H = (1, 1, 1, 1, 0, 0)


def daten(c):
    def test(v):
        return (sum(c[i]*x*x for i, x in zip(U, v, strict=True)),
                sum(c[i]*x for i, x in zip(U, v, strict=True)))
    return (sum(c), *test(V), *test(H))


def pruefe(n, masken):
    P, sp, Z = graph(n)
    z = sp[Z]
    werte = {p: daten(c) for p, c in sp.items()}
    C, v0, _, h0, _ = werte[Z]
    assert (C, v0, h0) == {25: (-27, -360, -18), 26: (-4, 65, -6)}[n]
    fremd = Z | frozenset({18})
    assert (z[18], sp[fremd][18]) == (0, 1)
    assert 18 in maxel(fremd, P)
    if n == 26:
        assert all(z[i] == sp[fremd][i] for i in range(n-1) if i != 18)
    beste = {}
    def merk(name, num, den):
        assert den > 0 and num > 0
        if name not in beste or num * beste[name][1] < den * beste[name][0]:
            beste[name] = (num, den, maxel(A, P), maxel(B, P))

    paare = null = flach = 0
    frei, positiv, beliebig = [], [], []
    for A, B in combinations_with_replacement(sp, 2):
        paare += 1
        ca, av, ax, ah, ay = werte[A]
        cb, bv, bx, bh, by = werte[B]
        g = ca + cb
        q, s = av + bv - 2*v0, (ax - bx)**2
        r, t = ah + bh - 2*h0, (ay - by)**2
        if not g:
            null += 1
            if not s:
                flach += 1
        if g or not s:
            num, den = (abs(g*q - s), 2*abs(g)) if g else (abs(q), 2)
            if num == 0:
                frei.append((A, B))
            else:
                merk("V=0", num, den)

        # Kleinste gemeinsame Abweichung auf der ganzen Lambda-Achse.
        if s + t:
            num, den = abs(q*t - r*s), s + t
        else:
            num, den = max(abs(q), abs(r)), 1
        if num:
            merk("ohne Vorzeichen, ausser Zusatz 18", num, 2*den)
        else:
            beliebig.append(frozenset((A, B)))
            if A != Z or B != Z:
                assert s + t and q == s and r == t
        # Schnitt mit der abgeschlossenen positiven Halbachse.
        rest = max(0, q if s else abs(q), r if t else abs(r))
        if rest * den > num:
            num, den = rest, 1
        if num:
            merk("positiv", num, 2*den)
        else:
            positiv.append((A, B))
        if A == B == Z:
            continue
        # Verdeckte volle Hesse-Matrizen bei einer positiven Steifigkeit.
        a, b = sp[A], sp[B]
        neutral = sum(1 << i for i in L if a[i] == b[i] == z[i])
        masken.add(neutral)
        masken.update(neutral | (1 << i) for i in L
                      if a[i] != b[i] and a[i] + b[i] < 2*z[i])

    assert frei == positiv == [(Z, Z)]
    assert len(beliebig) == 2 and set(beliebig) == {
        frozenset((Z,)), frozenset((Z, fremd))}
    assert (paare, null, flach) == {25: (102378, 1122, 135),
                                    26: (119316, 1319, 137)}[n]
    assert Q(*beste["V=0"][:2]) == {25: Q(7, 16), 26: Q(2, 25)}[n]
    assert Q(*beste["positiv"][:2]) == {25: 2, 26: Q(11, 185)}[n]
    assert Q(*beste["ohne Vorzeichen, ausser Zusatz 18"][:2]) == {
        25: Q(1573, 24085), 26: Q(327, 9157)}[n]
    print(f"N{n} | {paare} Paare, {null} singulär bei V=0, davon {flach} flach.")
    print(f"  Referenz {maxel(Z, P)} | K(v)={v0}, K(h)={h0}")
    for name, (num, den, a, b) in beste.items():
        print(f"  {name} | Abstand {Q(num, den)} bei {a} und {b}")
    if n == 26:
        def ideal(eltern):
            p = frozenset(eltern).union(*(P[i] for i in eltern))
            assert maxel(p, P) == eltern
            return p
        # D3 unter einmalig eingestellter Vorspannung.
        cb, bv, bx, bh, by = werte[ideal((11, 23, 24))]
        kappa_w = -Q(C + cb, 2) + Q(7, 2)
        assert kappa_w == 4
        _, _, ax, _, ay = werte[Z]
        assert Q(v0+bv, 2) + (ax-bx)**2/(4*kappa_w) == v0
        assert Q(h0+bh, 2) + (ay-by)**2/(4*kappa_w) != h0
        # Untergrenze für die Zahl der Richtungen auf U.
        eltern = [(13,), (13, 21), (23,), (12, 13, 23), (13, 23, 24)]
        dif = [tuple(z[i]-sp[ideal(p)][i] for i in U) for p in eltern]
        assert dif == [(9, 1, 1, 0, 0, 16), (9, 1, 1, 0, 0, 15),
                       (9, 1, 1, 1, 0, 25), (0, 0, 10, 0, 0, 25),
                       (8, 0, 1, 0, 0, 0)]


def main():
    masken = set()
    for n in (25, 26):
        pruefe(n, masken)
    zahl = 0
    for k in range(6):
        for teil in combinations(L, k):
            ziel = sum(1 << i for i in teil)
            assert any(ziel & ~m == 0 for m in masken)
            zahl += 1
    assert zahl == 1586
    print(f"PASS | Alle {zahl} gemeinsamen Achsenwahlen bis Grösse fünf verdeckbar.")


if __name__ == "__main__":
    main()
