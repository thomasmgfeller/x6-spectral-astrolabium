#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Exakte Gegenrechnung zum Anhang Rampe.md. Nur Python-Standardbibliothek."""
import json
from fractions import Fraction as Q
from math import factorial


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def g(s, j):
    """j-te Ableitung des Polynoms g auf dem abgeschlossenen Schaltintervall."""
    return sum(a*(factorial(i)//factorial(i-j))*s**(i-j)
               for i, a in enumerate((35, -84, 70, -20), start=4))


def run():
    # Alle geprüften Polynomdifferenzen haben Grad höchstens 14, da g, chi,
    # b Grad <= 7 haben und höchstens zwei davon multipliziert werden.
    # An 15 verschiedenen rationalen Stellen verschwindend => identisch null.
    disc = [a*a - 4*256*c for a, c in ((30, 6), (60, 12))]
    check(disc == [-5244, -8688], "Diskriminanten")
    for i in range(15):
        s = Q(i, 14)
        x = s*(1-s)
        h, dh, ddh, dddh = (g(s, j) for j in range(4))
        chi, dchi = h+ddh/256, dh+dddh/256
        b, db = 2*chi-h, 2*dchi-dh
        check(dh == 140*x**3 and dddh == 840*x*(1-5*x), "Profil g")
        check(dchi == 140*x*(256*x*x-30*x+6)/256, "Anstieg chi")
        check(db == 140*x*(256*x*x-60*x+12)/256, "Anstieg b")
        # Normierung kappa=R=1. Die drei Gleichungen sind die Speicher-
        # beschleunigung, die Schalterbilanz und der Koeffizient von dF/eta.
        mass = Q(1, 64)
        u, du, ddu = h/2, dh/2, ddh/2
        check(mass*ddu+4*u == 2*chi, "Speicher")
        e = (chi-h/2)**2 + h*h/4 + dh*dh/512
        de = 2*(chi-h/2)*(dchi-dh/2) + h*dh/2 + dh*ddh/256
        check(de == b*dchi == 2*(chi-u)*dchi, "Schalter")
        check(chi*b == 2*chi*(chi-u), "Gewichtsregel")
        check(e == mass*du*du/2 + (chi-u)**2 + u*u, "Energiebilanz")
        if i in (0, 14):
            check(h == chi == b == chi*b == 2*e == s, "Werte am Rand")
            check(dh == ddh == dddh == dchi == db == 0, "Anschluss am Rand")
    return {"grad_hoechstens": 14, "rationale_stellen": 15,
            "diskriminanten": disc, "m_durch_kappa": "1/64",
            "vorrat_durch_kappa_R_quadrat": ["1/2", "0"],
            "gewicht_durch_eta": ["0", "1"]}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False))
