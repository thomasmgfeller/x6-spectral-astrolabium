# SPDX-License-Identifier: Apache-2.0
"""Lokale Zentrierung des Einzelkanals. Rationale Prüfung in S1-Zeiteinheiten.

F0 ersetzt im Leserpolynom beide Quellzeiten durch ihr gegenwärtiges
Mittel m und beide Leserwerte durch 1−ε/2. Die kleinere positive
Nullstelle a ist der Abstand zum Mittel. Verwendet werden nur Daten der
Vergangenheit des Lesers. F16 kontrolliert die gelieferte Trägerzeit,
ersetzt diese aber nicht bei der Variation. Für die glatte Stufe um a
werden nur ihre konstanten Bereiche zertifiziert.
"""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json

EPS, R = Q("1e-11"), Q("1e-64")
H = Q(1) * EPS**2  # Halbbreite in einer S1-Modellzeiteinheit


def _intervall(terme, y, ableitung=False):
    """Einschluss von 19 + Σ c(y+u)² oder seiner Ableitung, l ≤ u ≤ r."""
    lo = hi = Q(0 if ableitung else 19)
    for c, l, r in terme:
        a, b = y+l, y+r
        assert a <= b
        if ableitung:
            werte = (2*c*a, 2*c*b)
        else:
            werte = (c*a*a, c*b*b) + ((0,) if a <= 0 <= b else ())
        lo += min(werte)
        hi += max(werte)
    return lo, hi


def _wurzel(terme, l, r, stellen):
    """Strikte Vorzeichen für sämtliche Parameter auf einem gemeinsamen Raster."""
    d = 10**stellen
    a, b = int(l*d), int(r*d)
    assert Q(a, d) == l and Q(b, d) == r
    # Die Ableitung ist affin. Beide Randwerte kontrollieren das ganze Intervall.
    assert max(_intervall(terme, y, True)[1] for y in (l, r)) < 0
    while b-a > 1:
        k = (a+b)//2
        unten, oben = _intervall(terme, Q(k, d))
        if unten > 0:
            a = k
        else:
            assert oben < 0
            b = k
    assert _intervall(terme, Q(a, d))[0] > 0 > _intervall(terme, Q(b, d))[1]
    return Q(a, d), Q(b, d)


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne -O oder -OO ausführen.")
    root = Path(__file__).resolve().parent / "quellen"
    raw = (root / "Zeugen.json").read_bytes()
    assert sha256(raw).hexdigest() == "2047293cea1892d5f41bfb3bb67708f594993819d59d12d0f99ee2269cc78ce0"
    rows = json.loads(raw)
    assert len(rows) == 22 and {r["n"] for r in rows} == {25, 26}
    ts = [[Q(k, 10**72) for k in r["center"][:r["n"]]] for r in rows]
    # Gemeinsame Hülle, einschliesslich des Radius aller S1-Boxen.
    def hull(values):
        return min(values)-R, max(values)+R
    t = {i: hull([u[i] for u in ts]) for i in (0, 1, 2, 15, 16)}
    ml, mr = hull([(u[17]+u[20])/2 for u in ts])
    f16 = [(c, -t[i][1], -t[i][0]) for i, c in
           ((0, -8), (1, 16), (2, -9), (15, 1-EPS))]
    assert sum(c for c, _, _ in f16) == -EPS and 3 < t[15][0] < t[15][1] < 4
    assert _intervall(f16, Q(3), True)[1] < Q("-1.9997")
    assert _intervall(f16, Q(4))[0] > 0
    vl, vr = _wurzel(f16, Q(3), Q(5), 48)
    assert vl < t[16][0] <= t[16][1] < vr
    # F0(y) am Testzeitpunkt m+y, mit der tatsächlich vorliegenden Zeit t16.
    f0 = [(c, ml-t[i][1], mr-t[i][0]) for i, c in
          ((1, -8), (2, 16), (15, -9), (16, 1-EPS))]
    f0.append((2-EPS, Q(0), Q(0)))
    assert sum(c for c, _, _ in f0) == 2-2*EPS and ml > vr
    al, ar = _wurzel(f0, Q(0), Q(1, 5), 40)
    assert _intervall(f0, ar, True)[1] < Q("-1.419")
    abstand = []
    for u in ts:
        # Beide Zeitdifferenzen schwanken jeweils um höchstens 2R.
        abstand.extend((u[18]-u[17]-2*R-ar-H, al-H-(u[18]-u[20]+2*R)))
    assert min(abstand) > Q("2.1661e-21")
    def dez(x):
        n = x * 10**72
        assert n.denominator == 1 and n > 0
        a, b = divmod(n.numerator, 10**72)
        return f"{a}.{b:072d}".rstrip("0")
    return {"boxen": len(ts), "ungleichungen": len(abstand),
            "F16_wurzel": [dez(vl), dez(vr)], "F0_wurzel": [dez(al), dez(ar)],
            "halbbreite": dez(H), "boxradius": dez(R),
            "mindestabstand_untere_schranke": dez(min(abstand))}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False))
