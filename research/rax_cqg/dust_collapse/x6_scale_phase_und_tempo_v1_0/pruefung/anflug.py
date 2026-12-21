# SPDX-License-Identifier: Apache-2.0
"""Lokale rationale Prüfung der Flugkorrektur vor dem räumlichen Kontakt.

Reihenfolge (u, z, b). Der Schalter ist genau einmal enthalten. Der freie
Zeiger und das übrige Gerät gehören nicht zur hier geprüften Teilenergie.
Jet aus #587 speichert Wert, Zeitableitung, Variation und Mischableitung.
"""
from fractions import Fraction as F
from itertools import product
from mechanik import Jet, shape, tj

RATE = F(32, 5)
START, MITTE, ENDE = F(-1), F(-27, 32), F(-11, 16)


def fenster(z):
    return shape(32*z+39)[0] - shape(32*z+26)[0]


def speicher(b):
    betrag = b if b.v >= 0 else -b
    return b*(1-shape(16*betrag-1)[0])


def koeffizienten(q, fehler=None):
    u, z, b = q
    chi = fenster(z)
    ku = RATE*shape((u-START)*RATE)[1]
    hu = RATE*shape((u-MITTE)*RATE)[1]
    a = -hu*chi*(b if fehler == "ohne_Begrenzung" else speicher(b))
    d = ku*chi*(z+F(1, 8)-u)
    return a, Jet(0) if fehler == "ohne_Kopie" else d


def lag(q, v, fehler=None):
    du, dz, db = v
    a, d = koeffizienten(q, fehler)
    zusatz = a*(du**2 + int(fehler != "ohne_Potential"))/2
    return 2*du**2 + (dz-a*du)**2/2 + (db-d*du)**2/2 + zusatz


def bahn(zeit, eps):
    u = tj(zeit, 1)
    k = shape((u-START)*RATE)[0]
    h = shape((u-MITTE)*RATE)[0]
    return [u, u-F(1, 8)+(1-h)*eps, k*eps]


def auswertung(x, fehler=None):
    # Unabhängige Lage- und Geschwindigkeitsvariationen vor der Auswertung
    # auf der Sollbahn. Die Zeitrichtung enthält auch die Beschleunigung.
    def var(i, impuls):
        q = [Jet(w.v, w.t, int(j == i and not impuls)) for j, w in enumerate(x)]
        v = [Jet(w.t, w.tp, int(j == i and impuls)) for j, w in enumerate(x)]
        return lag(q, v, fehler)

    momente = [var(i, True) for i in range(3)]
    p = [m.p for m in momente]
    el = [momente[i].tp-var(i, False).p for i in range(3)]
    energie = sum(w.t*m for w, m in zip(x, p, strict=True)) - momente[0].v
    return el, p, energie


def kinetik(zeit, ort, lage, fehler=None):
    """Halbe Geschwindigkeitsquadrate mit Hesse-Matrix in (du,dz,db)."""
    q = [Jet(w) for w in (zeit, ort, lage)]
    a, d = (w.v for w in koeffizienten(q, fehler))

    def h(i, j):
        v = [Jet(0, int(n == i), int(n == j)) for n in range(3)]
        return lag(q, v, fehler).tp

    c, f, g, r, s, t = [h(i, j) for i in range(3) for j in range(i, 3)]
    assert (c, f, g, r, s, t) == (4+a+a*a+d*d, -a, -d, 1, 0, 1)
    hauptminoren = (c, c*r-f*f, c*(r*t-s*s)-f*(f*t-s*g)+g*(f*s-r*g))
    assert hauptminoren == (4+a+a*a+d*d, 4+a+d*d, 4+a)
    return hauptminoren


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne Python-Optimierung starten.")
    zeiten = [START+F(i, 128) for i in range(-4, 45)]
    fehlerwerte = [F(i, 64) for i in range(-4, 5)]
    tempo, n, im_fenster = [], 0, 0
    for zeit, eps in product(zeiten, fehlerwerte):
        x = bahn(zeit, eps)
        u, z, b = x
        el, p, E = auswertung(x)
        assert el == [0, 0, 0], (zeit, eps, el)
        assert p == [4, 1, 0] and E == F(5, 2)
        if START <= zeit <= ENDE:
            assert F(-19, 16) <= z.v <= F(-13, 16) and fenster(z).v == 1
            im_fenster += 1
        if zeit <= START or zeit >= ENDE:
            vorher = zeit <= START
            assert (z.v, z.t, z.tp) == (zeit-F(1, 8)+(eps if vorher else 0), 1, 0)
            assert (b.v, b.t, b.tp) == (0 if vorher else eps, 0, 0)
        assert abs(koeffizienten(x)[0].v) <= F(7, 8)
        tempo.append(z.t)
        n += 1
    assert (min(tempo), max(tempo)) == (F(1, 8), F(15, 8))

    # Übergänge bis zur zweiten Ableitung, einschliesslich der Sättigung.
    for i, wert in [(-39, 0), (-38, 1), (-26, 1), (-25, 0)]:
        w = fenster(tj(F(i, 32), 1))
        assert (w.v, w.t, w.tp) == (wert, 0, 0)
    for i in (-2, -1, 0, 1, 2):
        b = F(i, 16)
        w = speicher(tj(b, 1))
        assert (w.v, w.t, w.tp) == ((b, 1, 0) if abs(i) <= 1 else (0, 0, 0))

    # g'(x)=140[x(1-x)]³ auf [0,1]. Aus x(1-x) <= 1/4 und
    # |S| <= 1/8 folgt für alle Lagen 4+a >= 9/4. Die Proben unten
    # testen die zugehörige Hesse-Matrix auch abseits der Sollbahn.
    grenze = 4-RATE*140*F(1, 4)**3*F(1, 8)
    assert grenze == F(9, 4)
    p1, p2 = (START+MITTE)/2, (MITTE+ENDE)/2
    m = 0
    for zeit, ort, lage in product((p1, p2), (F(-77, 64), F(-1), F(-51, 64)),
                                    (F(i, 32) for i in (-32, -4, -3, -2, 0, 2, 3, 4, 32))):
        assert min(kinetik(zeit, ort, lage)) >= grenze
        m += 1

    negativ = []
    for fehler, zeit in [("ohne_Kopie", (p1+START)/2), ("ohne_Potential", p2)]:
        el, _, _ = auswertung(bahn(zeit, F(1, 16)), fehler)
        assert any(el), fehler
        negativ.append(dict(Fehler=fehler, EL_Rest=list(map(str, el))))
    det = kinetik(p2, -1, 1, "ohne_Begrenzung")[-1]
    assert det == -10
    negativ.append(dict(Fehler="ohne_Begrenzung", Determinante=str(det)))
    # Dieselbe Sollformel mit einem zu grossen Flugfehler ist keine Lösung.
    x = bahn(p2, F(3, 32))
    el, p, _ = auswertung(x)
    assert any(el) and p[1] == F(11, 32) and x[1].t == F(-5, 16)
    negativ.append(dict(Fehler="Versatz_3/32", Flugimpuls=str(p[1]),
                         Flugtempo=str(x[1].t), EL_Rest=list(map(str, el))))

    return dict(Zustaende=n, Zeiten=len(zeiten), Flugfehler=list(map(str, fehlerwerte)),
                Im_Zeitfenster=im_fenster, EL_Zeilen=3*n, Impulse=3*n, Energien=n,
                P_u_z_b=[4, 1, 0], Teilenergie="5/2",
                Flugtempo=[str(min(tempo)), str(max(tempo))],
                Fensterraender=4, Begrenzungsproben=5, Hesse_Matrizen=m,
                Hauptminoren_je_Matrix=3, Globale_Untergrenze=str(grenze),
                Gegenproben=negativ)
