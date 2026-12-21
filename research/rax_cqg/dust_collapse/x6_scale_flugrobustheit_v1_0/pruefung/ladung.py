# SPDX-License-Identifier: Apache-2.0
"""Modell L. Lokale rationale Tests der Ladestufen und des Anschlusses an R.

Die vier Achsen sind (u,z,r,b). Der Schalter trägt hier zwei Energieeinheiten.
Die Prüfstellen sind lokale Zustände, keine integrierten Flugbahnen. Insbesondere
testen wir auch absichtlich beide Potentialgradienten am selben Punkt.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt
import mechanik
import reserve

Jet, tj, shape = mechanik.Jet, mechanik.tj, mechanik.shape


def maske(z):
    return shape(16*z+21)[0]-shape(32*z+2)[0]


def tausch(z):
    j, gp = shape(16*z+F(17, 4))
    n = 1+j**2
    return (1-j**2)/n, 2*j/n, 32*gp/n


def potential(q, fehler=None):
    u, z, r, b = q
    uz = shape(16*z+15)[0]/16
    ur = F(31, 16)*shape(64*(r-3))[0]
    B, f, fp, A = reserve.rampe(u)
    w = b-B
    vr = 2*(1-f**2)+A*w**2
    if fehler != "ohne_Anlaufkraft":
        vr -= 4*fp*w
    if fehler == "ohne_Flugstufe":
        uz = Jet(0)
    if fehler == "ohne_Zeigerstufe":
        ur = Jet(0)
    return maske(z)*(uz+ur)*vr/2


def lag(q, v, fehler=None):
    _, z, r, b = q
    du, dz, dr, db = v
    omega = 0 if fehler == "ohne_Drehterm" else tausch(z)[2]*dz
    return (2*du**2 + dz**2/2 + 2*(dr-omega*b)**2
            + 2*(db+omega*r)**2 - potential(q, fehler))


def pruefe(x, impulse, energie, V, fehler=None):
    """Getrennte erste Variationen, Ableitung des Impulses über Mischjet."""
    def variation(i, impuls):
        q = [Jet(w.v, w.t, int(j == i and not impuls)) for j, w in enumerate(x)]
        v = [Jet(w.t, w.tp, int(j == i and impuls)) for j, w in enumerate(x)]
        return lag(q, v, fehler)

    m = [variation(i, True) for i in range(4)]
    el = [m[i].tp-variation(i, False).p for i in range(4)]
    assert not any(el), ("EL", el)
    p = [w.p for w in m]
    assert p == impulse, ("Impuls", p, impulse)
    E = sum(w.t*y for w, y in zip(x, p, strict=True))-m[0].v
    assert E == energie, ("Energie", E, energie)
    assert potential(x, fehler).v == V and V >= 0
    assert p[1] == x[1].t+tausch(x[1])[2].v*(x[2].v*p[3]-x[3].v*p[2])
    return p[1] != x[1].t


def profil(t):
    # Unabhängige Polynomauswertung für Sollkräfte und Energien.
    if t <= 0:
        return F(0), F(0)
    if t >= 1:
        return F(1), F(0)
    return 35*t**4-84*t**5+70*t**6-20*t**7, 140*t**3*(1-t)**3


def tempo(energiequadrat):
    # Wähle einen rationalen Testwert. Die tatsächlich zugehörigen
    # Eingangsenergien werden unten exakt aus diesem Wert bestimmt.
    q = 1 << 16
    return F(isqrt(energiequadrat.numerator*q*q//energiequadrat.denominator), q)


def stufen(i, j, seite, fehler=None):
    """i,j bezeichnen die beiden Profilargumente, keine Zeitstempel."""
    fz, gz = profil(i)
    fr, gr = profil(j)
    uz, ur = fz/16, F(31, 16)*fr
    dz = tempo((1+F(seite, 64))**2-2*uz)
    dr = tempo((1+F(seite, 256))**2-ur/2)
    c2, v2 = dz*dz+2*uz, dr*dr+ur/2
    assert F(31, 32)**2 <= c2 <= F(33, 32)**2
    assert F(127, 128)**2 <= v2 <= F(129, 128)**2
    x = [tj(F(-7, 8), 1), tj((i-15)/16, dz, -gz),
         tj(3+j/64, dr, -31*gr), tj(F(29, 8))]
    assert maske(x[1]).v == 1
    assert pruefe(x, [4, dz, 4*dr, 0], 2+c2/2+2*v2, uz+ur, fehler) is False


def anschluss(t, w, nu, eta, fehler=None):
    """Bereits geladene Stufen. w und nu sind die freien Resttempi."""
    u = tj(t, 1)
    z = w*u-F(1, 8)+eta
    R = 3+nu*(1+u)
    B, f, fp, _ = reserve.rampe(u)
    assert (B.t, B.tp) == (f.v, fp.v)
    a, h, k = tausch(z)
    assert (a*a+h*h).v == 1
    x = [u, z, a*R+h*B, -h*R+a*B]
    assert z.v >= -F(7, 8) and x[2].v >= 3+F(1, 64)
    if t <= -F(1, 4):
        assert maske(z).v == 1 and h.v == 0
    if k.v:
        assert F(-1, 4) < t < 0 and f.v == 1
    pz = w+4*k.v*(R.v*f.v-B.v*nu)
    p = [4, pz, 4*(a.v*nu+h.v*f.v), 4*(-h.v*nu+a.v*f.v)]
    c2, v2 = w*w+F(1, 8), nu*nu+F(31, 32)
    assert F(31, 32)**2 <= c2 <= F(33, 32)**2
    assert F(127, 128)**2 <= v2 <= F(129, 128)**2
    verschoben = pruefe(x, p, 2+c2/2+2*v2, 2*(1-f.v**2), fehler)
    if t >= 0:
        assert (x[2].v, x[2].t, x[2].tp) == (4+t, 1, 0)
        assert (x[3].v, x[3].t, x[3].tp) == (-R.v, -nu, 0)
    return verschoben


def gegenproben():
    tests = [
        ("ohne_Flugstufe", stufen, (F(1, 2), F(0), 1)),
        ("ohne_Zeigerstufe", stufen, (F(1), F(1, 2), 1)),
        ("ohne_Anlaufkraft", anschluss, (F(-3, 8), F(29, 32), F(5, 32), F(-1, 16))),
        ("ohne_Drehterm", anschluss, (F(-3, 58), F(29, 32), F(5, 32), F(-1, 16))),
    ]
    negativ = []
    for name, test, args in tests:
        try:
            test(*args, fehler=name)
        except AssertionError as exc:
            if not exc.args or exc.args[0][0] != "EL":
                raise
            negativ.append(dict(Fehler=name, EL_Rest=list(map(str, exc.args[0][1]))))
        else:
            raise AssertionError(name)
    return negativ


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne Python-Optimierung starten.")
    gitter = [F(i, 8) for i in range(-1, 10)]
    statistik = {"beide": 0, "nur_Flug": 0, "nur_Zeiger": 0, "beide_flach": 0}
    for i, j, seite in product(gitter, gitter, (-1, 1)):
        stufen(i, j, seite)
        if 0 < i < 1:
            art = "beide" if 0 < j < 1 else "nur_Flug"
        else:
            art = "nur_Zeiger" if 0 < j < 1 else "beide_flach"
        statistik[art] += 1
    n_ladung = sum(statistik.values())
    anlauf = dreh = pz = aus = 0
    for w, nu, eta in [(F(29, 32), F(5, 32), F(-1, 16)),
                       (F(61, 64), F(3, 16), F(-3, 64))]:
        for i in range(17):
            assert not anschluss(F(i, 64)-F(1, 2), w, nu, eta)
            anlauf += 1
        for i in range(9):
            ort = F(-17, 64)+F(i, 128)
            t = (ort+F(1, 8)-eta)/w
            pz += int(anschluss(t, w, nu, eta))
            dreh += 1
        for t in (F(0), F(1, 4)):
            assert not anschluss(t, w, nu, eta)
            aus += 1
    assert pz == 14
    for ort, wert in [(F(-21, 16), 0), (F(-5, 4), 1),
                       (F(-1, 16), 1), (F(-1, 32), 0)]:
        line = maske(tj(ort, 1))
        assert (line.v, line.t, line.tp) == (wert, 0, 0)
    n = n_ladung+anlauf+dreh+aus
    return dict(Zustaende=n, EL_Zeilen=4*n, Impulse=4*n, Energien=n, Potentiale=n,
                Ladestufen=n_ladung, Aktive_Gradienten=statistik, Anlauf=anlauf,
                Drehung=dreh, Flugimpuls_verschoben=pz, Auslauf=aus, Maskenraender=4,
                Energie_mit_Schalter="2 + c^2/2 + 2 v^2", Anfangsvorrat="0",
                Gegenproben=gegenproben())
