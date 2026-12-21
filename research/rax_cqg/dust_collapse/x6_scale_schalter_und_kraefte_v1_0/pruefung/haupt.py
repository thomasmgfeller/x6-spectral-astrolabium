# SPDX-License-Identifier: Apache-2.0
"""Schalterphase und Kraft im R+-Hauptkontakt, unbelasteter W0-Block.

Ausgangspunkt ist die gelöste volle Drehung. Am Beginn der Abschaltrampe
wird zum Hamilton-Feld übergegangen. Die Uhr bleibt dynamisch. Die Kräfte
in den Messachsen und die kanonischen Impulsableitungen werden getrennt.
"""
from fractions import Fraction as F
from math import isfinite
from flug import g, gp, profil, schritt, energie, abstand
from fehlkontakt import C, M  # Fall #591, W0, S1-01-N25

CFLUG = 7/8
EPS = -1/16
T0 = 11/16
ENDE = 3/4


def form(z):
    a, b, k, dk = profil((32*z-1)/24)
    return a, b, k*(4/3), dk*(16/9)


def voll(t, sigma):
    """Vor der Abschaltung bei u=11/16 oder nach vollständigem Tausch."""
    u = t+sigma
    z = CFLUG*t-1/8+EPS
    a, b, k, _ = form(z)
    Q, B = (C, 0., 9+t, 0., 0., 4.), (0., 0., 4+u, 0., 0., 4.)
    U = tuple(a*i+b*j for i, j in zip(Q, B))
    V = tuple(-b*i+a*j for i, j in zip(Q, B))
    return (u, 4., z, CFLUG+k*4*(5-sigma))+U+V


def daten(q):
    u, pu, z, pz = q[:4]
    U, V = q[4:10], q[10:]
    k, dk = form(z)[2:]
    assert U[1] == V[1] == U[4] == V[4] == 0.
    assert U[0]**2+V[0]**2 < .25  # physische und gedrehte Wände flach
    lam = g(16*u)-g(16*u-11)
    lp = 16*(gp(16*u)-gp(16*u-11))
    L = sum(U[i]*V[i+3]-V[i]*U[i+3] for i in range(3))
    J = sum(m*(U[i]**2+V[i]**2) for i, m in enumerate(M))
    D = 1+lam*(1-lam)*k*k*J
    dz = (pz-lam*k*L)/D
    return U, V, k, dk, lam, lp, L, J, D, dz


def feld(q, werte=None):
    U, V, k, dk, lam, lp, L, J, D, dz = werte or daten(q)
    w = lam*k*dz
    eta = lam*(1-lam)*k*k*dz*dz
    dpz = lam*dk*dz*(L+(1-lam)*k*J*dz)
    dpu = lp*(k*L*dz+.5*(1-2*lam)*k*k*J*dz*dz)
    du = tuple(U[i+3]/m+w*V[i] for i, m in enumerate(M))
    dv = tuple(V[i+3]/m-w*U[i] for i, m in enumerate(M))
    pu = tuple(w*V[i+3]+eta*m*U[i] for i, m in enumerate(M))
    pv = tuple(-w*U[i+3]+eta*m*V[i] for i, m in enumerate(M))
    return (q[1]/4, dpu, dz, dpz)+du+pu+dv+pv


def diagnose(q):
    """L ist konstant. Messgrössen am Gitter, keine Zeitdifferenzen."""
    werte = daten(q)
    U, V, k, dk, lam, lp, L, J, D, dz = werte
    dq = feld(q, werte)
    dlam = lp*dq[0]
    dJ = 2*sum(U[i]*U[i+3]+V[i]*V[i+3] for i in range(3))
    dD = (1-2*lam)*dlam*k*k*J+lam*(1-lam)*(2*k*dk*dz*J+k*k*dJ)
    ddz = (dq[3]-(dlam*k+lam*dk*dz)*L-dD*dz)/D
    w = lam*k*dz
    dw = dlam*k*dz+lam*dk*dz*dz+lam*k*ddz
    # m*U'' = P_U' + m*(w'V + wV'), entsprechend für V.
    au = tuple(dq[7+i]+m*(dw*V[i]+w*dq[10+i]) for i, m in enumerate(M))
    av = tuple(dq[13+i]-m*(dw*U[i]+w*dq[4+i]) for i, m in enumerate(M))
    kraefte = (abs(dq[1]), abs(dq[3]), abs(ddz),
               max(map(abs, dq[7:10]+dq[13:16])), max(map(abs, au+av)))
    H = q[1]**2/8+.5*D*dz**2+energie(U)+energie(V)
    return H, L, kraefte


def ende(q, h):
    """Bis zum ersten Erreichen von u=3/4 oder bis zum ersten Stillstand."""
    neu = schritt(feld, q, h)
    if neu[0] < ENDE and neu[1] > 0:
        return neu, h, None
    lo, hi = 0., h
    for _ in range(40):
        dt = (lo+hi)/2
        test = schritt(feld, q, dt)
        if test[0] >= ENDE or test[1] <= 0:
            neu, hi = test, dt
        else:
            lo = dt
    return neu, hi, ('Umkehr' if neu[1] <= 0 else 'Kopie')


def rechnung(sigma, n):
    t = T0-sigma
    q = voll(t, sigma)
    maxima = (0.,)*5
    drift = 0.
    for _ in range(n//4):
        H, L, neu = diagnose(q)
        drift = max(drift, abs(H-6-CFLUG**2/2), abs(L-4*(5-sigma)))
        maxima = tuple(map(max, maxima, neu))
        q, dt, ziel = ende(q, 1/n)
        t += dt
        if ziel:
            H, L, neu = diagnose(q)
            drift = max(drift, abs(H-6-CFLUG**2/2), abs(L-4*(5-sigma)))
            maxima = tuple(map(max, maxima, neu))
            return q, t, ziel, drift, maxima
    raise ArithmeticError('Kein Ereignis in der Testzeit.')


def schranken(n=1024):
    """Rationale Intervalle auf jeder Teilstrecke des vollen Kontakts.

    Gilt für W0 bei 0 <= sigma <= 1/112 und dem angegebenen Anflug.
    Weder die Vorzone noch ausserhalb dieses Vertrags liegende Bahnen
    sind Gegenstand der analytischen Schranken.
    """
    from vierstoss import Intervall as I
    from math import ceil, floor

    def g7(x):
        return x**4*(35+x*(-84+x*(70-20*x)))

    def betrag(a):
        return max(abs(a.lo), abs(a.hi))

    c = F(7, 8)
    sig = I(F(0), F(1, 112))
    werte = [F(0)]*5
    belege = [F(0)]*5
    for i in range(n):
        x = I(F(i, n), F(i+1, n))
        j = I(g7(x.lo), g7(x.hi))
        r = x*(1-x)
        jp = F(8, 3)*140*r**3
        jpp = F(64, 9)*420*r**2*(1-2*x)
        inv = I(1/(1+j.hi**2), 1/(1+j.lo**2))
        a = (1-j*j)*inv
        b = 2*j*inv
        k = 2*jp*inv
        kp = 2*jpp*inv-4*j*jp**2*inv**2
        w, wp = c*k, c*c*kp
        t = F(1, 4)+F(3, 7)*x
        Q, B = 9+t, 4+t+sig
        U, V = a*Q+b*B, a*B-b*Q
        # Komponentenmaximum der Zeiger. Die Wände liefern abweichend
        # pro Komponente höchstens (|w'|+w²)*9/(40*16).
        paare = (k, kp, c*kp*4*(5-sig), 4*w*(a+b), 4*w*(a-b),
                 4*(-w*w*U+wp*V+2*w*(a-b)),
                 4*(-w*w*V-wp*U-2*w*(a+b)))
        for m, p in enumerate(paare):
            idx = (0, 1, 2, 3, 3, 4, 4)[m]
            werte[idx] = max(werte[idx], betrag(p))
            # Eine Untergrenze gilt schon aus einem einzigen Intervall
            # mit festem Vorzeichen für die jeweilige Komponente.
            belege[idx] = max(belege[idx], p.lo, -p.hi)
        assert F(9, 640)*(betrag(wp)+betrag(w)**2) < 4
    namen = ('kappa', 'kappa_z', 'P_z_Punkt', 'P_innen_Punkt', 'M_q_innen_zweipunkt')
    return {k: [floor(100*a)/100, ceil(100*b)/100]
            for k, a, b in zip(namen, belege, werte, strict=True)}


def lag(q, dq):
    """Direkte Lagrangefunktion im Überlapp der beiden offenen Rampen."""
    u, z = q[0], q[2]
    U, V = q[4:7], q[10:13]
    du, dz = dq[0], dq[2]
    dU, dV = dq[4:7], dq[10:13]

    def g7(x):
        return x**4*(35+x*(-84+x*(70-20*x)))

    x = (32*z-1)/12
    lam = 1-g7(16*u-11)
    k = (16/3)*140*(x*(1-x))**3/(1+g7(x)**2)
    omega = k*dz
    frei = sum(m*(dU[i]**2+dV[i]**2)/2 for i, m in enumerate(M))
    tausch = sum(m*((dU[i]-omega*V[i])**2+(dV[i]+omega*U[i])**2)/2
                 for i, m in enumerate(M))
    return 2*du**2+dz**2/2+(1-lam)*frei+lam*tausch-2*(U[1]**2+V[1]**2)


def vergleich(q):
    """Prüfe P und P' über partielle Ableitungen von L bei festem q bzw. q'."""
    assert T0 < q[0] < ENDE and 1/32 < q[2] < 13/32
    dq = feld(q)
    fehler = 0.
    for i, j in ((0, 1), (2, 3), (4, 7), (5, 8), (6, 9),
                 (10, 13), (11, 14), (12, 15)):
        a, b = list(q), list(dq)
        h = 1.e-24
        a[i] += 1j*h
        b[i] += 1j*h
        fehler = max(fehler, abs(lag(a, dq).imag/h-dq[j]),
                     abs(lag(q, b).imag/h-q[j]))
    return fehler


def vorzone(sigma):
    """Stellung u=T+sigma vor dem Hauptkontakt. T=0 ist der feste Bezug."""
    def z(u):
        return F(7, 8)*(u-sigma)-F(3, 16)
    assert z(F(-1, 2)) >= -F(13, 16)
    assert z(F(-1, 4)) <= -F(17, 64)
    assert z(sigma) == -F(3, 16) > -F(13, 64)
    assert z(F(1, 16)) <= F(1, 32)
    assert z(sigma-F(1, 56)) == -F(13, 64)
    assert (z(F(0)) >= -F(13, 64)) == (sigma <= F(1, 56))
    assert (z(F(11, 16)) >= F(13, 32)) == (sigma <= F(1, 112))


def run():
    faelle = {}
    namen = ('P_u_Punkt', 'P_z_Punkt', 'z_Zweipunkt', 'P_innen_Punkt',
             'M_q_innen_zweipunkt')
    for sig in (F(0), F(1, 128), F(1, 112), F(1, 64), F(1, 56), F(1, 32),
                F(1, 16), F(5, 64), F(1, 8)):
        vorzone(sig)
        sigma = float(sig)
        a, t0, art0, drift0, k0 = rechnung(sigma, 16384)
        q, t, art, drift, k = rechnung(sigma, 32768)
        assert art == art0 and max(abstand(a, q), abs(t-t0), drift, drift0) < 1e-8
        assert all(isfinite(x) for x in q+k)
        assert all(abs(x-y) < .001*max(1., y) for x, y in zip(k0, k))
        if sig <= F(1, 112):
            assert art == 'Kopie' and q[1] == 4.
            assert abs(q[6]-4.75) < 1e-12 and abs(t+sigma-.75) < 1e-12
        else:
            probe = schritt(feld, voll(T0-sigma, sigma), 1/1024)
            assert vergleich(probe) < 1.e-8
            if sig <= F(1, 16):
                assert art == 'Kopie' and q[1]/4 < .9999999
            else:
                assert art == 'Umkehr' and feld(q)[1] < -380 and q[0] < .731
        faelle[str(sig)] = dict(
            Vorzone_fertig_bei_u_null=sig <= F(1, 56),
            Kontakt_voll_freigegeben=sig <= F(1, 112), Ereignis=art,
            T=round(t, 10), u=round(q[0], 10), Schaltertempo=round(q[1]/4, 10),
            Schalterkraft=round(feld(q)[1], 8), z=round(q[2], 10),
            Flugtempo=round(feld(q)[2], 10), R_lokal=round(q[6], 10),
            P_R_lokal=round(q[9], 10),
            Spitze_ab_Abschaltbeginn_am_feinen_Gitter={
                n: round(v, 5) for n, v in zip(namen, k)})
    grenzen = schranken()
    assert grenzen['P_z_Punkt'][0] > 1700 and grenzen['M_q_innen_zweipunkt'][1] < 3500
    return dict(c='7/8', epsilon='-1/16', Last='W0', C=C,
                Kontaktgrenzen=['1/32', '13/32'], Faelle=faelle,
                Schritte_pro_Einheit=[16384, 32768],
                Endwert_Zeit_Energie_Drehimpuls_Fehler_unter='1e-8',
                Impuls_und_Kraftvergleich_unter='1e-8',
                Abschaltspitzen_Gitterdifferenz_geteilt_durch_max_1_Feinwert_unter='1e-3',
                Phasen_fuer_rationale_Schranken=['0', '1/112'],
                Rationale_Zellen=1024,
                Komponentenmaxima_ueber_vollen_Kontakt=grenzen,
                Hinweise='Die Vorzone ist in allen Fällen bei T=0 fertig. '
                         'Die Zeitrechnung beginnt bei u=11/16 und endet beim '
                         'ersten Erreichen der Kopierstellung oder der Umkehr. '
                         'Kopie bedeutet nur das Erreichen von u=3/4. '
                         'Gitterspitzen der Abschaltung sind Stichproben. '
                         'Die rationalen Schranken gelten nur im angegebenen '
                         'Phasenintervall. Impulse und Kräfte in den sechs '
                         'Überlappfällen durch komplexen Schritt an L geprüft.')
