# SPDX-License-Identifier: Apache-2.0
"""Modell R. Ruhender Speicher, Potentialstufe und räumlicher Tausch.

Reihenfolge (u,z,r,b). Der Schalter u=s−t wird hier mit seiner eigenen
Kinetik geprüft. Beim Anschluss an das Gerät ist diese nur einmal zu zählen.
Alle Vergleiche verwenden rationale Zahlen und die Variationshilfe aus #587.
"""
from itertools import product
from mechanik import Jet, Q as F, shape, tj


def fenster(z):
    return shape(16*(z+F(3, 4)))[0] - shape(32*(z+F(1, 16)))[0]


def rampe(u):
    """B, f=B', f' und der quadratische Potentialkoeffizient.

    Der Faktor (1−x)^5 aus 1−f wird vor der Division gekürzt.
    Damit werden auch bei x=1 die inneren Grenzwerte berechnet.
    """
    x = 4*u+2
    if x.v < 0:
        return Jet(F(29, 8)), Jet(0), Jet(0), Jet(0)
    if x.v > 1:
        return u+4, Jet(1), Jet(0), Jet(0)

    def polynom(w):
        return 126+w*(-420+w*(540+w*(-315+70*w)))

    B = F(29, 8)+x**6*(21+x*(-60+x*(F(135, 2)+x*(-35+7*x))))/4
    f = x**5*polynom(x)
    fp = 2520*x**4*(1-x)**4
    A = 2*2520**2*x**8*(1-x)**3/(polynom(1-x)*(1+f))
    return B, f, fp, A


def potential(u, z, b, fehler=None):
    chi = fenster(z)
    B, f, fp, A = rampe(u)
    w = b-B
    V = (0 if fehler == "ohne_Grundterm" else 2*(1-f**2))
    if fehler != "ohne_Kraft":
        V -= 4*fp*w
    if fehler != "ohne_Quadratterm":
        V += A*w**2
    flug = 0 if fehler == "ohne_Flugstufe" else 2*(1-shape(4*z+2)[0])
    return chi*V+(1-chi)*flug


def drehung(z):
    h, hp = shape(8*(z+F(5, 16)))
    nenner = 1+h**2
    return (1-h**2)/nenner, 2*h/nenner, 16*hp/nenner


def lag(q, vel, fehler=None):
    u, z, r, b = q
    du, dz, dr, db = vel
    winkel_prim = drehung(z)[2]
    omega = 0 if fehler == "ohne_Omega" else winkel_prim*dz
    T = 2*du**2 + dz**2/2 + 2*(dr-omega*b)**2 + 2*(db+omega*r)**2
    return T-potential(u, z, b, fehler)


def bahn(zeit, delta, v, eps):
    """Physische Lagen samt ersten und zweiten Zeitableitungen."""
    u = tj(zeit, 1)
    z = u-F(1, 8)+eps
    R = 4+delta+v*u
    B = rampe(u)[0]
    a, b, _ = drehung(z)
    return [u, z, a*R+b*B, -b*R+a*B]


def pruefe(zeit, delta, v, eps, fehler=None):
    x = bahn(zeit, delta, v, eps)

    def variation(i, impuls):
        q = [Jet(w.v, w.t, int(j == i and not impuls)) for j, w in enumerate(x)]
        vel = [Jet(w.t, w.tp, int(j == i and impuls)) for j, w in enumerate(x)]
        return lag(q, vel, fehler)

    mom = [variation(i, True) for i in range(4)]
    p = [w.p for w in mom]
    el = [mom[i].tp-variation(i, False).p for i in range(4)]
    assert not any(el), ("EL", zeit, delta, v, eps, el)
    u, z, r, b = x
    a, h, k = [w.v for w in drehung(z)]
    B, f, fp, _ = rampe(u)
    assert (B.t, B.tp) == (f.v, fp.v)
    assert a*a+h*h == 1
    if -F(1, 2) <= zeit <= 0:
        assert fenster(z).v == 1
    if k:
        assert -F(1, 4) < zeit < 0 and f.v == 1 and B.v == 4+zeit
    # Der kanonische Flugimpuls enthält die Reaktion der Drehung.
    pz = 1+4*k*(4+delta-4*v)
    soll = [4, pz, 4*(a*v+h*f.v), 4*(-h*v+a*f.v)]
    assert p == soll, ("Impulse", p, soll)
    assert pz == 1+k*(r.v*p[3]-b.v*p[2])
    E = sum(w.t*pj for w, pj in zip(x, p, strict=True))-mom[0].v
    assert E == F(9, 2)+2*v**2
    assert potential(u, z, b).v == 2*(1-f.v**2)
    if zeit <= -F(1, 2):
        assert (r.v, r.t, r.tp) == (4+delta+v*zeit, v, 0)
        assert (b.v, b.t, b.tp) == (F(29, 8), 0, 0)
    if zeit >= 0:
        assert (r.v, r.t, r.tp) == (4+zeit, 1, 0)
        assert (b.v, b.t, b.tp) == (-(4+delta+v*zeit), -v, 0)
        assert (z.v-zeit+F(1, 8), -b.v-4+zeit*b.t, -b.t) == (eps, delta, v)
    return pz


def zeiten(eps):
    # Auch die räumlichen Profilränder folgen dem tatsächlichen Flug.
    werte = {F(-3, 4), F(-1, 2), F(-1, 4), F(0)}
    werte.update(F(j, 32) for j in range(-16, -7))
    werte.update(F(j, 32)-eps for j in range(-6, -1))
    werte.update(F(j, 64)-eps for j in (-40, -38, -36, 4, 5, 6))
    return sorted(werte)


def potentialtests():
    n = 0
    for i in range(17):
        u = tj(F(i, 64)-F(1, 2), 1)
        B, f, fp, A = rampe(u)
        assert (B.t, B.tp, f.t) == (f.v, fp.v, fp.v)
        assert 0 <= f.v <= 1 and A.v >= 0
        assert A.v*(1-f.v**2) == 2*fp.v**2
        if i in (0, 16):
            assert (A.v, A.t, A.tp) == (0, 0, 0)
            assert (f.v, f.t, f.tp) == (i//16, 0, 0)
            assert B.v == (F(29, 8) if i == 0 else F(15, 4))
        for w in (F(-3), F(-1, 8), F(0), F(1, 8), F(3)):
            wert = potential(u, tj(-F(1, 4)), B+w).v
            assert wert >= 0
            if i < 16:
                assert wert*(1-f.v**2) == 2*(1-f.v**2-fp.v*w)**2
            else:
                assert wert == 0
            n += 1
    return n


def gegenproben():
    aus = []
    for name, zeit, eps in [
        ("ohne_Grundterm", F(-3, 8), 0),
        ("ohne_Kraft", F(-3, 8), 0),
        ("ohne_Omega", F(-1, 8), 0),
        ("ohne_Flugstufe", F(-19, 32), 0),
        ("Flug_zu_spaet", F(-31, 64), F(-3, 32)),
    ]:
        try:
            pruefe(zeit, F(1, 32), F(-1, 2), F(eps), name)
        except AssertionError as exc:
            if not exc.args or exc.args[0][0] != "EL":
                raise
            el = exc.args[0][-1]
            aus.append(dict(Fehler=name, EL_Rest=list(map(str, el))))
        else:
            raise AssertionError(name)
    # Ein fehlender quadratischer Term wäre auf der Sollbahn unsichtbar.
    u = tj(F(-3, 8))
    b = rampe(u)[0]+F(1, 8)
    wert = potential(u, tj(F(-1, 4)), b, "ohne_Quadratterm").v
    assert wert < 0
    aus.append(dict(Fehler="ohne_Quadratterm", negatives_Potential=str(wert)))
    return aus


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne Python-Optimierung starten.")
    phasen = [F(-5), F(0), F(1, 32)]
    tempi = [F(-1, 2), F(0), F(3, 4), F(1), F(5, 4)]
    flug = [F(-1, 16), F(0), F(1, 16)]
    n = pz = null = rueck = leser = dreh = 0
    for eps in flug:
        anfang, ende = -F(3, 16)-eps, -F(1, 16)-eps
        assert -F(1, 4) <= anfang < ende <= 0
        for t, delta, v in product(zeiten(eps), phasen, tempi):
            wert = pruefe(t, delta, v, eps)
            n += 1
            pz += int(wert != 1)
            null += int(v == 0)
            rueck += int(v < 0)
            leser += int(t >= 0)
            dreh += int(anfang < t < ende)
    assert 0 < pz < dreh
    return dict(Zustaende=n, EL_Zeilen=4*n, Impulse=4*n, Energien=n,
                Schalterimpuls_4=n, Drehung_innen=dreh, Flugimpuls_ungleich_1=pz,
                Stillstand=null, Rueckwaertslauf=rueck, Rueckleseproben=leser,
                Phasen=list(map(str, phasen)), Tempi=list(map(str, tempi)),
                Zeiten_je_Flugfehler={str(e): list(map(str, zeiten(e))) for e in flug},
                Energie_mit_Schalter="9/2 + 2 v^2", Potentialvorrat="2",
                Potentialproben=potentialtests(), Gegenproben=gegenproben())


if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2, sort_keys=True))
