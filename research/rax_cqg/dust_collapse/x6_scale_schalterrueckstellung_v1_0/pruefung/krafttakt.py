# SPDX-License-Identifier: Apache-2.0
"""Rationale Kraft- und Tempogrenzen für den autonomen Tausch.

Potenzpolynome in aufsteigender Reihenfolge. Alle Zähler verwenden D²
als gemeinsamen Nenner. Die Teilung verändert das polynomiale Verhältnis
nicht. Die einzigen gerundeten Zahlen stehen in der Ausgabe.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, lcm

GRAD = 35
TIEFE = 9
W = (F(7, 8), F(9, 8))
ETA = (F(-71, 1000), F(1, 16))
FEHLER = (F(-1, 64), F(1, 64))
NAMEN = ('u_Punkt', 'a_Punkt', '4u_Zweipunkt', '4a_Zweipunkt',
         'P_u_Punkt', 'P_a_Punkt', 'P_z_Punkt')


def add(*polys):
    r = [0]*max(map(len, polys))
    for p in polys:
        for i, v in enumerate(p):
            r[i] += v
    return r


def mal(*polys):
    r = [1]
    for p in polys:
        if isinstance(p, int):
            r = [v*p for v in r]
        else:
            z = [0]*(len(r)+len(p)-1)
            for i, a in enumerate(r):
                for j, b in enumerate(p):
                    z[i+j] += a*b
            r = z
    return r


def abl(p):
    return [i*p[i] for i in range(1, len(p))]


def basis():
    """H=x+11/8, m=2j−1, D=(1+m²)/2, D2=D².
    A=D²(j'/D)', B=D²(mj'/D)'. Der Strich leitet nach x ab.
    """
    j = [0, 0, 0, 0, 35, -84, 70, -20]
    jp = abl(j)
    jpp = abl(jp)
    H8 = [11, 8]
    m = add(mal(2, j), [-1])
    D = add([1], mal(-2, j), mal(2, j, j))
    D2 = mal(D, D)
    E = add([1], mal(-1, D))
    A = add(mal(jpp, D), mal(-2, m, jp, jp))
    B = add(mal(m, jpp, D), mal(2, E, jp, jp))
    K8 = add(mal(H8, B), mal(8, m, jp, D))
    return (D2, mal(m, D2), mal(jp, D2), mal(H8, jp, D2),
            mal(jpp, D2), mal(add(mal(16, jp), mal(H8, jpp)), D2),
            mal(jp, E), mal(jp, m), A, B, K8)


def bernstein(a):
    """Exakte Koeffizienten zum Grad 35, gleicher positiver Faktor."""
    n = GRAD
    assert len(a) <= n+1
    m = lcm(*(comb(n, i) for i in range(n+1)))
    return tuple(sum(a[i]*(m//comb(n, i))*comb(j, i)
                     for i in range(min(len(a), j+1))) for j in range(n+1))


def halb(a):
    """de Casteljau mit Faktor 2^GRAD für beide Hälften."""
    links, rechts = [], []
    for k in range(GRAD, -1, -1):
        links.append(a[0] << k)
        rechts.append(a[-1] << k)
        a = [i+j for i, j in zip(a, a[1:])]
    return links, rechts[::-1]


def zellen(tab, tiefe):
    if tiefe == 0:
        yield from zip(*tab)
    else:
        l, r = zip(*(halb(p) for p in tab))
        yield from zellen(l, tiefe-1)
        yield from zellen(r, tiefe-1)


def koeffizienten():
    """Ecken in affinen Parametern, Bernstein-Tripel in quadratischen.

    Je Paar (a,b) gibt a die lineare Koordinate und b die zugehörige
    quadratische Bernstein-Koordinate an. In der Mitte ist b die
    Multiplikation der beiden Randwerte, nicht a².
    """
    def tripel(lo, hi):
        return ((lo, lo**2), ((lo+hi)/2, lo*hi), (hi, hi**2))

    tab = [set() for _ in NAMEN]
    for (w, w2), e, phi, p, chi, r in product(tripel(*W), ETA, *([FEHLER]*4)):
        s = 1+(p+r)/2
        d = (r-p)/2
        b = (phi+chi)/2-2
        c = (chi-phi)/2
        tab[0].add((s, d, 2*w*c-2*d*e, d/4))
        tab[1].add((d, -s, 2*s*e-2*w*b, -s/4))
        tab[2].add((8*w2*c-8*w*e*d, w*d))
        tab[3].add((-8*w2*b+8*w*e*s, -w*s))
        tab[4].add((8*w*d, -8*w*s))
        tab[5].add((-8*w*s, -8*w*d))
    tempo = tripel(1+FEHLER[0], 1+FEHLER[1])
    for w, e, phi, (P, P2), chi, (R, R2) in product(W, ETA, FEHLER, tempo, FEHLER, tempo):
        tab[6].add((-4*w*((chi-2)*P-(phi-2)*R),
                    4*e*(P2+R2)-4*w*((chi-2)*R+(phi-2)*P), -(P2+R2)/2))
    return tab


def grenzen():
    """Rationale obere und untere Schranken für die signierten Werte."""
    tabelle = koeffizienten()
    minmax = []
    for start, zeilen in zip((0, 0, 4, 4, 6, 6, 8), tabelle, strict=True):
        faktor = lcm(*(x.denominator for row in zeilen for x in row))
        matr = [tuple(int(faktor*x) for x in row) for row in zeilen]
        minmax.append([start, matr, faktor, None, None])
    for b in zellen(tuple(map(bernstein, basis())), TIEFE):
        assert b[0] > 0
        for eintrag in minmax:
            j, matr, f, lo, hi = eintrag
            den = f*b[0]
            if len(matr[0]) == 2:
                x, y = b[j:j+2]
                liste = [x*a+y*c for a, c in matr]
            elif len(matr[0]) == 3:
                x, y, z = b[j:j+3]
                liste = [x*a+y*c+z*d for a, c, d in matr]
            else:
                x, y, z, t = b[j:j+4]
                liste = [x*a+y*c+z*d+t*e for a, c, d, e in matr]
            a, c = min(liste), max(liste)
            if lo is None or a*lo[1] < den*lo[0]:
                eintrag[3] = a, den
            if hi is None or c*hi[1] > den*hi[0]:
                eintrag[4] = c, den
    return {k: (F(*e[3]), F(*e[4])) for k, e in zip(NAMEN, minmax, strict=True)}


def messung(x, w=F(1), eta=F(0), phi=F(0), p=F(0), chi=F(0), r=F(0)):
    """Exakte Einzelwerte durch direkte Ableitung der Messgleichungen."""
    T = (x+F(11, 8)-eta)/w
    j = x**4*(35+x*(-84+x*(70-20*x)))
    jp = 140*x**3*(1-x)**3
    jpp = 420*x*x*(1-x)**2*(1-2*x)
    D = (1-j)**2+j**2
    assert F(1, 2) <= D <= 1
    Dp = (4*j-2)*jp
    P, R = 1+p, 1+r
    U, A = phi+P*T, chi+R*T
    du = (1-j)*P+j*R+w*jp*(A-U)
    da = (1-j)*R-j*P-w*jp*(A+U-4)
    ddu = 2*w*jp*(R-P)+w*w*jpp*(A-U)
    dda = -2*w*jp*(R+P)-w*w*jpp*(A+U-4)
    pu, pa = 4*((1-j)*P+j*R)/D, 4*((1-j)*R-j*P)/D
    dpu = w*(4*jp*(R-P)-Dp*pu)/D
    dpa = w*(-4*jp*(R+P)-Dp*pa)/D
    dpz = -w*jpp*((A-U)*pu-(A+U-4)*pa)-jp*((R-P)*pu-(R+P)*pa
                                                     +(A-U)*dpu-(A+U-4)*dpa)
    return dict(zip(NAMEN, (du, da, 4*ddu, 4*dda, dpu, dpa, dpz), strict=True))


def dezimal(a, nach_oben, stellen=9):
    """Dezimalzeichenfolge, untere Grenze abwärts, obere aufwärts."""
    m = 10**stellen
    z = -((-m*a.numerator)//a.denominator) if nach_oben else (m*a.numerator)//a.denominator
    i, j = divmod(abs(z), m)
    return ('-' if z < 0 else '')+f'{i}.{j:0{stellen}d}'


def intervall(lo, hi):
    assert lo <= hi
    return [dezimal(lo, False), dezimal(hi, True)]


def run():
    grenzen_all = grenzen()
    # Jede Zeile liefert einen zulässigen Punkt. Die untere Schranke der
    # Kraftmaxima folgt unabhängig durch Ableitung der Messgleichungen.
    # Erste Zahl ist x*2048, zweite der Index im Versatzpaar ETA.
    # Vier Vorzeichen für phi, p, chi, r, jeweils in Einheiten von 1/64.
    punkte = (
        (1079, 0,  1,  1, -1, -1),
        (765,  1, -1, -1, -1, -1),
        (609,  0, -1, -1,  1,  1),
        (1239, 1, -1, -1, -1, -1),
        (803,  0, -1,  1, -1,  1),
        (1024, 0, -1,  1, -1,  1),
        (986,  1, -1, -1, -1, -1),
    )
    zeugen, spitzen = {}, {'z_Zweipunkt': intervall(F(0), F(0))}
    for name, (i, e, *sign) in zip(NAMEN, punkte, strict=True):
        x, w, eta = F(i, 2048), W[1], ETA[e]
        phi, p, chi, r = (F(k, 64) for k in sign)
        werte = messung(x, w, eta, phi, p, chi, r)
        for k, y in werte.items():
            lo, hi = grenzen_all[k]
            assert lo <= y <= hi
        a = werte[name]
        zeugen[name] = dict(x=str(x), w=str(w), eta=str(eta), phi=str(phi), p=str(p),
                            chi=str(chi), r=str(r), Wert=intervall(a, a))
        lo, hi = grenzen_all[name]
        if name == 'u_Punkt':
            minimum = intervall(lo, a)
        else:
            spitzen[name] = intervall(abs(a), max(abs(lo), abs(hi)))
            if name == 'P_a_Punkt':
                assert abs(a) == max(abs(lo), abs(hi)) == F(40950, 1024)

    soll = messung(F(1, 2))
    assert tuple(soll.values()) == (1, F(35, 64), 0, -35, 0, -35, F(1225, 64))
    assert grenzen_all['u_Punkt'][0] > F(7882294, 10**7)
    assert grenzen_all['P_z_Punkt'][1] < F(75634, 1000)
    assert grenzen_all['4a_Zweipunkt'][0] > -F(5108307, 10**5)
    return dict(
        Grad_x=GRAD, Teilintervalle=2**TIEFE, D=['1/2', '1'],
        Parameter=dict(w=['7/8', '9/8'], eta=['-71/1000', '1/16'],
                       Betrag_phi_p_chi_r='1/64'),
        Minimum_u_Punkt=minimum,
        Betraege_Maxima=spitzen,
        Signierte_Schranken={k: intervall(a, b) for k, (a, b) in grenzen_all.items()},
        Zeugen=zeugen,
        Sollpunkt=dict(x='1/2', T='15/8', w='1', eta='0', phi='0', p='0',
                       chi='0', r='0', z_Zweipunkt='0', **{k: str(v) for k, v in soll.items()}),
        Methode='Rationale Bernstein-Schranken mit positivem D²-Nenner. Grad 2 in w '
                'für die Beschleunigungen, Grad 2 in jedem Zeigertempo für die '
                'Flugimpulsableitung. Sonst Eckwerte. Die angegebenen Zeugen '
                'liefern die Gegenseite des jeweiligen Extremwertintervalls. '
                'Dezimalgrenzen auf neun Nachkommastellen nach aussen gerundet.')
