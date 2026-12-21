# SPDX-License-Identifier: Apache-2.0
"""Lokaler Austausch zweier frei driftender Achsen, ohne Ortsmaske.

Alle drei Massen sind vier. Koordinaten links (H,Y), im Kontakt (H,X)
mit X=(a−7/8,c−7/8). Die Archivuhr ist ein variierter Freiheitsgrad.
"""
from fractions import Fraction as F
from itertools import product
from mechanik import Jet, shape, tj

H0, H1 = F(11, 16), F(3, 4)
E = F(1, 16384)
RADIEN = (E, F(1, 1024), F(1, 256))


def profil(h):
    g, d = shape(16*h-11)
    b = 1+g*g
    return (1-g*g)/b, 2*g/b, 32*d/b


def drehe(c, s, x, y):
    return c*x-s*y, s*x+c*y


def vorwaerts(y):
    h, u, v = y
    c, s, _ = profil(h)
    return [h, *drehe(c, s, u, v)]


def lift(y, pi):
    """Kovektoren aus P dq = pi dy. Die Drehung erhält JY·pi_Y."""
    c, s, k = profil(y[0])
    return [pi[0]-k*(y[1]*pi[2]-y[2]*pi[1]), *drehe(c, s, *pi[1:])]


def lag(q, v, fehler=None):
    h, a, b = q
    w, u, z = v
    k = profil(h)[2]
    omega = w*k
    if fehler == "ohne_Kopplung":
        omega = Jet(0)
    if fehler == "festes_Uhrtempo":
        omega = k
    if fehler == "falscher_Drehsinn":
        omega = -omega
    return 2*(w*w+(u+omega*b)**2+(z-omega*a)**2)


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
    zustand = [a.v for a in y]+[4*a.t for a in y]
    spalten = []
    for i in range(6):
        z = [Jet(a, 0, int(i == j)) for j, a in enumerate(zustand)]
        q, p = vorwaerts(z[:3]), lift(z[:3], z[3:])
        assert sum(q[k].p*p[k].v for k in range(3)) == (zustand[i+3] if i < 3 else 0)
        for j, b in enumerate(spalten):
            assert sum(b[k]*p[k].p-q[k].p*b[k+3] for k in range(3)) == int(i == j+3)
        spalten.append([a.p for a in q+p])


def regulaer(q):
    """Hesse 4 BᵀB, Bv=(w,u+κbw,z−κaw) mit det B=1 für alle q.

    Sylvester in der Reihenfolge (u,z,w): Die führenden Minoren
    sind 4,16,64, unabhängig von der Größe der beiden Schereinträge.
    """
    h, a, b = (d.v for d in q)
    k = profil(Jet(h))[2].v
    r, s = k*b, -k*a
    # Zweite Ableitungen direkt aus dem Lagrangian, zwei Geschwindigkeitskeime.
    for i, zeile in enumerate(((1+r*r+s*s, r, s), (r, 1, 0), (s, 0, 1))):
        for j in range(i+1):
            v = [Jet(0, int(l == i), int(l == j)) for l in range(3)]
            assert lag([Jet(x.v) for x in q], v).tp == 4*zeile[j]


def grenzen(r):
    """Analytische Schranken, unabhängig vom Prüfgitter."""
    w = 1+E/5
    # h=1/2+s+(1+γ)Δ, |s|+5|γ|≤E. Δ=T−1/2.
    assert 0 < H0-F(1, 2)-E
    assert (H1-F(1, 2)+E)/(1-E/5) < F(251, 1000)
    # g'=140t³, (g'')²=420²t⁴(1−4t), t=x(1−x)∈[0,1/4].
    # Das zweite Maximum liegt bei t=1/5. Max. von 2g/(1+g²)² bei g²=1/3.
    gp, gpp, faktor = F(35, 16), F(188, 25), F(13, 20)
    assert gp == F(140, 4**3) and gpp**2 > F(420**2, 5**5)
    assert faktor**2 > F(27, 64)
    k, kp = 70, 5500
    assert 32*gp == k and 512*(gpp+faktor*gp**2) == F(272137, 50) < kp
    # ||X||=||Y||, V=Y'. Das Quadrat der Norm von κ'J−κ²I ist κ'²+κ⁴.
    x, v = F(9, 5)*r, F(71, 50)*r
    assert x*x > 2*(F(1251, 1000)*r)**2 and v*v > 2*r*r
    assert kp**2+k**4 < 7400**2
    kraft = 4*(7400*w*w*x+2*k*w*v)
    dpx = 4*k*w*v
    dph = 8*kp*w*r*r  # JY·V ist konstant und betragsmäßig höchstens 2r².
    return kraft, dpx, dph


def probe(y, grenze):
    q = vorwaerts(y)
    h, a, b = q
    el, p, dp, energie = variation(q)
    assert not any(el), el
    pi = [4*d.t for d in y]
    kov = lift(y, pi)
    assert p == [d.v for d in kov] and dp == [d.t for d in kov]
    c, s, k = profil(h)
    assert c.v**2+s.v**2 == 1 and (c.t, s.t) == (-h.t*k.v*s.v, h.t*k.v*c.v)
    assert drehe(c.v, -s.v, a.v, b.v) == (y[1].v, y[2].v)
    assert drehe(c.v, -s.v, *p[1:]) == tuple(pi[1:])
    frei = p[0]+k.v*(a.v*p[2]-b.v*p[1])
    assert frei == pi[0]
    assert energie == sum(d*d for d in pi)/8 == (frei**2+p[1]**2+p[2]**2)/8
    kraft, dpx, dph = grenze
    assert h.tp == 0 and 16*(a.tp**2+b.tp**2) < kraft**2
    assert dp[1]**2+dp[2]**2 < dpx**2 and abs(dp[0]) < dph
    if h.v <= H0 or h.v >= H1:
        ziel = y if h.v <= H0 else [h, -y[2], y[1]]
        assert [(d.v, d.t, d.tp) for d in q] == [(d.v, d.t, 0) for d in ziel]
        assert p == [4*d.t for d in q] and not any(dp)
    return p[0] != pi[0]


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne Python-Optimierung starten.")
    n = m = rueckwirkung = 0
    daten = {}
    for r in RADIEN:
        grenze = grenzen(r)
        daten[str(r)] = dict(zip(("4_norm_Xdd", "norm_dP_X", "abs_dP_H"), map(str, grenze), strict=True))
        muster = list(product((-r, r), repeat=4))+[(r, -r, 0, 0), (0, 0, 0, 0)]
        for i, (a, u, b, v) in enumerate(muster):
            s, gamma = ((0, 0), (E, 0), (-E, 0), (0, E/5), (0, -E/5),
                        (E/2, -E/10), (-E/2, E/10))[i % 7]
            assert abs(s)+5*abs(gamma) <= E
            for j in range(-1, 10):
                h = H0+F(j, 128)
                dt = (h-F(1, 2)-s)/(1+gamma)
                y = [tj(h, 1+gamma), tj(a+u*dt, u), tj(b+v*dt, v)]
                rueckwirkung += probe(y, grenze)
                n += 1
                if i == 4 or (i == 16 and j == 4):
                    symplektisch(y)
                    regulaer(vorwaerts(y))
                    m += 1
    assert rueckwirkung > 0
    q = vorwaerts([tj(F(23, 32), 1+E/5), tj(E, E), tj(E, -E)])
    falsch = ("ohne_Kopplung", "festes_Uhrtempo", "falscher_Drehsinn")
    for name in falsch:
        assert any(variation(q, name)[0]), name
    assert variation(q)[1][0] != 4*q[0].t
    return dict(Kontakt_H=[str(H0), str(H1)], Archivbudget=str(E), Zustaende=n,
                Hesse_und_Symplektik=m, Uhrenimpuls_korrigiert=rueckwirkung,
                Hesse_Minoren_acH=[4, 16, 64], Rang=6, Grenzen=daten,
                Gegenproben=[*falsch, "Uhrenimpuls_ohne_Korrektur"])
