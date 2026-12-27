#!/usr/bin/env python3
"""X6-SCALE | Interne Nachrechnung der Kettenschranke, 27.12.2026.

Grundlage https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d9e5373e73af1662c691275ababfe6ee69ca74a9/research/rax_cqg/dust_collapse/x6_scale_n61_n65_v1_0/pruefung
Python 3.8 oder neuer. Kein Netzwerk, keine externen Pakete.
Die Ganzzahlrechnung prüft Identitäten. Der Schluss auf unendliche
Folgen steht im begleitenden Beweis. Die Eingaben sind normierte Lücken.
"""

from fractions import Fraction
from itertools import product
from math import sqrt

DEN = 114829656


def f(a, b, c, d):
    """Negatives D aus N61, geteilt durch das Quadrat der Referenzlücke."""
    return -a**2 + 9*(a+b)**2 - 16*(a+b+c)**2 + 8*(a+b+c+d)**2


def S_num(a, b, c, d):
    """Zähler der 33 gewichteten Quadrate. Alle Faktoren sind nichtnegativ
    auf dem nichtnegativen Orthanten. Die Reihenfolge folgt der Tabelle.
    """
    return (
          239941188*(b**2 - b*c - b*d + d)**2
        + 257682258*(a**2 - 2*a*b + 2*a*c - b**2 + 2*b*c - b*d + c**2 - 2*c*d - d**2 + d)**2
        + 685117620*(a*c + b**2 - b*c - b*d)**2
        + 692712294*(a*b - 2*a*c + a*d + a + b*d + c**2 - 2*c*d - d)**2
        + 809179410*(-a*c + a*d - b**2 + 2*b*c - d)**2
        + 845939460*(a**2 - a*b - a*d + b*d)**2
        + 920166546*(a*b - a*c + a*d - a)**2
        + 965886399*(a**2 - a*b + a*c - a*d)**2
        + 1517658429*(a**2 - a*b - a*c + a*d)**2
        + 1758452100*(a*d + b**2 - b*c - d)**2
        + 2687653086*(a*c + c**2 - c*d - c)**2
        + 3579756606*(a*b - a*c - c**2 + c*d)**2
        + 20048422374*(a*c - a*d - b*c + b*d)**2
        + 1401561228*a*(a - 2*b - d + 2)**2
        + 53713524348*a*(d - 1)**2
        + 324726060*a*b*(5*b - 4*c + d - 2)**2
        + 589622760*a*b*(a - 2*b - 2*c + 2*d + 1)**2
        + 4043352222*a*b*(b - 2*c + d)**2
        + 87977957862*a*b*(c - d)**2
        + 205138986*a*c*(2*b + c - 2*d - 1)**2
        + 1150572222*a*c*(a - b + c - 2*d + 1)**2
        + 1391689796*a*c*(a - b - 2*c + 2*d)**2
        + 1627457247*a*c*(b - 2*c + 1)**2
        + 2277348417*a*c*(b - 2*c + 2*d - 1)**2
        + 2539855102*a*c*(-a + b - c + d)**2
        + 22401171966*a*c*(c - d)**2
        + 588334860*a*d*(a - 2*c + 2*d - 1)**2
        + 1783843932*a*d*(b - c + 2*d - 2)**2
        + 19907676768*a*d*(d - 1)**2
        + 41639920638*b*c*(c - d)**2
        + 186737364*d*(2*a + b + d - 4)**2
        + 376661796*d*(a + b + c + 2*d - 5)**2
        + 2795724912*d*(a + d - 2)**2
    )


def R(a, b, c, d):
    x = f(a, b, c, d)
    return DEN*(x*x - 57*x + 722*a) - S_num(a, b, c, d)


def G_num(a, b, c):
    return R(a, b, c, 0) + R(b, c, 0, 0) + R(c, 0, 0, 0)


def K(a, b, c):
    return -a*a - 8*c*c - 16*a*c - 16*b*c


def check():
    # Grad in jeder Variablen höchstens vier. Fünf verschiedene Werte
    # je Achse reichen für eine Polynomidentität über den reellen Zahlen.
    cases = 0
    for a, b, c, d in product(range(5), repeat=4):
        if R(a, b, c, d) != G_num(a, b, c) - G_num(b, c, d):
            raise ArithmeticError("Zertifikat", a, b, c, d)
        if f(a, b, c, d) != a*a+2*a*b+16*a*d+K(a,b,c)-K(b,c,d):
            raise ArithmeticError("Randterm", a, b, c, d)
        if S_num(a,b,c,d) < 0:
            raise ArithmeticError("Quadratsumme", a, b, c, d)
        cases += 1

    H = Fraction(19, 3528)
    ell2 = 531/(57*H)
    C = ell2*531/(57*4096)
    maximum2 = (722*C)**2/ell2
    if maximum2 != Fraction(2445447753, 524288):
        raise ArithmeticError("Normierung")
    if f(1,1,1,1) != 19 or S_num(1,1,1,1) != 0:
        raise ArithmeticError("Gleichheit")
    if cases != 625 or DEN <= 0:
        raise ArithmeticError("Prüfumfang")
    print("PASS | Zwei Polynomidentitäten auf jeweils", cases, "Stützstellen.")
    print("PASS | P_max^2 =", maximum2, "| P_max gerundet =", round(sqrt(maximum2), 8))
    print("Der Test prüft Algebra und Normierung. Für die Reichweite gilt der Beweis.")


if __name__ == "__main__":
    check()
