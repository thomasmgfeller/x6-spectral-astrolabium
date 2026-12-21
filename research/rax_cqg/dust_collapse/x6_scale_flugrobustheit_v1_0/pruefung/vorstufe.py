# SPDX-License-Identifier: Apache-2.0
"""Vorstufen R aus #590 und R+ bei unabhängigem Flugtempo und Flugversatz.

R verwendet die originale Wirkung. R+ verschiebt das linke Maskenende
und verkürzt die räumliche Drehung. Alle Variationen sind unabhängig
in (u,z,r,b) und den vier Geschwindigkeiten. Der Hauptkontakt folgt separat.
"""
from fractions import Fraction as F
from itertools import product
from mechanik import Jet, shape, tj
import reserve


def fenster(modell, z):
    if modell == "R":
        return reserve.fenster(z)
    assert modell == "R+"
    return shape(16*z+14)[0] - shape(32*z+2)[0]


def drehung(modell, z):
    if modell == "R":
        return reserve.drehung(z)
    assert modell == "R+"
    h, hp = shape(16*(z+F(17, 64)))
    nenner = 1+h**2
    return (1-h**2)/nenner, 2*h/nenner, 32*hp/nenner


def lag(modell, q, vel, fehler=None):
    if modell == "R":
        return reserve.lag(q, vel)
    u, z, r, b = q
    du, dz, dr, db = vel
    B, f, fp, A = reserve.rampe(u)
    chi = fenster(modell, z)
    V = 2*(1-f**2)-4*fp*(b-B)+A*(b-B)**2
    V_flug = 2*(1-shape(4*z+2)[0])
    k = drehung(modell, z)[2]
    omega = k if fehler == "festes_Flugtempo" else k*dz
    T = 2*du**2 + dz**2/2 + 2*(dr-omega*b)**2 + 2*(db+omega*r)**2
    return T-chi*V-(1-chi)*V_flug


def bahn(modell, zeit, delta, v, eps, c):
    u = tj(zeit, 1)
    z = c*u-F(1, 8)+eps
    R = 4+delta+v*u
    B = reserve.rampe(u)[0]
    a, h, _ = drehung(modell, z)
    return [u, z, a*R+h*B, -h*R+a*B]


def messen(modell, x, fehler=None):
    def variation(i, impuls):
        q = [Jet(w.v, w.t, int(j == i and not impuls)) for j, w in enumerate(x)]
        vel = [Jet(w.t, w.tp, int(j == i and impuls)) for j, w in enumerate(x)]
        return lag(modell, q, vel, fehler)

    mom = [variation(i, True) for i in range(4)]
    p = [w.p for w in mom]
    el = [mom[i].tp-variation(i, False).p for i in range(4)]
    E = sum(w.t*pj for w, pj in zip(x, p, strict=True))-mom[0].v
    return el, p, E


def pruefe(modell, zeit, delta, v, eps, c):
    x = bahn(modell, zeit, delta, v, eps, c)
    el, p, E = messen(modell, x)
    assert not any(el), (modell, zeit, delta, v, eps, c, el)
    u, z, r, b = x
    a, h, k = (w.v for w in drehung(modell, z))
    B, f, fp, _ = reserve.rampe(u)
    assert c > 0 and (z.t, z.tp) == (c, 0)
    assert (B.t, B.tp) == (f.v, fp.v)
    assert a*a+h*h == 1
    if -F(1, 2) <= zeit <= -F(1, 4):
        assert fenster(modell, z).v == 1 and h == 0
    if k:
        assert -F(1, 4) < zeit < 0 and f.v == 1 and B.v == 4+zeit
    # p_z ist der kanonische Impuls. Im Drehbereich ist er im
    # Allgemeinen verschieden von der konstanten Geschwindigkeit c.
    pz = c+4*k*(4+delta-4*v)
    assert p == [4, pz, 4*(a*v+h*f.v), 4*(-h*v+a*f.v)]
    assert pz == c+k*(r.v*p[3]-b.v*p[2])
    assert E == 4+c**2/2+2*v**2
    if zeit <= -F(1, 2):
        assert (r.v, r.t, r.tp) == (4+delta+v*zeit, v, 0)
        assert (b.v, b.t, b.tp) == (F(29, 8), 0, 0)
    if zeit >= 0:
        assert (r.v, r.t, r.tp) == (4+zeit, 1, 0)
        assert (b.v, b.t, b.tp) == (-(4+delta+v*zeit), -v, 0)
        assert (p[1], z.v-p[1]*zeit+F(1, 8)) == (c, eps)
        assert (-p[3]/4, -b.v-4+zeit*p[3]/4) == (v, delta)
    return k != 0, pz != c


def zeiten(modell, c, eps):
    # Ränder und Innenpunkte der Zeitrampe, der Drehung und beider Maskenränder.
    werte = {F(j, 16) for j in range(-8, -3)} | {F(0)}
    start = -48 if modell == "R" else -56
    orte = {F(j, 64) for j in (start, start+2, start+4, -4, -3, -2)}
    drehorte = range(-20, -11, 2) if modell == "R" else range(-17, -12)
    orte.update(F(j, 64) for j in drehorte)
    werte.update((z+F(1, 8)-eps)/c for z in orte)
    return sorted(werte)


def gegenproben():
    vorfaelle = []
    # Gezielte Verletzungen der alten Vorstufe. Die Bahn ist angesetzt,
    # die Abweichungen sind Residuen und keine integrierten Endfehler.
    for name, c, eps, u in [
        ("Maske_unvollstaendig", F(9, 8), F(-1, 16), F(-17, 36)),
        ("Drehung_zu_frueh", F(7, 8), F(1, 16), F(-15, 56)),
    ]:
        x = bahn("R", u, F(0), F(0), eps, c)
        el = messen("R", x)[0]
        fp = reserve.rampe(x[0])[2].v
        chi = fenster("R", x[1]).v
        h = drehung("R", x[1])[1].v
        if name == "Maske_unvollstaendig":
            assert chi == F(1, 2) and h == 0 and el[3] == 2*fp > 0
        else:
            assert chi == 1 and h > 0 and el[2] == 4*h*fp > 0
        neu = messen("R+", bahn("R+", u, F(0), F(0), eps, c))[0]
        assert not any(neu)
        vorfaelle.append(dict(Fehler=name, c=str(c), epsilon=str(eps), u=str(u),
                              z=str(x[1].v), chi_R=str(chi), beta_R=str(h),
                              EL_R=list(map(str, el)), EL_R_plus=list(map(str, neu))))
    # Bei c=1 wäre die Ersetzung von k*dz durch k in der kinetischen
    # Energie auf der Bahn unsichtbar. Bei c≠1 ist bereits die Bahn falsch.
    c = F(9, 8)
    u = (F(-15, 64)+F(1, 8))/c
    x = bahn("R+", u, F(0), F(0), F(0), c)
    el = messen("R+", x, "festes_Flugtempo")[0]
    assert any(el)
    vorfaelle.append(dict(Fehler="festes_Flugtempo", c=str(c), epsilon="0",
                          u=str(u), z=str(x[1].v), EL_Rest=list(map(str, el))))
    return vorfaelle


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne Python-Optimierung starten.")
    flug = (F(7, 8), F(1), F(9, 8))
    versatz = (F(-1, 16), F(0), F(1, 16))
    zeiger = [(F(-5), F(-1, 2)), (F(0), F(0)), (F(0), F(1)), (F(1, 32), F(5, 4))]
    result = {}
    for modell in ("R", "R+"):
        n = dreh = pz = leser = null = rueck = 0
        raster = []
        for c, eps in product(flug, versatz):
            # Beschränkung nur der Vorstufe, ohne die spätere Hauptfreigabe.
            if modell == "R" and not max(8*c-9, -1) <= 16*eps <= 4*c-3:
                continue
            zeitenliste = zeiten(modell, c, eps)
            raster.append(dict(c=str(c), epsilon=str(eps), Zeiten=list(map(str, zeitenliste))))
            for t, (delta, v) in product(zeitenliste, zeiger):
                innen, verschieden = pruefe(modell, t, delta, v, eps, c)
                n += 1
                dreh += int(innen)
                pz += int(verschieden)
                leser += int(t >= 0)
                null += int(v == 0)
                rueck += int(v < 0)
        assert len(raster) == (7 if modell == "R" else 9)
        assert 0 < pz < dreh
        result[modell] = dict(Zustaende=n, EL_Zeilen=4*n, Impulse=4*n, Energien=n,
                              Schalterimpuls_4=n, Drehung_innen=dreh, Flugimpuls_ungleich_c=pz,
                              Stillstand=null, Rueckwaertslauf=rueck, Rueckleseproben=leser,
                              Flugraster=raster)
    gesamt = {k: sum(d[k] for d in result.values())
              for k in ("Zustaende", "EL_Zeilen", "Impulse", "Energien")}
    return dict(**gesamt, Modelle=result, Reihenfolge=["u", "z", "r", "b"],
                Zeiger=[dict(delta=str(d), v=str(v)) for d, v in zeiger],
                Energie_mit_Schalter="4 + c^2/2 + 2 v^2", Gegenproben=gegenproben())


if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2, sort_keys=True))
