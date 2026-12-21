# SPDX-License-Identifier: Apache-2.0
"""Autonomer Tausch von Schalter und Referenzuhr.

Der extrapolierte RK4-Lauf entwickelt durchgehend (z,Pz,u,Pu,a,Pa) in den Messachsen.
Die unabhängige Referenz transformiert die freie Lösung und ihre Einsform.
Nur die Anfangsdaten werden in die Integration eingesetzt.
"""
from itertools import product
from math import isfinite

Z0, Z1 = 5/4, 9/4


def profil(z):
    """D, D', k, l, k', l' für K = M' M^{-1} = ((k,l),(-l,k))."""
    x = z-Z0
    if x <= 0 or x >= 1:
        return 1., 0., 0., 0., 0., 0.
    # Symmetrie der Rampe zur stabilen Auswertung am rechten Rand.
    t = min(x, 1-x)
    j = t**4*(35+t*(-84+t*(70-20*t)))
    if x > .5:
        j = 1-j
    v = x*(1-x)
    jp = 140*v**3
    jpp = 420*v**2*(1-2*x)
    m = 2*j-1
    D, Dp = (1-j)**2+j*j, 2*m*jp
    l = jp/D
    lp = (jpp-Dp*l)/D
    return D, Dp, m*l, l, 2*jp*l+m*lp, lp


def feld(q):
    z, pz, u, pu, a, pa = q
    x, y = u-2, a-2
    D, Dp, k, l, kp, lp = profil(z)
    kx, ky = k*x+l*y, k*y-l*x
    dz = pz+pu*kx+pa*ky
    dpz = -dz*(pu*(kp*x+lp*y)+pa*(kp*y-lp*x))-Dp*(pu**2+pa**2)/8
    return (dz, dpz, D*pu/4+dz*kx, -dz*(k*pu-l*pa),
            D*pa/4+dz*ky, -dz*(l*pu+k*pa))


def rk4(q, h):
    def add(v, d):
        return tuple(i+d*j for i, j in zip(q, v))
    a = feld(q)
    b = feld(add(a, h/2))
    c = feld(add(b, h/2))
    d = feld(add(c, h))
    return tuple(i+(h/6)*(j+2*(k+l)+m) for i, j, k, l, m in zip(q, a, b, c, d))


def schritt(q, h):
    """Lokale Extrapolation der RK4-Formel ohne Kenntnis der Sollbahn."""
    grob = rk4(q, h)
    fein = rk4(rk4(q, h/2), h/2)
    return tuple(y+(y-x)/15 for x, y in zip(grob, fein))


def start(w, eta, phi, p, chi, r):
    assert w > 0
    t = (Z0+1/8-eta)/w
    return Z0, w, phi+(1+p)*t, 4*(1+p), chi+(1+r)*t, 4*(1+r)


def kontakt(w, eta, phi, p, chi, r, n=512):
    """n extrapolierte RK4-Schritte im Kontakt, ungerundeter Zustand bei T=(19/8-eta)/w."""
    assert isinstance(n, int) and n > 0
    q = start(w, eta, phi, p, chi, r)
    h = (Z1-Z0)/(w*n)
    for _ in range(n):
        q = schritt(q, h)
    return q


def referenz(fall, x):
    """Freie Bahn am Sollort Z0+x, Impulse über M^T P und (M'Y)·P."""
    w, eta, phi, p, chi, r = fall
    t = (Z0+x+1/8-eta)/w
    j = 35*x**4-84*x**5+70*x**6-20*x**7
    jp = 140*x**3*(1-x)**3
    b, D = 1-j, 1-2*j+2*j*j
    X, Y = phi+(1+p)*t-2, chi+(1+r)*t-2
    u, a = 2+b*X+j*Y, 2-j*X+b*Y
    pu, pa = 4*(b*(1+p)+j*(1+r))/D, 4*(b*(1+r)-j*(1+p))/D
    pz = w-jp*((Y-X)*pu-(X+Y)*pa)
    du = b*(1+p)+j*(1+r)+w*jp*(Y-X)
    da = b*(1+r)-j*(1+p)-w*jp*(X+Y)
    return (Z0+x, pz, u, pu, a, pa), (w, du, da)


def lag(q, v):
    """Direktes L im Kontaktinneren. Inverse Lage und Geschwindigkeit."""
    z, _, u, _, a, _ = q
    dz, _, du, _, da, _ = v
    x = z-Z0
    j = x**4*(35+x*(-84+x*(70-20*x)))
    jp = 140*(x*(1-x))**3
    b, D = 1-j, (1-j)**2+j*j
    def inv(i, k):
        return (b*i-j*k)/D, (j*i+b*k)/D
    X, Y = inv(u-2, a-2)
    dX, dY = inv(du-jp*dz*(Y-X), da+jp*dz*(X+Y))
    return dz**2/2+2*(dX**2+dY**2)


def variation(q):
    """Komplexe Schritte für die drei Impulse und die drei Ortsableitungen."""
    assert Z0 < q[0] < Z1
    f = feld(q)
    h = 1.e-24
    fehler = 0.
    for i in (0, 2, 4):
        a, b = list(q), list(f)
        a[i] += 1j*h
        b[i] += 1j*h
        fehler = max(fehler, abs(lag(a, f).imag/h-f[i+1]),
                     abs(lag(q, b).imag/h-q[i+1]))
    return fehler


def abstand(q, r):
    return max(abs(x-y) for x, y in zip(q, r, strict=True))


def umkehr(q):
    return tuple(-x if i % 2 else x for i, x in enumerate(q))


def pruefung(fall, n):
    w, eta, phi, p, chi, r = fall
    H0 = w*w/2+2*(1+p)**2+2*(1+r)**2
    q0 = q = start(*fall)
    h = 1/(n*w)
    grob = q0
    lagen = impulse = tempo = energie = delta = test = 0.
    # Das grobe Gitter läuft unabhängig, bis auf die gemeinsamen Anfangsdaten.
    for i in range(n+1):
        assert all(map(isfinite, q))
        ref, geschw = referenz(fall, i/n)
        f = feld(q)
        D = profil(q[0])[0]
        H = f[0]**2/2+D*(q[3]**2+q[5]**2)/8
        assert D >= .5-1.e-15 and f[0] > .87499 and f[2] > .966
        lagen = max(lagen, abstand(q[::2], ref[::2]))
        impulse = max(impulse, abstand(q[1::2], ref[1::2]))
        tempo = max(tempo, abstand(f[::2], geschw))
        energie = max(energie, abs(H-H0))
        if i in (n//4, n//2, 3*n//4):
            test = max(test, variation(q))
        if i % 2 == 0:
            delta = max(delta, abstand(q, grob))
            if i < n:
                grob = schritt(grob, 2*h)
        if i < n:
            alt = q
            q = schritt(q, h)
            assert q[0] > alt[0] and q[2] > alt[2]
    t = (Z1+.125-eta)/w
    ende = (Z1, w, chi+(1+r)*t, 4*(1+r), 4-phi-(1+p)*t, -4*(1+p))
    rueck = umkehr(q)
    for _ in range(n):
        rueck = schritt(rueck, h)
    return dict(Lagen=lagen, Impulse=impulse, Geschwindigkeiten=tempo, Energie=energie,
                Endzustand=abstand(q, ende), Zeitumkehr=abstand(umkehr(rueck), q0),
                Gittervergleich=delta, Lagrange_Vergleich=test)


def gegenproben():
    fall = (7/8, -.071, .00624, -.00216, -1/16384, 1/16384)
    q, _ = referenz(fall, .25)
    w = fall[0]
    ohne = (q[0], w)+q[2:]
    assert abs(feld(ohne)[0]-w) > .1
    D, Dp, k, l, _, _ = profil(q[0])
    assert abs(Dp*(q[3]**2+q[5]**2)/8) > 1.
    assert abs((D-1)*(q[3]**2+q[5]**2)/8) > .1
    assert abs(k*((q[2]-2)*q[3]+(q[4]-2)*q[5])) > .1
    final, _ = referenz(fall, 1.)
    ausgang = kontakt(*fall)
    assert abstand(ausgang, final) < 1.e-10
    falsch = final[:-1]+(4*(1+fall[3]),)
    assert abstand(ausgang, falsch) > 7.
    return ['Pz durch Flugtempo ersetzt', 'D-Ableitung im Flugimpuls vergessen',
            'D im Energieterm auf eins gesetzt', 'Skalenteil von K entfernt',
            'falsches Vorzeichen im auslaufenden Zusatzimpuls']


def run():
    n = 512
    kontrollen = gegenproben()
    faelle = list(product((7/8, 9/8), (-.071, 1/16), (-.00624, .00624),
                          (-.00216, .00216), (-1/16384, 1/16384), (-1/16384, 1/16384)))
    faelle.append((1., 0., 0., 0., 0., 0.))
    grenzwerte = {}
    for fall in faelle:
        for k, v in pruefung(fall, n).items():
            grenzwerte[k] = max(grenzwerte.get(k, 0.), v)
    # Fest gewählte Ausgabeschranken für plattformunabhängige Tabellen.
    limit = dict(Lagen='5e-11', Impulse='5e-10', Geschwindigkeiten='1e-10',
                 Energie='5e-11', Endzustand='5e-11', Zeitumkehr='1e-10',
                 Gittervergleich='2e-8', Lagrange_Vergleich='1e-12')
    assert len(faelle) == 65 and set(grenzwerte) == set(limit)
    for k, wert in grenzwerte.items():
        assert wert < float(limit[k]), (k, wert)
    return dict(Faelle=len(faelle), Gitter=[n//2, n], Zustaende=len(faelle)*(n+1),
                Variationsstellen=3*len(faelle), Gegenproben=kontrollen,
                Maximalfehler_unter=limit,
                Verfahren='64 Ecken und Sollpunkt. Schrittweite 1/(n*w). Hamilton-RK4 mit lokaler Richardson-Extrapolation '
                'ohne Nachjustierung. Rücklauf mit allen umgekehrten Endimpulsen. '
                'Lagen, Impulse, Tempo und Energie auf dem feinen Gitter. Gittervergleich '
                'an gemeinsamen Zeiten. Flug und Schalter monoton, die Zusatzachse kehrt um.')
