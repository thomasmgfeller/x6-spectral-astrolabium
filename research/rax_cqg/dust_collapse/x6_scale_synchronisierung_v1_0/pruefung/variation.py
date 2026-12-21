# SPDX-License-Identifier: Apache-2.0
"""Lokale rationale Prüfungen der Vorzone A, B und C.

Die gegebene Bahn liefert Lage, Geschwindigkeit und Beschleunigung. Erst
danach werden Lage und Geschwindigkeit für jede Variation unabhängig gesetzt.
Jet aus der Studie #587 speichert Wert, Zeit, Variation und Mischableitung.
"""
from fractions import Fraction as F
from itertools import product
from mechanik import Jet, shape, tj


def fenster(z):
    return shape(16*(z+F(3, 4)))[0] - shape(32*(z+F(1, 16)))[0]


def begrenzt(b):
    # In einer offenen Umgebung von null ist der Faktor konstant eins.
    betrag = b if b.v >= 0 else -b
    return b*(1-shape(32*betrag-1)[0])


def lag(modell, q, v, fehler=None):
    u, z, r = q[:3]
    du, dz, dr = v[:3]
    chi = fenster(z)
    hu = 4*shape(4*u+1)[1]
    if modell == "A":
        D = z+F(1, 8)-u+4*(r-4-u)
        w = hu*chi*D*du
        faktor = F(-1, 4) if fehler == "A_Vorzeichen" else F(1, 4)
        return 2*du**2 + (dz-w)**2/2 + 2*(dr+faktor*w)**2

    b, db = q[3], v[3]
    ku = 4*shape(4*u+2)[1]
    d = ku*chi*(r-4-u)
    if fehler == "B_ohne_Kopie":
        d = 0
    if modell == "B":
        a = -hu*chi*b
        zusatz = 0 if fehler == "B_ohne_Zusatz" else 4*a*du
    elif modell == "C":
        a = -hu*chi*(b if fehler == "C_ohne_Grenze" else begrenzt(b))
        zusatz = 2*a*du**2 if fehler == "C_ohne_Potential" else 2*a*(du**2+1)
    else:
        raise ValueError(modell)
    return 2*du**2 + dz**2/2 + 2*(dr-a*du)**2 + (db-d*du)**2/2 + zusatz


def bahn(modell, zeit, delta, eps):
    u = tj(zeit, 1)
    h = shape(4*u+1)[0]
    z = u-F(1, 8)+eps
    r = 4+u+(1-h)*delta
    if modell == "A":
        assert eps == 0
        return [u, z+4*h*delta, r]
    return [u, z, r, shape(4*u+2)[0]*delta]


def probe(modell, zeit, delta, eps, fehler=None):
    x = bahn(modell, zeit, delta, eps)

    def variation(i, impuls):
        q = [Jet(w.v, w.t, int(j == i and not impuls)) for j, w in enumerate(x)]
        v = [Jet(w.t, w.tp, int(j == i and impuls)) for j, w in enumerate(x)]
        return lag(modell, q, v, fehler)

    n = len(x)
    mom = [variation(i, True) for i in range(n)]
    p = [w.p for w in mom]
    E = sum(p[i]*x[i].t for i in range(n)) - mom[0].v
    el = [mom[i].tp-variation(i, False).p for i in range(n)]
    assert not any(el), ("EL", modell, zeit, delta, eps, el)
    assert p == [4, 1, 4, 0][:n], ("Impulse", modell, p)
    assert E == F(9, 2), ("Energie", modell, E)
    if F(-1, 2) <= zeit <= 0:
        assert fenster(x[1]).v == 1
    if modell == "A":
        assert x[1].t >= F(29, 64) and x[2].t >= 1-F(35, 256)
    if zeit <= F(-1, 2) or zeit >= 0:
        aus = zeit >= 0
        z = zeit-F(1, 8)+eps+(4*delta if aus and modell == "A" else 0)
        r = 4+zeit+(0 if aus else delta)
        soll = [(zeit, 1, 0), (z, 1, 0), (r, 1, 0)]
        if modell != "A":
            soll.append((delta if aus else 0, 0, 0))
        assert [(w.v, w.t, w.tp) for w in x] == soll
    return n


def richtung_c(b, fehler=None):
    """Zweite Geschwindigkeitsvariation bei maximalem h_u und d=0.

    In der gewählten Richtung verschwinden die drei bewegten Quadrate.
    Die verbleibende Krümmung ist 4(1+a). Die Testwerte für b dürfen
    ausserhalb der präparierten Familie liegen.
    """
    q = [Jet(F(-1, 8)), Jet(F(-1, 4)), Jet(4), Jet(b)]
    a = -F(35, 4)*(b if fehler == "C_ohne_Grenze" else begrenzt(q[3]).v)
    v = [Jet(0, w, w) for w in (1, 0, a, 0)]
    wert = lag("C", q, v, fehler).tp
    assert wert == 4*(1+a)
    return wert


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne Python-Optimierung starten.")
    # Beide Zeitrampen samt Nähten, räumliche Fensterränder und Übergänge.
    zeiten = sorted({F(i, 16) for i in range(-12, 5)}
                    | {F(-19, 32), F(5, 64), F(3, 32)})
    da = [F(i, 128) for i in (-2, -1, 0, 1, 2)]
    db = [F(-12), F(-1, 32), F(0), F(1, 32), F(12)]
    dc = [F(i, 64) for i in (-2, -1, 0, 1, 2)]
    lage = [F(-1, 16), F(0), F(1, 16)]
    result = {}
    for modell, phasen, flug in [("A", da, [F(0)]), ("B", db, lage), ("C", dc, lage)]:
        n = zeilen = 0
        for t, delta, eps in product(zeiten, phasen, flug):
            zeilen += probe(modell, t, delta, eps)
            n += 1
        result[modell] = dict(Zustaende=n, EL_Zeilen=zeilen, Impulse=zeilen, Energien=n,
                              Phasen=list(map(str, phasen)), Flugfehler=list(map(str, flug)))

    for z, wert in [(F(-3, 4), 0), (F(-11, 16), 1), (F(-1, 16), 1), (F(-1, 32), 0)]:
        w = fenster(tj(z, 1))
        assert (w.v, w.t, w.tp) == (wert, 0, 0)
    for i in (-4, -2, 0, 2, 4):
        b = F(i, 64)
        w = begrenzt(tj(b, 1))
        ziel = (b, 1, 0) if abs(i) <= 2 else (0, 0, 0)
        assert (w.v, w.t, w.tp) == ziel
    werte = [richtung_c(F(i, 64)) for i in (-64, -4, -3, -2, 0, 2, 3, 4, 64)]
    assert min(werte) >= 4*F(29, 64)

    negativ = []
    for fehler, t in [("A_Vorzeichen", F(-3, 16)), ("B_ohne_Kopie", F(-7, 16)),
                      ("B_ohne_Zusatz", F(-3, 16)), ("C_ohne_Potential", F(-3, 16))]:
        try:
            probe(fehler[0], t, F(1, 64), F(0), fehler)
        except AssertionError as exc:
            if not exc.args or exc.args[0][0] != "EL":
                raise
            negativ.append(dict(Fehler=fehler, erkannt_durch="EL"))
        else:
            raise AssertionError(fehler)
    assert richtung_c(F(1), "C_ohne_Grenze") < 0
    negativ.append(dict(Fehler="C_ohne_Grenze", erkannt_durch="negative kinetische Richtung"))
    return dict(Modelle=result, Zeiten=list(map(str, zeiten)), Fensterraender=4,
                Begrenzungsproben=5, Kinetikproben_C=len(werte), Gegenproben=negativ)
