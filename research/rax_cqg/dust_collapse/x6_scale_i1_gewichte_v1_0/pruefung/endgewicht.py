# SPDX-License-Identifier: Apache-2.0
"""Gegenprobe zum Endgewicht für die sechs L-, B- und U-Boxen.

Aufruf: python3 -IBS endgewicht.py ORDNER_MIT_intervall.py
Benötigt nur die Prüfquellen aus I1.3 und die Python-Standardbibliothek.
w_T war in der Ausgangsaufgabe fest. Hier wird ein äusserer Eingang
w_T=2^-20 + H*v mit -1<=v<=1 zugelassen. Kein sonstiges Datum wird geändert.
"""
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Ohne Optimierung starten.")
root = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else Path(__file__).resolve().parent
sys.path.insert(0, str(root))
from intervall import (system, PARTS, relation, M, C, Z, Poly, sym, transform,
                       bounds, propose, lo, hi)

H = Q(2, 10**10)
# Untere und obere Schranken für die beiden Ableitungen nach w_T.
RANGES = {25: (("324.83", "324.87"), ("5.5046", "5.5056")),
          26: (("-23.322", "-23.319"), ("-0.39520", "-0.39513"))}


def diff(p, j):
    """Exakte Ableitung eines Polynoms nach dem Parameter j."""
    out = Poly()
    for key, c in p.items():
        if j in key:
            k = list(key)
            k.remove(j)
            out[tuple(k)] = c*key.count(j)
    return out


def absbound(p, r):
    return max(hi(p, r), -lo(p, r))


def tangent(T, r):
    """Am Fixpunkt gilt z=DT z + b für z=d(Korrektur)/dw_T.

    Die Selbstabbildung um z0 wird komponentenweise geprüft. Die Norm
    von DT ist bereits in der gewichteten Norm von r kleiner eins.
    """
    A = [[diff(p, j) for j in range(len(T))] for p in T]
    b = [diff(p, -2)/H for p in T]
    z0 = [p.get((), Q()) for p in b]
    defect = [absbound(b[i] - z0[i] + sum(p*x for p, x in zip(row, z0, strict=True)), r)
              for i, row in enumerate(A)]
    B = [[absbound(p, r) for p in row] for row in A]
    def dot(row, x):
        return sum(a*b for a, b in zip(row, x, strict=True))
    # Die Näherung liefert nur einen Vorschlag. Die folgende strikte
    # Ungleichung wird mit exakten rationalen Koeffizienten geprüft.
    F = [[float(x) for x in row] for row in B]
    R = [float(y) for y in defect]
    for _ in range(24):
        R = [1.01*(float(y) + dot(row, R)) + 1e-60
             for row, y in zip(F, defect, strict=True)]
    R = [Q("%.12g" % x) for x in R]
    assert all(y + dot(row, R) < rad
               for y, row, rad in zip(defect, B, R, strict=True))
    return [(x - y, x + y) for x, y in zip(z0, R, strict=True)]


def check(mode, n):
    assert mode in ("L", "B", "U")
    equations, free, t, w, E, G, _, _ = system(mode, n, *PARTS[mode])
    final = n-1
    assert w[final] == Poly(Q(1, 2**20)) and n+final not in free
    # Die drei frühen Reaktionen sind Sollwerte. Alle Zeitreaktionen
    # ausser 8,9,10,T bilden den Schlussblock des Systems von I1.3.
    J = [i for i in range(final) if i not in (8, 9, 10)]
    assert len(equations) == len(G)+len(J) and final not in G
    assert not any(-2 in k for p in equations for k in p)
    base = transform(equations)
    r0 = propose(base)
    # Nur die ausgehenden Beiträge der Vorgänger zum neuen Endgewicht
    # ändern sich. T selbst hat weder F- noch J-Gleichung.
    dw = H*sym(-2)
    w[final] += dw
    for i, j, num in relation(n, M)[1]:
        if j == final and i in J:
            equations[len(G)+J.index(i)] += Q(num, C)*(t[j]-t[i])*dw
    T = transform(equations)
    assert all(Poly({k: c for k, c in row.items() if -2 not in k}) == old
               for row, old in zip(T, base, strict=True))
    r = [max(a, b) for a, b in zip(propose(T), r0, strict=True)]
    # Die alte Box ist enthalten. Bei v=0 fällt der eindeutige
    # Fixpunkt der erweiterten Box daher mit dem alten zusammen.
    metrics = []
    for rows, radii in ((base, r0), (T, r)):
        assert min(radii) > 0
        for row, radius in zip(rows, radii, strict=True):
            a, b, c = bounds(row, radii)
            metrics.append(((a+b+c)/radius, (b+2*c)/radius))
    image, norm = (max(xs) for xs in zip(*metrics, strict=True))
    assert image < Q("0.8") and norm < Q("0.0192")
    slack = min(min(lo(w[i], r), 1-hi(w[i], r)) for i in range(n) if i not in Z)
    assert slack > Q("9e-8")
    # Bei 8,9,10 ist t[i] das Produkt aus Zeit und Gewicht.
    def den(i):
        return w[i] if i in (8, 9, 10) else Poly(1)
    gap = min(lo(t[j]*den(i)-t[i]*den(j), r)/(hi(den(i), r)*hi(den(j), r))
              for i, j in E)
    assert gap > Q("0.032")
    s = 2*n-51
    assert lo(w[16]-w[19], r) > 0 and hi(w[16], r) < Q(1, 8)
    assert lo(s*(w[19]-Q(".0252")*w[16]-Q(".005476")), r) > 0
    # Beweis der exakten Konstanz von t21 bei festem d und s.
    # Die fest vorgegebenen Zeiten sind unabhängig von w_T. Für 16,19,21
    # bestimmt F_j=0 mit dF_j/dt_j=2G_j ungleich null nacheinander die Uhr.
    fixed = set(range(n))-set(free)
    assert fixed == {0, 1, 2, *Z}
    assert all(all(set(k) <= {-1} for k in t[i]) for i in fixed)
    for j, sign in ((16, -1), (19, -1), (21, s)):
        assert {i for i, k in E if k == j} <= fixed
        assert lo(sign*G[j], r) > 0
        fixed.add(j)
    dz = tangent(T, r)
    report = []
    symbols = 30 if n == 25 else 3
    for j, (a, b), old_err in zip((16, 19), RANGES[n], ("2.2e-9", "5.3e-11"), strict=True):
        a, b = Q(a), Q(b)
        lower, upper = dz[free.index(n+j)]
        assert a < lower <= upper < b and a*b > 0
        # Halber Abstand der beiden Randlösungen als untere Schranke
        # des grössten Fehlers jedes unveränderten lokalen Einzelwertes.
        assert H*min(abs(a), abs(b)) > Q(old_err)
        # Bekannte d und s, unbekanntes Endgewicht. Die gesamte x-Spanne
        # übersteigt die Länge von symbols-1 Fehlerintervallen. Umgekehrt
        # genügen symbols gleiche Teilintervalle mit Antwort am Mittelpunkt.
        if j == 16:
            assert H*min(abs(a), abs(b)) > (symbols-1)*Q(old_err)
        assert H*max(abs(a), abs(b)) < symbols*Q(old_err)
        report.extend([lower, upper])
    print(mode, n, *(format(float(x), ".10g") for x in
                      [image, norm, slack, gap, *report]), flush=True)
    return equations, free, t, w, E, G, T, r


if __name__ == "__main__":
    print("Modus N Bild Norm Gewichtsrand Zeitabstand dx_min dx_max dy_min dy_max (Anzeige gerundet)")
    for mode in ("L", "B", "U"):
        for n in (25, 26):
            check(mode, n)
    print("PASS: sechs Boxen über |w_T - 2^-20| <= 2e-10, feste frühe Daten.")
    print("Minimale Zahl der Vorabmeldungen bei den zwei Fehlerschranken: N25 30, N26 3.")
