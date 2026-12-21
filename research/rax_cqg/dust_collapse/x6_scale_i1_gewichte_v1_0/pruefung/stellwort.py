# SPDX-License-Identifier: Apache-2.0
"""Lokale Stellwortprobe und gemeinsame Variation zweier unabhängiger Eingänge.

Aufruf: python3 -IBS stellwort.py ORDNER_MIT_intervall.py
Bei festen d, s und J0,J1,J2 variiert W=2049+DELTA_W*u nur an Ereignis 3.
Der Schnitt v=0 behält das vorgeschriebene Endgewicht 2^-20 bei.
Das volle Rechteck erlaubt zusätzlich w_T=2^-20+H*v, |u|,|v| <= 1.
Die Bedeutung von W als erst bei 3 gewählte Vorgabe ist eine Annahme.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Ohne Optimierung starten.")
root = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else Path(__file__).resolve().parent
sys.path.insert(0, str(root))
from intervall import (system, PARTS, relation, M, C, Z, Poly, sym, transform,
                       bounds, propose, lo, hi)

DELTA_W, H = Q(1, 100), Q(2, 10**10)
# Untere und obere Schranken für die beiden Ableitungen nach w_T.
RANGES = {25: (("324.83", "324.87"), ("5.5046", "5.5056")),
          26: (("-23.322", "-23.318"), ("-0.39520", "-0.39513"))}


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


def tangent(T, r, key, scale):
    """Am Fixpunkt gilt z=DT z + b für z=d(Korrektur)/d(Eingang).

    Die Selbstabbildung um z0 wird komponentenweise geprüft. Die Norm
    von DT ist bereits in der gewichteten Norm von r kleiner eins.
    """
    A = [[diff(p, j) for j in range(len(T))] for p in T]
    b = [diff(p, key)/scale for p in T]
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
    assert not any(min(k, default=0) < -1 for p in equations for k in p)
    # 3 ist jeweils mit 16, 19 und 21 unvergleichbar.
    assert all((3, i) not in E and (i, 3) not in E for i in (16, 19, 21))
    assert all((i, final) in E for i in (3, 16, 19, 21))
    base = transform(equations)
    r0 = propose(base)
    # Die Gleichung ist J3-S*(t3-19/6)+(W-2048)=0.
    equations[len(G)+J.index(3)] += DELTA_W*sym(-3)
    # Nur die ausgehenden Beiträge der Vorgänger zum neuen Endgewicht
    # ändern sich. T selbst hat weder F- noch J-Gleichung.
    dw = H*sym(-2)
    w[final] += dw
    for i, j, num in relation(n, M)[1]:
        if j == final and i in J:
            equations[len(G)+J.index(i)] += Q(num, C)*(t[j]-t[i])*dw
    T = transform(equations)
    assert all(Poly({k: c for k, c in row.items() if min(k, default=0) >= -1}) == old
               for row, old in zip(T, base, strict=True))
    r = [max(Q(9, 10)*a, b) for a, b in zip(propose(T), r0, strict=True)]
    # Die alte Box ist enthalten. Bei u=v=0 fällt der eindeutige
    # Fixpunkt der erweiterten Box daher mit dem alten zusammen.
    metrics = []
    for rows, radii in ((base, r0), (T, r)):
        assert min(radii) > 0
        for row, radius in zip(rows, radii, strict=True):
            a, b, c = bounds(row, radii)
            metrics.append(((a+b+c)/radius, (b+2*c)/radius))
    image, norm = (max(xs) for xs in zip(*metrics, strict=True))
    assert image < Q("0.89") and norm < Q("0.06")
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
    # Die fest vorgegebenen Zeiten sind unabhängig von W und w_T. Für 16,19,21
    # bestimmt F_j=0 mit dF_j/dt_j=2G_j ungleich null nacheinander die Uhr.
    fixed = set(range(n))-set(free)
    assert fixed == {0, 1, 2, *Z}
    assert all(all(set(k) <= {-1} for k in t[i]) for i in fixed)
    for j, sign in ((16, -1), (19, -1), (21, s)):
        assert {i for i, k in E if k == j} <= fixed
        assert lo(sign*G[j], r) > 0
        fixed.add(j)
    # Zwei Spalten der Jacobi-Matrix der Lösung, das Zentrum der
    # Feldbox hängt nur von d ab. Intervallgrenzen für alle sechs Boxen.
    dW, dT = tangent(T, r, -3, DELTA_W), tangent(T, r, -2, H)
    rows = [free.index(n+j) for j in (16, 19)]
    assert dW[free.index(3)][0] > 0
    limits = (("2.90e-6", "2.95e-6"), ("7.18e-8", "7.32e-8")) if mode == "B" else (
              ("3e-6", "3.06e-6"), ("7.44e-8", "7.60e-8"))
    symbols = 14 if mode == "B" else 15
    for i, j in enumerate(rows):
        a, b = map(Q, limits[i])
        p, q = map(Q, RANGES[n][i])
        assert a < dW[j][0] <= dW[j][1] < b
        assert p < dT[j][0] <= dT[j][1] < q
        # Feste d,s und festes Endgewicht. Genau symbols Nachrichten
        # genügen für die zwei früheren Zielgenauigkeiten. Untergrenze
        # allein aus der Spanne von y; obere Grenze durch gleich grosse
        # W-Intervalle mit Ausgabe der Antwort am Intervallmittelpunkt.
        error = Q("5.3e-11" if i else "2.2e-9")
        if i:
            assert DELTA_W*a > (symbols - 1)*error
        assert DELTA_W*b < symbols*error
    # Die Einträge der über ein Segment gemittelten Jacobi-Matrix liegen
    # in denselben Intervallen. Ihre Determinante ist bei N25 negativ,
    # bei N26 positiv. Injektivität gilt damit auf dem ganzen Rechteck.
    det = [a*d-b*c for a,b,c,d in product(
        map(Q, limits[0]), map(Q, RANGES[n][0]),
        map(Q, limits[1]), map(Q, RANGES[n][1]))]
    if n == 25:
        assert max(det) < -Q("6e-6")
    else:
        assert min(det) > Q("4e-7")
    xs = [image, norm, slack, gap, *dW[rows[0]], *dW[rows[1]], min(det), max(det)]
    print(mode, n, *(format(float(x), ".10g") for x in xs), flush=True)
    return equations, free, t, w, E, G, T, r


if __name__ == "__main__":
    print("Modus N Bild Norm Gewichtsrand Zeitabstand dx/dW dy/dW det (Anzeige gerundet)")
    for mode in ("L", "B", "U"):
        for n in (25, 26):
            check(mode, n)
    print("PASS: sechs Boxen, |W-2049| <= 0.01, |w_T - 2^-20| <= 2e-10.")
    print("Injektiv in beiden Parametern. Bei festem w_T minimale Zahl der Vorabmeldungen für W: B 14, L/U 15.")
