# SPDX-License-Identifier: Apache-2.0
"""Vier glatte Kräfte am W-Anschluss. Zeit t=0…4 nach dem Schreiben.

Gleiche Flächen und Abstände wie in W4 aus #588, um 3/20 vorgezogen.
Als Fläche einer Glocke dient der ursprüngliche Einzelimpuls. Auf dem
Kraftträger ist der Anschluss vollständig geöffnet, also ohne Schalterterm.
Phasenraumreihenfolge (Y,D,R,p_Y,p_D,p_R), dazu die akkumulierte Arbeit.
"""
import functools
import json
import math


# Zentren in Zwanzigsteln, Flächen in Hundertsteln. Halbbreite 1/20.
PULSE = ((47, 18), (49, -20), (52, 7), (57, -5))


def glocke(x):
    """Ableitung von H=(1+tanh(2x/(1−x²)))/2, ausserhalb null.

    Integral 1, Maximum 1 bei x=0. Aus cosh²(w) ≥ 1+w² folgt
    H'(x) ≤ (1+x²)/((1−x²)²+4x²) = 1/(1+x²).
    """
    if abs(x) >= 1.:
        return 0.
    d = 1.-x*x
    e = math.exp(-4.*abs(x)/d)
    return 4.*e*(1.+x*x)/(d*(1.+e))**2


def kraft(t):
    for mitte, impuls in PULSE:
        x = 20.*t-mitte
        if abs(x) < 1.:
            return impuls/5.*glocke(x)
    return 0.


def energie(q):
    y, d, r, py, pd, pr = q[:6]
    return 8.*(py*py+pd*pd)+pr*pr/8.+2.*d*d+32.*max(0., abs(y)-.5)**4


def feld(q, p):
    y, d, r, py, pd, pr, arbeit = q
    x = r-7.
    if 0. < x < 1.:
        g = x**4*(35.+x*(-84.+x*(70.-20.*x)))
        gp = 140.*(x*(1.-x))**3
    else:
        g, gp = float(x >= 1.), 0.
    wand = math.copysign(128.*max(0., abs(y)-.5)**3, y)
    dy, dd, dr = 16.*py, 16.*pd, pr/4.
    # Die Arbeit folgt der Geschwindigkeit des Anschlusses x=Y−gD/4.
    dx = dy-(g*dd+gp*d*dr)/4.
    return dy, dd, dr, p-wand, -4.*d-g*p/4., -gp*d*p/4., p*dx


def schritt(q, h, links, mitte, rechts):
    """RK4 auf sechs kanonischen Variablen und der Arbeitsquadratur."""
    def versatz(k, faktor):
        return tuple(x+faktor*v for x, v in zip(q, k, strict=True))
    k1 = feld(q, links)
    k2 = feld(versatz(k1, h/2.), mitte)
    k3 = feld(versatz(k2, h/2.), mitte)
    k4 = feld(versatz(k3, h), rechts)
    return tuple(x+h*(a+2.*(b+c)+d)/6.
                 for x, a, b, c, d in zip(q, k1, k2, k3, k4, strict=True))


@functools.lru_cache(maxsize=5)
def gitter(n):
    """Schrittweite höchstens 1/n. Ränder und Maxima werden exakt besucht."""
    if not isinstance(n, int) or n <= 0:
        raise ValueError("n muss eine positive ganze Zahl sein.")
    netz = []
    for mitte, impuls in PULSE:
        for j in (mitte-1, mitte):
            zeiten = [j/20.]
            zeiten.extend(i/n for i in range(j*n//20+1, ((j+1)*n+19)//20))
            zeiten.append((j+1)/20.)
            for a, b in zip(zeiten, zeiten[1:]):
                netz.append((a, b, kraft(a), kraft((a+b)/2.), kraft(b)))
    return tuple(netz)


def integrieren(zustand, n, rueckwaerts=False):
    """Die Rückrechnung benutzt dieselbe externe Kraft zur selben Zeit."""
    q = tuple(zustand)+(0.,)
    e0 = energie(q)
    fehler = spitze = 0.
    t, ende = (4., 0.) if rueckwaerts else (0., 4.)

    def kontrollieren():
        nonlocal fehler
        fehler = max(fehler, abs(energie(q)-e0-q[6]))

    def frei(dt):
        nonlocal q
        if not dt:
            return
        y, d, r, py, pd, pr, arbeit = q
        ziel = y+16.*py*dt
        if max(abs(y), abs(ziel)) <= .5:
            # Lineare Y-Bahn und freie Feder mit Kreisfrequenz 8.
            cosinus, sinus = math.cos(8.*dt), math.sin(8.*dt)
            q = (ziel, d*cosinus+2.*pd*sinus, r+pr*dt/4.,
                 py, pd*cosinus-.5*d*sinus, pr, arbeit)
            kontrollieren()
        else:
            anzahl = math.ceil(abs(dt)*n)
            for i in range(anzahl):
                q = schritt(q, dt/anzahl, 0., 0., 0.)
                kontrollieren()

    netz = gitter(n)
    for a, b, links, mitte, rechts in (reversed(netz) if rueckwaerts else netz):
        if rueckwaerts:
            a, b, links, rechts = b, a, rechts, links
        frei(a-t)
        q = schritt(q, b-a, links, mitte, rechts)
        spitze = max(spitze, abs(links), abs(mitte), abs(rechts))
        kontrollieren()
        t = b
    frei(ende-t)
    if not all(math.isfinite(x) for x in q):
        raise ArithmeticError("Nicht endlicher Zustand")
    return q[:6], q[6], fehler, spitze


def lauf(delta, xi, C, n=8192):
    """Endzustand t=4, Arbeit, maximaler Bilanzfehler und Spitzenkraft."""
    start = (float(C), 0., 5.+delta, 0., 0., 4.*(1.+xi))
    return integrieren(start, n)


def abstand(a, b):
    return max(abs(x-y) for x, y in zip(a, b, strict=True))


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne Python-Optimierung starten.")
    C = -0.1103383616705
    assert sum(abs(p) for m, p in PULSE) == 50 and sum(p for m, p in PULSE) == 0
    assert all(m+1 <= k-1 for (m, p), (k, q) in zip(PULSE, PULSE[1:]))
    assert all(kraft(m/20.) == p/5. for m, p in PULSE)
    assert all(kraft((m+s)/20.) == 0. for m, p in PULSE for s in (-1, 1))
    for n in (4096, 8192):
        # Kontrolle der Flächen mit allen Kraftwerten der Arbeitsquadratur.
        beitraege = [(b-a)*(l+4.*m+r)/6. for a, b, l, m, r in gitter(n)]
        assert abs(math.fsum(beitraege)) < 1.e-12
        assert abs(math.fsum(map(abs, beitraege))-.5) < 1.e-12
    daten = []
    for delta in (-.01, 0., .01):
        for xi in (-.01, 0., .01):
            start = (C, 0., 5.+delta, 0., 0., 4.*(1.+xi))
            q, arbeit, drift, spitze = lauf(delta, xi, C)
            wieder, zurueck, rueckdrift, kraftwert = integrieren(q, 8192, True)
            grob = lauf(delta, xi, C, 4096)
            assert spitze == kraftwert == 4.
            assert max(drift, rueckdrift, grob[2]) < 1.e-12
            assert abstand(start, wieder) < 1.e-12 and abs(arbeit+zurueck) < 1.e-12
            assert abstand(q, grob[0]) < 1.e-12 and abs(arbeit-grob[1]) < 1.e-12
            # Die Y-Bewegung ist die Faltung der verschobenen W4-Bahn mit
            # der nichtnegativen Glocke. Die Verschiebung bleibt in [0,11/25].
            assert abs(q[0]-C-.44) < 1.e-12 and abs(q[3]) < 1.e-12
            assert arbeit < -.0007
            daten.append(dict(delta=delta, xi=xi, Arbeit=round(arbeit, 11),
                              Endzustand=[round(x, 10) if abs(x) >= 5.e-11 else 0. for x in q]))
    return dict(Pulse=[dict(Zeit=m/20., Flaeche=p/100.) for m, p in PULSE],
                Halbbreite="1/20", Stuetzintervall=["23/10", "29/10"],
                Spitzenkraft=4, Absolutes_Impulsbudget="1/2", C=C,
                Beispiele=daten, Schritte_pro_Einheit=[4096, 8192],
                RK4_Schritte_in_den_Pulsen=[len(gitter(n)) for n in (4096, 8192)],
                Energiebilanz_unter="1e-12", Ruecklauf_Zustand_und_Arbeit_unter="1e-12",
                Gittervergleich_Zustand_und_Arbeit_unter="1e-12",
                Flaechenfehler_unter="1e-12", Arbeit_im_Neunpunktraster_unter="-0.0007",
                Methode="RK4 samt Arbeitsquadratur. Zusatzteilung an Pulsrändern und Maxima. "
                        "Kraftfreie Zeiten in der flachen Wand analytisch propagiert. "
                        "Bilanz an allen Schrittenden, Rückrechnung ab dem numerischen Endzustand.")


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2, sort_keys=True))
