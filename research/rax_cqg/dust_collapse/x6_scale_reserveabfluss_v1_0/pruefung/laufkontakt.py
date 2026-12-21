# SPDX-License-Identifier: Apache-2.0
"""Räumlicher Austausch zwischen einer Reserve und einer laufenden Achse.

Koordinaten (z,X) mit X=(a−7/8,C−7/8). Flugmasse eins, Achsmassen vier.
Links ist X=Y, rechts X=(Y₂,−Y₁). Der Flug ist ein variierter Freiheitsgrad.
"""
from fractions import Fraction as F
from itertools import product
from mechanik import Jet, shape, tj

Z0, Z1 = F(5, 8), F(9, 8)
A, C, ETA = F(1, 256), F(1, 1024), F(71, 1000)
W0, W1 = F(7, 8), F(9, 8)
MITTE = F(7, 8)
MASSEN = (1, 4, 4)


def profil(z):
    g, d = shape(2*z-F(5, 4))
    b = 1+g*g
    return (1-g*g)/b, -2*g/b, -4*d/b


def drehe(c, s, x, y):
    return c*x-s*y, s*x+c*y


def vorwaerts(y):
    z, u, v = y
    c, s, _ = profil(z)
    return [z, *drehe(c, s, u, v)]


def lift(y, pi):
    """Kovektoren aus P dq = pi dy. Die Drehung erhält JY·pi_Y."""
    c, s, k = profil(y[0])
    return [pi[0]-k*(y[1]*pi[2]-y[2]*pi[1]), *drehe(c, s, *pi[1:])]


def lag(q, v, fehler=None):
    z, a, b = q
    w, u, f = v
    k = profil(z)[2]
    omega = w*k
    if fehler == "ohne_Kopplung":
        omega = Jet(0)
    if fehler == "festes_Flugtempo":
        omega = k
    if fehler == "falscher_Drehsinn":
        omega = -omega
    return w*w/2+2*((u+omega*b)**2+(f-omega*a)**2)


def variation(q, fehler=None):
    def wert(i, tempo):
        x = [Jet(a.v, a.t, int(not tempo and i == j)) for j, a in enumerate(q)]
        v = [Jet(a.t, a.tp, int(tempo and i == j)) for j, a in enumerate(q)]
        return lag(x, v, fehler)

    dv = [wert(i, True) for i in range(3)]
    p, dp = [a.p for a in dv], [a.tp for a in dv]
    el = [dp[i]-wert(i, False).p for i in range(3)]
    energie = sum(p[i]*q[i].t for i in range(3))-dv[0].v
    return el, p, dp, energie


def symplektisch(y):
    """Alle sechs Tangenten der Einsform und alle 15 Paare der Zweiform."""
    zustand = [a.v for a in y]+[m*a.t for m, a in zip(MASSEN, y, strict=True)]
    spalten = []
    for i in range(6):
        z = [Jet(a, 0, int(i == j)) for j, a in enumerate(zustand)]
        q, p = vorwaerts(z[:3]), lift(z[:3], z[3:])
        assert sum(q[k].p*p[k].v for k in range(3)) == (zustand[i+3] if i < 3 else 0)
        for j, b in enumerate(spalten):
            assert sum(b[k]*p[k].p-q[k].p*b[k+3] for k in range(3)) == int(i == j+3)
        spalten.append([a.p for a in q+p])


def regulaer(q):
    """Hesse Bᵀ diag(1,4,4) B, Bv=(w,u+κbw,f−κaw) mit det B=1 für alle q.

    Sylvester in der Reihenfolge (u,f,w): Die führenden Minoren
    sind 4,16,16, unabhängig von der Größe der beiden Schereinträge.
    """
    z, a, b = (d.v for d in q)
    k = profil(Jet(z))[2].v
    r, s = k*b, -k*a
    # Zweite Ableitungen direkt aus dem Lagrangian, zwei Geschwindigkeitskeime.
    for i, zeile in enumerate(((F(1, 4)+r*r+s*s, r, s), (r, 1, 0), (s, 0, 1))):
        for j in range(i+1):
            v = [Jet(0, int(l == i), int(l == j)) for l in range(3)]
            assert lag([Jet(x.v) for x in q], v).tp == 4*zeile[j]


def grenzen():
    """Schranken im ganzen Kontakt, unabhängig von der Auswahl der Proben."""
    t0 = (Z0+F(1, 8)-ETA)/W1
    t1 = (Z1+F(1, 8)+ETA)/W0
    assert F(1, 2) < t0 == F(679, 1125) and t1 == F(1321, 875)
    a = A*(t1+F(1, 2))
    b = max(MITTE-t0, t1-MITTE)+C*(1+t1)
    x, v = F(16, 25), F(501, 500)
    assert a*a+b*b < x*x and A*A+(1+C)**2 < v*v
    # g'=140t³ und g''²=420²t⁴(1−4t), t=u(1−u) in [0,1/4].
    # g''² ist bei t=1/5 maximal, 2g/(1+g²)² bei g²=1/3.
    gp, gpp, faktor = F(35, 16), F(188, 25), F(13, 20)
    assert gp == F(140, 4**3) and gpp**2 > F(420**2, 5**5)
    assert faktor**2 > F(27, 64)
    k, kp = F(35, 4), 86
    assert 4*gp == k and 8*(gpp+faktor*gp**2) == F(272137, 3200) < kp
    assert kp**2+k**4 < 116**2
    # JY·V=x(1+r)+y(3/8−χ−r/2) ist konstant. Der Term proportional T entfällt.
    dreh = A*(F(11, 8)+F(5, 2)*C)
    kraft = 4*(116*W1**2*x+2*k*W1*v)
    dpx = 4*k*W1*v
    dpz = 4*kp*W1*dreh
    assert kraft < 455 and dpx < 40 and dpz < F(2083, 1000)
    return kraft, dpx, dpz


def probe(y, grenze):
    q = vorwaerts(y)
    z, a, b = q
    el, p, dp, energie = variation(q)
    assert not any(el), el
    pi = [m*d.t for m, d in zip(MASSEN, y, strict=True)]
    kov = lift(y, pi)
    assert p == [d.v for d in kov] and dp == [d.t for d in kov]
    c, s, k = profil(z)
    assert c.v**2+s.v**2 == 1 and (c.t, s.t) == (-z.t*k.v*s.v, z.t*k.v*c.v)
    assert drehe(c.v, -s.v, a.v, b.v) == (y[1].v, y[2].v)
    assert drehe(c.v, -s.v, *p[1:]) == tuple(pi[1:])
    frei = p[0]+k.v*(a.v*p[2]-b.v*p[1])
    assert frei == pi[0]
    assert energie == pi[0]**2/2+(pi[1]**2+pi[2]**2)/8 == frei**2/2+(p[1]**2+p[2]**2)/8
    kraft, dpx, dpz = grenze
    assert z.tp == 0 and 16*(a.tp**2+b.tp**2) < kraft**2
    assert dp[1]**2+dp[2]**2 < dpx**2 and abs(dp[0]) < dpz
    if z.v <= Z0 or z.v >= Z1:
        ziel = y if z.v <= Z0 else [z, y[2], -y[1]]
        assert [(d.v, d.t, d.tp) for d in q] == [(d.v, d.t, 0) for d in ziel]
        assert p == [m*d.t for m, d in zip(MASSEN, q, strict=True)] and not any(dp)
    return p[0] != pi[0]


def bahn(z, eta, w, x, y, chi, r):
    t = (z+F(1, 8)-eta)/w
    return [tj(z, w), tj(x+(t-F(1, 2))*y, y), tj(chi+(1+r)*t-MITTE, 1+r)]


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne Python-Optimierung starten.")
    n = m = rueckwirkung = 0
    grenze = grenzen()
    muster = list(product((-A, A), (-A, A), (-C, C), (-C, C)))
    muster.extend([(A, -A, 0, 0), (0, 0, 0, 0)])
    for eta, w in product((-ETA, ETA), (W0, W1)):
        for i, daten in enumerate(muster):
            for j in range(-1, 10):
                y = bahn(Z0+F(j, 16), eta, w, *daten)
                rueckwirkung += probe(y, grenze)
                n += 1
                if i == 4 or (i == 16 and j == 4):
                    symplektisch(y)
                    regulaer(vorwaerts(y))
                    m += 1
    assert rueckwirkung > 0
    q = vorwaerts(bahn(F(7, 8), ETA, W1, A, A, C, -C))
    falsch = ("ohne_Kopplung", "festes_Flugtempo", "falscher_Drehsinn")
    for name in falsch:
        assert any(variation(q, name)[0]), name
    assert variation(q)[1][0] != q[0].t
    return dict(Kontakt_z=[str(Z0), str(Z1)], Reserve=str(A), Laufachse=str(C),
                Fluglage=str(ETA), Flugtempo=[str(W0), str(W1)], Zustaende=n,
                Hesse_und_Symplektik=m, Flugimpuls_korrigiert=rueckwirkung,
                Hesse_Minoren_aCz=[4, 16, 16], Rang=6,
                Grenzen=dict(zip(("4_norm_Xdd", "norm_dP_X", "abs_dP_z"), map(str, grenze), strict=True)),
                Gegenproben=[*falsch, "Flugimpuls_ohne_Korrektur"])
