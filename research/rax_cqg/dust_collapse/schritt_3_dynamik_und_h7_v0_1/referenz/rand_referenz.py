"""Unabhängige numerische Referenz für den endlichen klassischen Staubballversuch.

Aufruf: python3 -B rand_referenz.py --schreiben
Standard: gespeicherte Referenzausgabe auf die ausgewiesene numerische Toleranz prüfen.
Getestet mit Python 3.12, NumPy 2.3.5 und SciPy 1.17.0.
Keine Projektmodule, analytische Kollapslösung oder integrierte Linsenformel.
"""
import argparse
import json
from math import cos, expm1, pi, sin, sqrt
from pathlib import Path

from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


DATEI = Path(__file__).with_name("Randreferenz.json")
MASSEN = (0.25, 1.0, 4.0)
T_B = 7 * (5 * sqrt(5) / 3) / 16
RATE = 256.0
STUFEN = {
    # Zeitknoten, Winkelknoten, maximale ODE-Schrittweite als Anteil von T_B, ODE-relTol.
    "grob": (4, 4, 1 / 4, 1e-8),
    "mittel": (12, 12, 1 / 12, 3e-11),
    "fein": (32, 28, 1 / 32, 1e-13),
}
REPLAY_TOL = 5e-11


def gauss(f, a, b, regel):
    k, w = regel
    mitte, halbe_breite = (a + b) / 2, (b - a) / 2
    return halbe_breite * sum(float(p) * f(mitte + halbe_breite * float(x))
                              for x, p in zip(k, w))


def raumanteil(h, regel):
    """Zylinderschalen aus den beiden punktweisen Kugeleinschlüssen integrieren."""
    if h <= 0:
        return 0.0
    if h >= 1:
        raise ValueError("Referenz für Fotoreichweite kleiner als Einheitsradius")

    def schnittwinkel(theta):
        # Der Querradius s=h sin(theta) erfüllt s<=h. Die Nordpolkugel mit
        # Radius h liefert z in [1-h cos(theta),1+h cos(theta)].
        s = h * sin(theta)
        ball_oben = sqrt(1 - s*s)
        # Differenz ball_oben - (1-h cos(theta)) stabil nahe am Schnitt.
        return h * cos(theta) - s*s / (1 + ball_oben)

    # Trennort aus den lokalen Oberflächengleichungen, ohne Linsenvolumen.
    grenze = brentq(schnittwinkel, 0, pi / 2, xtol=1e-15)

    def ring(theta):
        # Für h<1 ist der obere Kugelrand stets der obere Rand der Einheitskugel.
        # Die untere Begrenzung stammt von der um den Nordpol gelegten Kugel.
        s = h * sin(theta)
        hoehe = max(0.0, schnittwinkel(theta))
        return 2 * pi * s * hoehe * h * cos(theta)

    return gauss(ring, 0, grenze, regel) / (4 * pi / 3)


def referenz(masse, parameter):
    nz, nw, schritt, tol = parameter

    def ableitung(_t, zustand):
        radius, _eta = zustand
        return -sqrt(2 * masse / radius), 1 / radius

    ode = solve_ivp(ableitung, (0, T_B), (10.0, 0.0), method="DOP853",
                    dense_output=True, rtol=tol, atol=tol/100, max_step=T_B*schritt)
    if not ode.success:
        raise RuntimeError(ode.message)
    radius_b, eta_b = ode.y[:, -1]
    if not (0 < eta_b < 1):
        raise ValueError("Integrationsbereich überschritten")
    winkel = leggauss(nw)
    zeit = leggauss(nz)

    def integrand(t):
        radius, eta = ode.sol(t)
        if radius <= 0:
            raise ValueError("Singularität im Testfenster")
        return raumanteil(float(eta_b - eta), winkel)

    erwartung = RATE * masse * gauss(integrand, 0, T_B, zeit)
    return dict(Radius=float(radius_b), Intensitaetsintegral=erwartung,
                Record_Wahrscheinlichkeit=-expm1(-erwartung))


def lauf():
    result = {}
    for masse in MASSEN:
        werte = {name:referenz(masse, einst) for name, einst in STUFEN.items()}
        diff = {k:abs(werte["fein"][k] - werte["mittel"][k]) for k in werte["fein"]}
        if max(diff.values()) > 2e-11:
            raise ArithmeticError("Auflösungswechsel unzureichend konvergiert")
        result[str(masse)] = {
            "Aufloesungen": {a:{k:round(v, 12) for k,v in row.items()} for a,row in werte.items()},
            "Abstand_grob_fein": {k:round(abs(werte["grob"][k]-werte["fein"][k]), 12) for k in diff},
            "Abstand_mittel_fein_kleiner_2e_minus_11": True,
        }
    return {"Massen":result,"T_b":round(T_B,12),"Rate_pro_Masse_und_Eigenzeit":RATE,
            "Maximaler_absoluter_Replayfehler":REPLAY_TOL}


def vergleichen(soll, ist):
    if isinstance(soll, dict):
        assert soll.keys() == ist.keys()
        for key in soll:
            vergleichen(soll[key], ist[key])
    elif type(soll) is float:
        assert abs(soll - ist) <= REPLAY_TOL
    else:
        assert soll == ist


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Ohne Optimierung ausführen")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    ausgabe = lauf()
    if args.schreiben:
        DATEI.write_text(json.dumps(ausgabe, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
    else:
        vergleichen(json.loads(DATEI.read_bytes()), ausgabe)
        print("PASS · unabhängige ODE- und Volumenintegration")
