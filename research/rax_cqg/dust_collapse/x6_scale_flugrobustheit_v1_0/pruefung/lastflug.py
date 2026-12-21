# SPDX-License-Identifier: Apache-2.0
"""Modell L. Zwei unabhängige Wege von u=-17/16 bis u=-1/2.

Direkte RK4-Integration beider Newton-Gleichungen. Die Referenz benutzt
dagegen die getrennten Energieintegrale. Für diese Integrale werden
Simpson-Rest, ganzzahlige Wurzeleinschliessung und Rundung berücksichtigt.
Die Bahnkontrollen sind numerische Stichproben für fünf gewählte Eingaben.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

START, ENDE = F(-17, 16), F(-1, 2)
SKALA = 1 << 68
N = 1 << 17
FALL = (
    ("langsam", 31, 127, -1, -1),
    ("schnell", 33, 129, 1, 1),
    ("nominal", 32, 128, 0, 0),
    ("Flug_langsam", 31, 129, 1, -1),
    ("Zeiger_langsam", 33, 127, -1, 1),
)


def rest4(h):
    # f=(p²-Kg)^(-1/2) <= h. Auf [0,1] gilt 0<K<=1 und für
    # |g'|,...,|g''''| folgen aus g'=140 x³(1-x)³ die folgenden Grenzen.
    a, b, c, d = F(35, 16), F(105, 4), 210, 1260
    return (F(105, 16)*h**9*a**4+F(45, 4)*h**7*a*a*b
            +F(9, 4)*h**5*b*b+3*h**5*a*c+F(1, 2)*h**3*d)


@lru_cache(maxsize=None)
def stufenzeit(p, K, L):
    """Rationale Einschliessung von L ∫₀¹ (p²-Kg(x))^(-1/2) dx."""
    h = 2 if p*p-K >= F(1, 4) else 8
    assert p*p-K >= F(1, h*h) and 0 < K <= 1 and N % 2 == 0
    # g(i/N) hat den gemeinsamen Nenner N^7.
    den = 128**2
    assert (den*p*p).denominator == (den*K).denominator == 1
    A = int(den*p*p)*N**7
    B = int(den*K)
    zaehler = SKALA**2*den*N**7
    s0, s1, s2 = 35*N**3, -84*N**2, 70*N
    summe = 0
    for i in range(N+1):
        g = i**4*(s0+i*(s1+i*(s2-20*i)))
        wert = isqrt(zaehler//(A-B*g))
        gewicht = 1 if i in (0, N) else 4 if i % 2 else 2
        summe += gewicht*wert
    unten = L*summe/(3*N*SKALA)
    # Positive Simpson-Gewichte mit Summe 3N.
    fehler = L*rest4(h)/(180*N**4)
    return unten-fehler, unten+L/SKALA+fehler


def referenz(p, K, L, ein, ort):
    t0, t1 = stufenzeit(p, K, L)
    aus = ein+t0, ein+t1
    q = p*p-K
    s = isqrt(q.numerator*SKALA**2//q.denominator)
    tempo = F(s, SKALA), F(s+1, SKALA)
    assert START < ein < aus[0] <= aus[1] < ENDE
    endort = (ort+tempo[0]*(ENDE-aus[1]), ort+tempo[1]*(ENDE-aus[0]))
    return ((ein, ein), aus, endort, tempo)


def kraft(x):
    if x <= 0.0 or x >= 1.0:
        return 0.0
    y = x*(1.0-x)
    return -140.0*(y*y*y)


def potential(x):
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    t = min(x, 1.0-x)
    g = t**4*(35+t*(-84+t*(70-20*t)))
    return g if x <= 0.5 else 1.0-g


def rk4(q, v, dt, faktor, skala, offset):
    """Klassisches RK4 für (q',v')=(v,F(q))."""
    a = faktor*kraft(skala*q+offset)
    q2, v2 = q+dt*v/2, v+dt*a/2
    b = faktor*kraft(skala*q2+offset)
    q3, v3 = q+dt*v2/2, v+dt*b/2
    c = faktor*kraft(skala*q3+offset)
    q4, v4 = q+dt*v3, v+dt*c
    d = faktor*kraft(skala*q4+offset)
    Q = q+dt*(v+2*v2+2*v3+v4)/6
    V = v+dt*(a+2*b+2*c+d)/6
    assert min(v, v2, v3, v4, V) > 0 and q <= min(q2, q3, q4) and Q > q
    return Q, V, max(q4, Q)


def schnitt(u, dt, a, v, b, w, ziel):
    """Ereigniszeit im aktuellen Schritt aus kubischer Hermite-Interpolation."""
    assert a <= ziel <= b
    # Positive Differenzen der vier Bézier-Kontrollwerte.
    assert dt*(v+w) < 3*(b-a)
    lo, hi = 0.0, 1.0
    for _ in range(45):
        t = (lo+hi)/2
        x = a+t*t*(3-2*t)*(b-a)+dt*t*(1-t)*((1-t)*v-t*w)
        if x < ziel:
            lo = t
        else:
            hi = t
    return u+dt*(lo+hi)/2


def integration(c, v, eps, delta, n):
    dt = 1.0/n
    z, dz = float(START*c-F(1, 8)+eps), float(c)
    r, dr = float(4+START*v+delta), float(v)
    assert z < -15/16 and r < 3
    zstart = z
    c2, v2 = dz*dz, dr*dr
    vz, vr = [], []
    energie = 0.0
    for i in range(int(START*n), int(ENDE*n)):
        Z, W, zmax = rk4(z, dz, dt, 1, 16, 15)
        R, V, _ = rk4(r, dr, dt, 31, 64, -192)
        # Auch alle Zwischenstufen liegen bei χ=1 und vor der Drehung.
        assert -5/4 <= z and zmax <= -17/64 and i+1 <= -n//2
        if len(vz) < 2:
            ziel = (-15+len(vz))/16
            if Z >= ziel:
                vz.append(schnitt(i/n, dt, z, dz, Z, W, ziel))
        if len(vr) < 2:
            ziel = 3+len(vr)/64
            if R >= ziel:
                vr.append(schnitt(i/n, dt, r, dr, R, V, ziel))
        z, dz, r, dr = Z, W, R, V
        ez = 0.5*(dz*dz-c2)+potential(16*z+15)/16
        er = 2*(dr*dr-v2)+31*potential(64*r-192)/16
        energie = max(energie, abs(ez)+abs(er))
    assert len(vz) == len(vr) == 2 and z >= -7/8 and r >= 3+1/64
    return (vz+[z, dz], vr+[r, dr]), energie, zstart


def abstand(wert, intervall):
    x = F.from_float(wert)
    return max(abs(x-grenze) for grenze in intervall)


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne Python-Optimierung starten.")
    faelle, breite = [], F(0)
    schritte = (32768, 65536)
    maxima = []
    for name, ic, iv, ie, idelta in FALL:
        c, v, eps, delta = F(ic, 32), F(iv, 128), F(ie, 64), F(idelta, 64)
        ref = (referenz(c, F(1, 8), F(1, 16), (-F(13, 16)-eps)/c, -F(7, 8)),
               referenz(v, F(31, 32), F(1, 64), (-1-delta)/v, 3+F(1, 64)))
        breite = max(breite, *(q[1][1]-q[1][0] for q in ref))
        info = dict(Fall=name, c=str(c), v=str(v), epsilon=str(eps), delta=str(delta))
        for j, n in enumerate(schritte):
            bahn, E, zstart = integration(c, v, eps, delta, n)
            fehler = [max(abstand(num[k], soll[k]) for num, soll in zip(bahn, ref))
                      for k in range(4)]
            if j == len(maxima):
                maxima.append([F(0), F(0), F(0), 0.0])
            maxima[j] = [max(a,b) for a,b in zip(maxima[j], [max(fehler[:2]), *fehler[2:], E])]
        assert ref[1][1][1] < ref[0][0][0]
        info["Flug"] = [round(w, 10) for w in bahn[0]]
        info["Zeiger"] = [round(w, 10) for w in bahn[1]]
        info["z_Start"] = round(zstart, 10)
        faelle.append(info)
    # Ausgegeben werden konservative, auf beiden Gittern direkt geprüfte
    # Schranken. Sie beziehen sich auf die ungerundeten Stichproben.
    assert breite < F(14, 10**15)
    grenzwerte = ((1, 5, 5, 5), (1, 5, 5, 5))
    kontrollen = []
    for n, m, g, den in zip(schritte, maxima, grenzwerte, (10**11, 10**12), strict=True):
        schranken = [F(a, den) for a in g]
        assert all(x < y for x, y in zip(m, schranken, strict=True)), (n, m)
        kontrollen.append(dict(Schritte_je_Einheit=n, Schritte_je_Fall=int((ENDE-START)*n),
                               Zeiten_unter=float(schranken[0]), Lage_unter=float(schranken[1]),
                               Tempo_unter=float(schranken[2]), Energierest_unter=float(schranken[3])))
    return dict(Faelle=faelle, Reihenfolge=["Eintritt", "Austritt", "Endlage", "Endtempo"],
                Zeitfenster=[str(START), str(ENDE)], Gitter=kontrollen,
                Referenzbreite_unter=1.4e-14, Simpson_Teilintervalle=N,
                Ereignisse_je_Gitter=4*len(FALL), Maskenplateau=True, Beide_Stufen_geladen=True)
