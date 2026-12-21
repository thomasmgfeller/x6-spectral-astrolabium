# SPDX-License-Identifier: Apache-2.0
"""Rationale Prüfung der räumlichen Taktübergabe in festen Messachsen.

Reihenfolge (u,z,a), bei Wiederverwendung der W0-Achse (u,z,V_R).
Dann gilt a=−V_R−9 und P_a=−P_R. Der freie Rechenzeiger A entspricht
dem ankommenden Wert dieser Achse. Lage- und Tempofehler bleiben erlaubt.
Die Kinetik zählt Schalter, Flug und benutzte Zeigerachse je einmal.
"""
from fractions import Fraction as F
from itertools import product
from mechanik import Jet, shape, tj

Z0 = F(5, 4)
Z1 = F(9, 4)


def vorwaerts(frei, w0):
    U, z, A = frei
    j = shape(z-Z0)[0]
    u = 2+(1-j)*(U-2)+j*(A-2)
    a = 2-j*(U-2)+(1-j)*(A-2)
    return [u, z, -a-9 if w0 else a]


def lag(q, vel, w0, fehler=None):
    """Inverse Geschwindigkeiten aus den tatsächlichen Lagen und Tempi."""
    u, z, a = q
    du, dz, da = vel
    if w0:
        a, da = -a-9, -da
        if fehler == "falsche_W0_Lage":
            a += 9
    j, jp = shape(z-Z0)
    m = 1-j
    d = m**2+j**2
    # U−2 und A−2 in den Messachsen.
    x = (m*(u-2)-j*(a-2))/d
    y = (j*(u-2)+m*(a-2))/d
    dj = jp*dz
    if fehler == "ohne_Ortsableitung":
        dj = Jet(0)
    if fehler == "festes_Flugtempo":
        dj = jp
    b = du-dj*(y-x)
    c = da+dj*(x+y)
    # MᵀM=dI. Das Weglassen von d würde eine orthogonale Drehung voraussetzen.
    return dz**2/2+2*(b**2+c**2)/(1 if fehler == "ohne_Determinante" else d)


def variationen(x, w0, fehler=None):
    """Zuerst unabhängig variieren, anschliessend entlang der Bahn auswerten."""
    def auswerten(k, impuls):
        q = [Jet(w.v, w.t, int(i == k and not impuls)) for i, w in enumerate(x)]
        v = [Jet(w.t, w.tp, int(i == k and impuls)) for i, w in enumerate(x)]
        return lag(q, v, w0, fehler)
    V = [auswerten(k, True) for k in range(3)]
    P = [val.p for val in V]
    dP = [val.tp for val in V]
    el = [dP[k]-auswerten(k, False).p for k in range(3)]
    H = sum(p*w.t for p, w in zip(P, x, strict=True))-V[0].v
    return el, P, dP, H


def kovektor(frei, p, w0):
    """Impuls- bzw. Krafttransformation aus der kanonischen Einsform."""
    U, z, A = frei
    j, jp = shape(z-Z0)
    m = 1-j
    d = m**2+j**2
    pu = (m*p[0]+j*p[2])/d
    pa = (-j*p[0]+m*p[2])/d
    pz = p[1]-jp*((A-U)*pu+(4-U-A)*pa)
    return [pu, pz, -pa if w0 else pa]


def symplektisch(frei, p, w0):
    """Sechs unabhängige Variationen, inklusive z und seinem Impuls."""
    phase = [w.v for w in frei]+p
    spalten = []
    for i in range(6):
        f = [Jet(w, 0, int(i == k)) for k, w in enumerate(phase)]
        q = vorwaerts(f[:3], w0)
        P = kovektor(f[:3], f[3:], w0)
        assert sum(v.v*y.p for v, y in zip(P, q, strict=True)) == (p[i] if i < 3 else 0)
        spalten.append([w.p for w in q+P])
    for i, x in enumerate(spalten):
        for k in range(i+1, 6):
            y = spalten[k]
            assert sum(x[j]*y[j+3]-x[j+3]*y[j] for j in range(3)) == int(k == i+3)


def bahn(z, w, eta, phi, p, chi, r):
    T = (z+F(1, 8)-eta)/w
    return [tj(phi+(1+p)*T, 1+p), tj(z, w), tj(chi+(1+r)*T, 1+r)]


def probe(frei, w0):
    x = vorwaerts(frei, w0)
    el, P, dP, H = variationen(x, w0)
    U, z, A = frei
    p = [4*U.t, z.t, 4*A.t]
    assert not any(el), (w0, frei[1].v, el)
    assert P == [w.v for w in kovektor(frei, p, w0)]
    assert H == 2*U.t**2+z.t**2/2+2*A.t**2
    j = shape(z-Z0)[0].v
    assert (1-j)**2+j*j >= F(1, 2)
    assert x[0].t > F(11, 16)
    if z.v <= Z0 or z.v >= Z1:
        aus = z.v >= Z1
        u, a = (A, 4-U) if aus else (U, A)
        ziel = [u, z, -a-9 if w0 else a]
        assert [(q.v, q.t, q.tp) for q in x] == [(q.v, q.t, 0) for q in ziel]
        assert P == [4*x[0].t, z.t, 4*x[2].t] and not any(dP)
    kanonisch = max(map(abs, dP))
    traegheit = max(4*abs(x[0].tp), abs(x[1].tp), 4*abs(x[2].tp))
    assert kanonisch < 1250 and traegheit < 124
    return kanonisch, traegheit, x[0].t, P[1] != z.t


def restkraefte(w0):
    """Gegenkontrolle auch auf gekrümmten Bahnen mit nichtverschwindendem Rest."""
    for i in range(17):
        frei = [tj(F(7, 4), F(11, 13), F(-2, 7)),
                tj(Z0+F(i, 16), F(7, 8), F(5, 12)),
                tj(F(12, 5), F(17, 15), F(1, 9))]
        x = vorwaerts(frei, w0)
        el = variationen(x, w0)[0]
        ziel = kovektor(frei, [4*frei[0].tp, frei[1].tp, 4*frei[2].tp], w0)
        assert any(el) and el == [w.v for w in ziel]
        symplektisch(frei, [4*frei[0].t, frei[1].t, 4*frei[2].t], w0)
    return 17


def gegenproben():
    frei = bahn(F(13, 8), F(9, 8), F(1, 16),
                F(1, 64), F(-1, 64), F(0), F(0))
    aus = []
    for w0, name in [(False, "ohne_Ortsableitung"), (False, "ohne_Determinante"),
                     (False, "festes_Flugtempo"), (True, "falsche_W0_Lage")]:
        x = vorwaerts(frei, w0)
        el = variationen(x, w0, name)[0]
        assert any(el), name
        aus.append(dict(Fehler=name, EL_Rest=list(map(str, el))))
    return aus


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne Python-Optimierung starten.")
    tempo = (F(7, 8), F(1), F(9, 8))
    ort = (F(-71, 1000), F(0), F(1, 16))
    # Altes W0 mit korrektem Stand bzw. frei fortgesetztem Fehlerpaar.
    fehler = [tuple(F(i, 64) for i in tupel) for tupel in (
        (0, 0, 0, 0), (1, 1, 0, 0), (-1, -1, 0, 0),
        (1, 1, -1, -1), (-1, -1, 1, 1), (1, -1, -1, 1))]
    ergebnis = {}
    gesamt = referenzen = 0
    for w0 in (False, True):
        n = rand = innen = pz = 0
        kraft = traegheit = F(0)
        kleinstes_tempo = F(2)
        for i, w, eta, daten in product(range(-1, 18), tempo, ort, fehler):
            z = Z0+F(i, 16)
            frei = bahn(z, w, eta, *daten)
            k, m, du, abweichung = probe(frei, w0)
            n += 1
            rand += int(z == Z0 or z == Z1)
            innen += int(Z0 < z < Z1)
            pz += int(abweichung)
            kraft, traegheit = max(kraft, k), max(traegheit, m)
            kleinstes_tempo = min(kleinstes_tempo, du)
        ergebnis["W0" if w0 else "Zusatzachse"] = dict(
            Zustaende=n, Innen=innen, Rand=rand, Aussen=n-innen-rand,
            Flugimpuls_ungleich_w=pz, Max_Kanonische_Kraft_Raster=str(kraft),
            Max_Traegheitskraft_Raster=str(traegheit), Min_Schaltertempo_Raster=str(kleinstes_tempo))
        gesamt += n
        referenzen += restkraefte(w0)
    return dict(Zustaende=gesamt, EL_Zeilen=3*gesamt, Impulse=3*gesamt, Energien=gesamt,
                Varianten=ergebnis, Restkraftproben=referenzen, Restkraftzeilen=3*referenzen,
                Symplektische_Matrizen=referenzen, Symplektische_Paarungen=15*referenzen,
                Flugtempo=list(map(str, tempo)), Flugversatz=list(map(str, ort)),
                Reihenfolge_Fehler=["phi", "p", "chi", "r"],
                Fehlerwerte=[list(map(str, eintrag)) for eintrag in fehler],
                Gegenproben=gegenproben())


if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2, sort_keys=True))
