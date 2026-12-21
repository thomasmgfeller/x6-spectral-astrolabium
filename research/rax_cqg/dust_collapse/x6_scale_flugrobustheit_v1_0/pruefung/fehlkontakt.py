# SPDX-License-Identifier: Apache-2.0
"""Negativkontrolle am unveränderten Hauptkontakt aus #588.

W0 ohne Last. Start der Abschaltrampe aus der exakten vollen Drehung.
Auch der Schalter ist dynamisch. Betrachtet wird nur das Zeitintervall
bis zur lokalen Kopie, keine implizite Festhaltung des Schaltertempos.
"""
from math import isfinite
import flug

M = (1/16, 1/16, 4.)
C = -.1103383616705  # #587, Belastung.json, S1-01-N25
T = 11/16


def start(c, eps):
    z = c*T-1/8+eps
    assert (1/8-eps)/c >= 1/16
    a, b, k, _ = flug.profil(z)
    Q, B = (C, 0., 9+T, 0., 0., 4.), (0., 0., 4+T, 0., 0., 4.)
    U = tuple(a*i+b*j for i, j in zip(Q, B))
    V = tuple(-b*i+a*j for i, j in zip(Q, B))
    L = sum(U[i]*V[i+3]-V[i]*U[i+3] for i in range(3))
    return (T, 4., z, c+k*L)+U+V


def daten(q):
    u, pu, z, pz = q[:4]
    U, V = q[4:10], q[10:]
    a, b, k, dk = flug.profil(z)
    # Beide Federachsen bleiben null und alle vier Wandlagen liegen
    # innerhalb der flachen Zone. Somit sind Potentiale und Kräfte null.
    assert U[1] == V[1] == U[4] == V[4] == 0.
    assert U[0]**2+V[0]**2 < .25
    lam = flug.g(16*u)-flug.g(16*u-11)
    lp = 16*(flug.gp(16*u)-flug.gp(16*u-11))
    L = sum(U[i]*V[i+3]-V[i]*U[i+3] for i in range(3))
    J = sum(m*(U[i]**2+V[i]**2) for i, m in enumerate(M))
    D = 1+lam*(1-lam)*k*k*J
    dz = (pz-lam*k*L)/D
    return U, V, k, dk, lam, lp, L, J, D, dz


def feld(q):
    U, V, k, dk, lam, lp, L, J, D, dz = daten(q)
    w = lam*k*dz
    eta = lam*(1-lam)*k*k*dz*dz
    dpz = lam*dk*dz*(L+(1-lam)*k*J*dz)
    dpu = lp*(k*L*dz+.5*(1-2*lam)*k*k*J*dz*dz)
    du = tuple(U[i+3]/m+w*V[i] for i, m in enumerate(M))
    dv = tuple(V[i+3]/m-w*U[i] for i, m in enumerate(M))
    pu = tuple(w*V[i+3]+eta*m*U[i] for i, m in enumerate(M))
    pv = tuple(-w*U[i+3]+eta*m*V[i] for i, m in enumerate(M))
    return (q[1]/4, dpu, dz, dpz)+du+pu+dv+pv


def energie(q):
    U, V, k, dk, lam, lp, L, J, D, dz = daten(q)
    return q[1]**2/8+.5*D*dz**2+flug.energie(U)+flug.energie(V)


def lag(q, dq):
    """Unabhängig von der Impulsform. Direkte alte Lagrangefunktion
    auf der flachen Wand, nur im Innern beider Rampen ausgewertet.
    """
    u, z = q[0], q[2]
    U, V = q[4:7], q[10:13]
    du, dz = dq[0], dq[2]
    dU, dV = dq[4:7], dq[10:13]

    def g(x):
        return x**4*(35+x*(-84+x*(70-20*x)))

    lam = 1-g(16*u-11)
    k = 4*140*(2*z*(1-2*z))**3/(1+g(2*z)**2)
    omega = k*dz
    frei = sum(m*(dU[i]**2+dV[i]**2)/2 for i, m in enumerate(M))
    tausch = sum(m*((dU[i]-omega*V[i])**2+(dV[i]+omega*U[i])**2)/2
                 for i, m in enumerate(M))
    return 2*du**2+dz**2/2+(1-lam)*frei+lam*tausch-2*(U[1]**2+V[1]**2)


def vergleichen(q):
    """Komplexer Schritt für L_q und L_v in allen acht Freiheitsgraden."""
    assert 11/16 < q[0] < .75 and 0 < q[2] < .5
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


def rechnung(c, eps, n):
    q = start(c, eps)
    E0 = 6+c*c/2
    h = 1/n
    umkehr = None
    drift = test = 0.
    for i in range(n//16):
        vor = q
        q = flug.schritt(feld, vor, h)
        if vor[1] > 0 >= q[1]:
            assert umkehr is None
            lo, hi = 0., h
            for _ in range(36):
                mitte = (lo+hi)/2
                wurzel = flug.schritt(feld, vor, mitte)
                if wurzel[1] > 0:
                    lo = mitte
                else:
                    hi = mitte
            umkehr = (T+i*h+mitte, wurzel[0], wurzel[2])
        assert T <= q[0] <= .75
        drift = max(drift, abs(energie(q)-E0))
        if i == n//128-1 and c == 7/8:
            test = vergleichen(q)
    assert drift < 1e-8 and test < 1e-8
    u, pu, z, pz = q[:4]
    v = daten(q)[-1]
    werte = dict(u=u, Schaltertempo=pu/4, z=z, Flugtempo=v,
                 Schalterenergie=pu**2/8, R_lokal=q[6], P_R_lokal=q[9])
    if umkehr:
        werte.update(zip(('Umkehrzeit', 'u_max', 'z_bei_Umkehr'), umkehr))
    elif z > .5:
        # Bis zur tatsächlichen Freigabe der Kopie sind beide Zeiger frei.
        rest = (.75-u)/(pu/4)
        werte.update(Zeit_bei_u_075=.75+rest, R_bei_u_075=q[6]+rest*q[9]/4)
    return q, werte, drift, test


def run():
    ergebnis = {}
    for c, eps, fall in ((1., 0., 'Soll'), (7/8, 0., 'Langsam'),
                         (7/8, -1/16, 'Langsam_spaet')):
        a, grob, d1, t1 = rechnung(c, eps, 16384)
        b, fein, d2, t2 = rechnung(c, eps, 32768)
        assert grob.keys() == fein.keys()
        diff = max(flug.abstand(a, b), max(abs(grob[k]-fein[k]) for k in fein))
        assert all(isfinite(x) for x in b) and diff < 1e-8
        if c == 1.:
            assert fein['Schaltertempo'] == 1. and fein['R_lokal'] == 4.75
        elif eps == 0.:
            assert .998 < fein['Schaltertempo'] < .999 and fein['u'] < .75
            assert fein['R_bei_u_075'] > 4.75005
        else:
            assert fein['Schaltertempo'] < -.8 and fein['u_max'] < .73
        ergebnis[fall] = dict(c=c, epsilon=eps, **{k: round(x, 8) for k, x in fein.items()})
    return dict(Faelle=ergebnis, Mechanische_Relativzeit=.75,
                Schritte_pro_Einheit=[16384, 32768],
                Differenz_unter='1e-8', Energieabweichung_unter='1e-8',
                Impuls_und_Kraftvergleich_unter='1e-8',
                Beschreibung='W0 ab voller Drehung bei 11/16. Die Vorzone ist '
                'ausgenommen. Alte Freigabe und freier Schalter, 16 kanonische '
                'Variablen. Differenz auf 16 Endwerten und angegebenen Diagnosen. '
                'Impuls- und Kraftvergleich aus L bei 89/128 in beiden langsamen Fällen.')
