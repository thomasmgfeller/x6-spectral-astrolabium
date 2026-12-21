# SPDX-License-Identifier: Apache-2.0
"""Eine ruhende Auslaufachse mit der freien Archivuhr aus #588 laden.

Bei unverändertem Tempo ist R_A=τ−1+δ und H=R_A−(t−1)=T+δ. Der feste
Bezug t ist kein Zeitargument der Wirkung. Die Reihenfolge der Messachsen
lautet (R_A,z,a). Der Schalter des Arbeitsblocks kommt hier nicht vor.
"""
from fractions import Fraction as F
from itertools import product
from mechanik import Jet, shape, tj
from reserve import rampe


def maske(z):
    return shape(32*z-13)[0]-shape(16*z-18)[0]


def lag(q, vel, t, fehler=None):
    R, z, a = q
    dR, dz, da = vel
    H = R-(t-1)
    B, f, fp, A = rampe(H-F(5, 4))
    D = a+F(11, 4)-B
    V = 2*(1-f**2)+A*D**2
    if fehler != "ohne_Antrieb":
        V -= 4*fp*D
    chi = maske(z)
    basis = 0 if fehler == "ohne_Flugstufe" else 2*(1-shape(4*z-2)[0])
    return 2*dR**2+dz**2/2+2*da**2-chi*V-(1-chi)*basis


def messen(x, t, fehler=None):
    def var(k, impuls):
        q = [Jet(w.v, w.t, int(i == k and not impuls)) for i, w in enumerate(x)]
        v = [Jet(w.t, w.tp, int(i == k and impuls)) for i, w in enumerate(x)]
        return lag(q, v, t, fehler)
    werte = [var(i, True) for i in range(3)]
    p = [w.p for w in werte]
    H = sum(a*b.t for a, b in zip(p, x, strict=True))-werte[0].v
    el = [w.tp-var(i, False).p for i, w in enumerate(werte)]
    return el, p, H


def bahn(T, w, eta, delta, t):
    R = tj(t+T-1+delta, 1)
    z = tj(w*T-F(1, 8)+eta, w)
    B, f, fp, _ = rampe(R-(t-1)-F(5, 4))
    return [R, z, B-F(11, 4)], f.v, fp.v


def randzeiten():
    # Die Extremwerte folgen aus der Monotonie in jeder unabhängigen
    # Variablen. Ortsgrenzen sind für alle Flüge gleich. Die Zeitabstände
    # werden innerhalb ein und desselben Flugs gebildet.
    Tmin, Tmax = F(47, 64), F(65, 64)
    wmin, wmax = F(7, 8), F(9, 8)
    emin, emax = F(-71, 1000), F(1, 16)
    zmin = wmin*Tmin-F(1, 8)+emin
    zmax = wmax*Tmax-F(1, 8)+emax
    davor = Tmin-(F(7, 16)+F(1, 8)-emin)/wmin
    danach = (F(9, 8)+F(1, 8)-emax)/wmax-Tmax
    bis_tausch = (F(5, 4)-F(19, 16))/wmax
    assert F(7, 16) < zmin < zmax < F(9, 8)
    assert (davor, danach, bis_tausch) == (F(83, 8000), F(23, 576), F(1, 18))
    return dict(T_Anlauf=[str(Tmin), str(Tmax)], z_Anlauf=[str(zmin), str(zmax)],
                Plateau=["7/16", "9/8"], Mindestzeit_vor_Anlauf=str(davor),
                Mindestzeit_nach_Anlauf=str(danach), Mindestzeit_bis_Tausch=str(bis_tausch))


def gegenproben():
    tests = []
    for name, T, w, eta, delta in [
        ("ohne_Antrieb", F(7, 8), F(1), F(0), F(0)),
        ("ohne_Flugstufe", F(35, 64), F(1), F(0), F(0)),
        ("verschobene_Zusatzlage", F(7, 8), F(1), F(0), F(0)),
        ("Phase_ausserhalb", F(185, 256), F(7, 8), F(-71, 1000), F(1, 32)),
    ]:
        x, _, _ = bahn(T, w, eta, delta, 9)
        if name == "verschobene_Zusatzlage":
            x[2] += F(1, 1024)
        el = messen(x, 9, name)[0]
        if name == "verschobene_Zusatzlage":
            assert el[0] != 0
        elif name == "ohne_Flugstufe":
            assert el[1] != 0
        else:
            assert el[2] != 0
        tests.append(dict(Fall=name, EL_Rest=list(map(str, el))))
    return tests


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne Python-Optimierung starten.")
    tempo = [F(7, 8), F(1), F(9, 8)]
    versatz = [F(-71, 1000), F(0), F(1, 16)]
    phase = [F(-1, 64), F(0), F(1, 64)]
    n = rampen = raender = wechsel = 0
    for w, eta, delta in product(tempo, versatz, phase):
        # Neun Anlaufpunkte einschliesslich beider Nähte. Beide räumlichen
        # Schaltbereiche mit ihren Rändern, alte Leseebene und Tauschbeginn.
        zeiten = {F(3, 4)+F(i, 32)-delta for i in range(9)}
        orte = (F(13, 32), F(27, 64), F(7, 16), F(5, 8),
                F(9, 8), F(37, 32), F(19, 16), F(5, 4))
        zeiten.update((z+F(1, 8)-eta)/w for z in orte)
        for T in sorted(zeiten):
            x, f, fp = bahn(T, w, eta, delta, 9)
            el, p, E = messen(x, 9)
            R, z, a = x
            H = R.v-8
            assert H == T+delta and (a.t, a.tp) == (f, fp)
            assert not any(el) and p == [4, w, 4*f]
            assert E == 4+w*w/2
            if F(3, 4) <= H <= 1:
                assert maske(z).v == 1
                rampen += 1
                raender += int(H == F(3, 4) or H == 1)
            if 0 < maske(z).v < 1:
                assert H < F(3, 4) or H > 1
                wechsel += 1
            if H <= F(3, 4):
                assert (a.v, a.t, a.tp) == (F(7, 8), 0, 0)
            if H >= 1:
                assert (a.v, a.t, a.tp) == (T+delta, 1, 0)
            n += 1
    assert (raender, wechsel) == (54, 54)
    return dict(Zustaende=n, EL_Zeilen=3*n, Impulse=3*n, Energien=n,
                Anlauf_mit_Raendern=rampen, Zeitraender=raender,
                Maskenwechsel_innen=wechsel, Flugtempo=list(map(str, tempo)),
                Flugversatz=list(map(str, versatz)), Archivphase=list(map(str, phase)),
                Achsen=["R_A", "z", "a"], Energie_mit_Archiv="4 + w^2/2",
                Zeitgrenzen=randzeiten(), Gegenproben=gegenproben())


if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2, sort_keys=True))
