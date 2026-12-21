# SPDX-License-Identifier: Apache-2.0
"""Rationale Prüfung des räumlichen Tauschs von drei laufenden Achsen.

Freie Koordinaten (U,H,A,z), physische Koordinaten (u,h,a,z). Beide
Zeigerstände H und h sind relativ zum jeweils festen Termin gemessen.
Der Flug trägt Masse eins, die drei übrigen Achsen jeweils Masse vier.
"""
from fractions import Fraction as F
from mechanik import Jet, shape, tj

Z0, Z1 = F(5, 4), F(9, 4)
MASSEN = (4, 4, 4, 1)


def differenz(y):
    """(P-I)y mit P(U,H,A)=(H,A,U)."""
    return [y[(i+1) % 3]-y[i] for i in range(3)]


def invers(j, x, transponiert=False, fehler=None):
    """N^(-1) oder N^(-T). Die Zeilen- und Spaltensummen sind eins."""
    m = 1-j
    d = 1-3*j*m
    if fehler == "ohne_Determinante":
        d = Jet(1)
    s = -1 if transponiert else 1
    return [(m*m*x[i]-m*j*x[(i+s) % 3]+j*j*x[(i-s) % 3])/d for i in range(3)]


def vorwaerts(y):
    j = shape(y[3]-Z0)[0]
    return [(1-j)*y[i]+j*y[(i+1) % 3] for i in range(3)]+[y[3]]


def lag(q, v, fehler=None):
    j, jp = shape(q[3]-Z0)
    y = invers(j, q[:3], fehler=fehler)
    dj = jp*v[3]
    if fehler == "ohne_Ortsableitung":
        dj = Jet(0)
    if fehler == "festes_Flugtempo":
        dj = jp
    vi = [v[i]-dj*e for i, e in enumerate(differenz(y))]
    frei = invers(j, vi, fehler=fehler)
    return v[3]**2/2+2*sum(d*d for d in frei)


def variation(x, fehler=None):
    def wert(i, tempo):
        q = [Jet(a.v, a.t, int(not tempo and i == k)) for k, a in enumerate(x)]
        v = [Jet(a.t, a.tp, int(tempo and i == k)) for k, a in enumerate(x)]
        return lag(q, v, fehler)

    m = [wert(i, True) for i in range(4)]
    p = [a.p for a in m]
    dp = [a.tp for a in m]
    el = [dp[i]-wert(i, False).p for i in range(4)]
    energie = sum(p[i]*x[i].t for i in range(4))-m[0].v
    return el, p, dp, energie


def kovektor(y, p):
    """Lift aus der Einsform, unabhängig von lag() und den EL-Zeilen."""
    j, jp = shape(y[3]-Z0)
    P = invers(j, p[:3], True)
    flug = p[3]-jp*sum(v*w for v, w in zip(P, differenz(y), strict=True))
    return P+[flug]


def symplektisch(y):
    ph = [a.v for a in y]+[m*a.t for m, a in zip(MASSEN, y, strict=True)]
    jac = []
    for i in range(8):
        seed = [Jet(b, 0, int(i == k)) for k, b in enumerate(ph)]
        q = vorwaerts(seed[:4])
        p = kovektor(seed[:4], seed[4:])
        assert sum(a.p*b.v for a, b in zip(q, p, strict=True)) == (ph[i+4] if i < 4 else 0)
        jac.append([a.p for a in q+p])
    for i, a in enumerate(jac):
        for j in range(i+1, 8):
            b = jac[j]
            assert sum(a[k]*b[k+4]-b[k]*a[k+4] for k in range(4)) == int(j == i+4)


def bahn(z, w, eta, muster):
    T = (z+F(1, 8)-eta)/w
    return [tj(F(f, 64)+(1+F(v, 64))*T, 1+F(v, 64)) for f, v in muster]+[tj(z, w)]


def probe(y):
    x = vorwaerts(y)
    el, p, dp, energie = variation(x)
    assert not any(el), el
    frei = [m*a.t for m, a in zip(MASSEN, y, strict=True)]
    J = kovektor(y, frei)
    assert [a.v for a in J] == p and [a.t for a in J] == dp
    assert energie == sum(m*a.t*a.t for m, a in zip(MASSEN, y, strict=True))/2
    assert sum(p[:3]) == sum(frei[:3]) and sum(dp[:3]) == 0
    j = shape(y[3]-Z0)[0].v
    assert 1-3*j*(1-j) >= F(1, 4)
    assert min(a.t for a in x[:3]) >= F(693, 1024)
    assert max(abs(a.tp)*4 for a in x[:3]) < 18 and x[3].tp == 0
    assert max(map(abs, dp[:3])) < 3 and abs(dp[3]) < 5
    if y[3].v <= Z0 or y[3].v >= Z1:
        ziel = y if y[3].v <= Z0 else [y[1], y[2], y[0], y[3]]
        assert [(a.v, a.t, a.tp) for a in x] == [(a.v, a.t, 0) for a in ziel]
        assert p == [m*a.t for m, a in zip(MASSEN, x, strict=True)] and not any(dp)
    return p[3] != y[3].t


def grenzen():
    """Analytische Hüllen für den ganzen Kontakt auf der Fehlerbox.

    Y=T*1+Abweichung, E=P-I, N=I+jE. In der Maximumsnorm gilt
    ||N^(-T)|| <= (1-j(1-j))/(1-3j(1-j)) <= 3. Der konstante Anteil
    4*1 des Impulses fällt in allen Produkten mit E Y bzw. E Y' weg.
    """
    T_min = (Z0+F(1, 8)-F(1, 16))/F(9, 8)
    T_max = (Z1+F(1, 8)+F(71, 1000))/F(7, 8)
    assert T_min == F(7, 6) and T_max < 3
    w, e = F(9, 8), F(1, 64)
    # g'=140[x(1-x)]³ und g''=420[x(1-x)]²(1-2x)
    jp, jpp = F(140, 4**3), F(420, 4**2)
    ey, ev = 2*(1+3)*e, 2*e
    dj = w*jp
    tempo = 1-e-dj*ey
    traegh = 4*(2*dj*ev+w*w*jpp*ey)
    diff = 3*4*e
    dp = dj*3*2*diff
    dpz = 3*(w*jpp*diff*ey+jp*dp*ey+jp*diff*ev)
    assert tempo == F(693, 1024)
    assert traegh < 18 and dp < 3 and dpz < 5
    return dict(T_min=str(T_min), T_max=str(T_max), Abweichung_je_Komponente="1/64",
                Min_Tempo=str(tempo), Traegheitskraft_bis=str(traegh),
                Kanonisch_bis=str(dp), Kanonisch_z_bis=str(dpz), Flugbeschleunigung="0")


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne Python-Optimierung starten.")
    faelle = [
        (F(1), F(0), ((0, 0), (0, 0), (0, 0))),
        (F(7, 8), F(-71, 1000), ((1, 1), (-1, -1), (0, 0))),
        (F(9, 8), F(1, 16), ((-1, -1), (1, 1), (1, -1))),
        (F(1), F(0), ((0, 1), (1, -1), (-1, 0))),
    ]
    n = rand = innen = verschoben = 0
    for i in range(-1, 18):
        z = Z0+F(i, 16)
        for w, eta, muster in faelle:
            verschoben += int(probe(bahn(z, w, eta, muster)))
            n += 1
            rand += int(z in (Z0, Z1))
            innen += int(Z0 < z < Z1)
    # Nichtverschwindende freie Beschleunigungen prüfen die volle
    # Transformation der Residuen einschliesslich der z-Zeile.
    anzahl = 0
    for i in range(9):
        y = bahn(Z0+F(i, 8), *faelle[2])
        for a, r in zip(y, (F(1, 3), F(-2, 7), F(5, 12), F(1, 9)), strict=True):
            a.tp = r
        el = variation(vorwaerts(y))[0]
        soll = kovektor(y, [a.tp*m for a, m in zip(y, MASSEN, strict=True)])
        assert any(el) and el == [a.v for a in soll]
        symplektisch(y)
        anzahl += 1
    x = vorwaerts(bahn(F(13, 8), *faelle[2]))
    gegen = []
    for name in ("ohne_Ortsableitung", "festes_Flugtempo", "ohne_Determinante"):
        rest = variation(x, name)[0]
        assert any(rest), name
        gegen.append(dict(Fehler=name, EL_Rest=list(map(str, rest))))
    return dict(Zustaende=n, Innen=innen, Rand=rand, Aussen=n-innen-rand,
                EL_Zeilen=4*n, Impulse=4*n, Impulsableitungen=4*n, Energien=n,
                Flugimpuls_ungleich_w=verschoben, Restkraftproben=anzahl,
                Restkraftzeilen=4*anzahl, Symplektische_Matrizen=anzahl,
                Symplektische_Paarungen=28*anzahl, Gegenproben=gegen,
                Reihenfolge=["U", "H", "A", "z"], Ausgang=["H", "A", "U", "z"],
                Grenzen=grenzen())
