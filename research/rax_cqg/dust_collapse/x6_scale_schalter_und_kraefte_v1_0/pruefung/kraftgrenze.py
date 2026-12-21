# SPDX-License-Identifier: Apache-2.0
"""Komponentenweise Kraftschranken für die räumlichen Drehungen.

Alle Rechnungen sind rational. Polynomkoeffizienten stehen in aufsteigender
Potenzordnung. Die Boxgrenzen sind obere Hüllkurven, keine Behauptungen
über die gemeinsame Erreichbarkeit aller Randwerte.
"""
from fractions import Fraction as F
from heapq import heappop, heappush
from itertools import product
from math import comb, lcm

EINS = (F(1),)
G = tuple(map(F, (0, 0, 0, 0, 35, -84, 70, -20)))
VOR = F(1, 16)
HAUPT = F(3, 8)
STELLEN = 6


def kurz(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return tuple(p)


def mal(c, p):
    return kurz([c*x for x in p])


def plus(*polynome):
    p = [F(0)]*max(map(len, polynome))
    for w in polynome:
        for i, a in enumerate(w):
            p[i] += a
    return kurz(p)


def minus(p, q):
    return plus(p, mal(-1, q))


def produkt(*polynome):
    p = EINS
    for w in polynome:
        a = [F(0)]*(len(p)+len(w)-1)
        for i, x in enumerate(p):
            if x:
                for j, y in enumerate(w):
                    if y:
                        a[i+j] += x*y
        p = kurz(a)
    return p


def ab(p):
    return tuple(i*p[i] for i in range(1, len(p))) or (F(0),)


def wert(p, x):
    y = F(0)
    for e in reversed(p):
        y = x*y+e
    return y


def bernstein(p, n):
    """Monome nach Bernstein vom einheitlichen Grad n umrechnen."""
    b = [F(0)]*(n+1)
    for j, koeff in enumerate(p):
        if koeff:
            t = koeff/comb(n, j)
            for i in range(j, n+1):
                b[i] += comb(i, j)*t
    return b


def halbieren(b):
    # De Casteljau bei 1/2. Beide Kinder werden mit 2**n skaliert,
    # was sich beim Quotienten von Zähler und Nenner herauskürzt.
    n = len(b)-1
    l, r = [], []
    for i in range(n, -1, -1):
        l.append(b[0] << i)
        r.append(b[-1] << i)
        b = [x+y for x, y in zip(b, b[1:])]
    return l, r[::-1]


def oben(p, q):
    # Für positive Nennerkoeffizienten ist p(x)/q(x) eine konvexe
    # Kombination der Quotienten der Bernstein-Koeffizienten.
    a, b = 0, 1
    for y, z in zip(p, q, strict=True):
        assert z > 0
        if abs(y)*b > a*z:
            a, b = abs(y), z
    return F(a, b)


def spitze(p, q):
    """Einschliessung von max |p/q| auf [0,1], einschliesslich beider Ränder."""
    n = max(len(p), len(q))-1
    a, b = bernstein(p, n), bernstein(q, n)
    den = lcm(*(v.denominator for v in a+b))
    a, b = ([int(x*den) for x in w] for w in (a, b))
    lo, x = max((F(abs(a[i]), b[i]), F(i == -1)) for i in (0, -1))
    offen = [(-oben(a, b), F(0), F(1), a, b)]
    toleranz = F(1, 10**(STELLEN+2))
    schritte = 0
    while -offen[0][0]-lo > toleranz:
        _, l, r, a, b = heappop(offen)
        mitte = (l+r)/2
        al, ar = halbieren(a)
        bl, br = halbieren(b)
        assert al[-1] == ar[0] and bl[-1] == br[0]
        probe = F(abs(ar[0]), br[0])
        if probe > lo:
            lo, x = probe, mitte
        for links, rechts, z, d in [(l, mitte, al, bl), (mitte, r, ar, br)]:
            heappush(offen, (-oben(z, d), links, rechts, z, d))
        schritte += 1
        assert schritte < 512
    hi = -offen[0][0]
    assert lo == abs(wert(p, x)/wert(q, x)) and lo <= hi <= lo+toleranz
    return lo, hi, x


def formatiere(z, auf=False):
    d = 10**STELLEN
    n = -((-z*d)//1) if auf else (z*d)//1
    return f"{n//d}.{n%d:0{STELLEN}d}"


def ausgabe(s):
    lo, hi, x = s
    return dict(unten=formatiere(lo), oben=formatiere(hi, True), Zeuge_x=str(x))


def profil(breite):
    # a=A/D, h=H/D, k=K/D, dk/dz=P/D². ab() differenziert nach x.
    g2 = produkt(G, G)
    D, A, H = plus(EINS, g2), minus(EINS, g2), mal(2, G)
    K = mal(2/breite, ab(G))
    P = mal(1/breite, minus(produkt(ab(K), D), produkt(K, ab(D))))
    assert plus(produkt(A, A), produkt(H, H)) == produkt(D, D)
    assert minus(produkt(ab(A), D), produkt(A, ab(D))) == mal(-breite, produkt(K, H))
    assert minus(produkt(ab(H), D), produkt(H, ab(D))) == mal(breite, produkt(K, A))
    for rand in (F(0), F(1)):
        assert wert(K, rand) == wert(P, rand) == 0
    return A, H, D, K, P


def hullen(breite, zeilen, w):
    """Je Zeile (Name, Anzahl, Masse, Lage, Tempo, freie Kraft).

    Die unabhängigen Betragsgrenzen gelten je Rechenachse des Paars.
    Die Hüllen beider gedrehten Komponenten sind gleich. Die Längskraft
    wird über alle Paare summiert, bevor ihre obere Hülle maximiert wird.
    """
    A, H, D, K, P = profil(breite)
    D2 = produkt(D, D)
    D3 = produkt(D, D2)
    AH = plus(A, H)
    K2 = produkt(K, K)
    C1 = plus(produkt(P, H), produkt(K2, A))
    C2 = minus(produkt(P, A), produkt(K2, H))
    ang = d_ang = F(0)
    achsen = {}
    alles = []
    for name, anzahl, m, q, v, f in zeilen:
        ang += 2*anzahl*m*q*v
        d_ang += 2*anzahl*q*f
        # |p'| <= (a+h)(f + k w m v)
        pk = spitze(produkt(AH, plus(mal(f, D), mal(w*m*v, K))), D2)
        # Der Lageanteil ist m q w² (|C1|+|C2|)/D³.
        # Alle vier Vorzeichen ergeben genau dessen Betragsmaximum
        # nach Addition der nichtnegativen Geschwindigkeits-/Kraftanteile.
        rest = produkt(AH, plus(mal(f, D2), mal(2*m*w*v, produkt(K, D))))
        werte = [spitze(plus(rest, mal(m*q*w*w, plus(mal(i, C1), mal(j, C2)))), D3)
                 for i, j in product((-1, 1), repeat=2)]
        phys = (max(s[0] for s in werte), max(s[1] for s in werte), max(werte)[2])
        achsen[name] = dict(p_dot=ausgabe(pk), m_q_ddot=ausgabe(phys))
        alles.extend((pk[1], phys[1]))
    # p_z=w+k J, |J|<=ang, |J'|<=d_ang. Beide Vorzeichen von P prüfen.
    z = [spitze(plus(mal(i*w*ang, P), mal(d_ang, produkt(K, D))), D2) for i in (-1, 1)]
    pz = (max(s[0] for s in z), max(s[1] for s in z), max(z)[2])
    alles.append(pz[1])
    return dict(Flugtempo_bis=str(w), J_bis=str(ang), J_dot_bis=str(d_ang),
                Achsen=achsen, p_z_dot=ausgabe(pz), z_ddot=0, Grenze=int(-(-max(alles)//1)))


def beispiel(c, eps, v, delta, mitte):
    """Tatsächliche R+-Vorzone bei gegebenem freien Zulauf.

    Direkte zweifache Ableitung der physischen Lagen. Eine zweite
    Auswertung prüft die Drehungsformel als Polynomidentität.
    """
    A, H, D, K, P = profil(VOR)
    D2 = produkt(D, D)
    D3 = produkt(D, D2)
    u = ((F(-9, 64)-eps)/c, VOR/c)
    Q = plus((4+delta-mitte,), mal(v, u))
    B = plus((4-mitte,), u)
    assert F(-1, 4) <= wert(u, 0) < wert(u, 1) <= 0
    assert all(abs(wert(p, r)) <= (1 if mitte else 5) for p in (Q, B) for r in (0, 1))
    U = plus(produkt(A, Q), produkt(H, B))
    V = minus(produkt(A, B), produkt(H, Q))
    sr = plus(mal(v, A), H)
    sb = minus(A, mal(v, H))

    def quer(t, n, o, so):
        # t ist das Vorzeichen des rotierenden Terms, n und o die
        # Zähler der eigenen und der jeweils anderen Koordinate.
        p1 = minus(produkt(ab(n), D), produkt(n, ab(D)))
        p2 = minus(produkt(ab(p1), D), mal(2, produkt(p1, ab(D))))
        d2 = mal(4*(c/VOR)**2, p2)
        direkt = plus(mal(t*8*c, produkt(K, so, D)), mal(t*4*c*c, produkt(P, o)),
                      mal(-4*c*c, produkt(K, K, n)))
        assert direkt == d2
        return spitze(d2, D3)

    er, eb = quer(1, U, V, sb), quer(-1, V, U, sr)
    pr = spitze(mal(4*c, produkt(K, sb)), D2)
    pb = spitze(mal(-4*c, produkt(K, sr)), D2)
    J = 4*(4+delta-mitte-(4-mitte)*v)
    pz = spitze(mal(c*J, P), D2)
    return dict(c=str(c), epsilon=str(eps), v=str(v), delta=str(delta), Zentrum=str(mitte),
                J=str(J), m_r_ddot=ausgabe(er), m_b_ddot=ausgabe(eb),
                p_r_dot=ausgabe(pr), p_b_dot=ausgabe(pb), p_z_dot=ausgabe(pz), z_ddot=0)


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne Python-Optimierung starten.")
    def vor(q, w):
        return hullen(VOR, [("r_b", 1, 4, q, F(5, 4), 0)], w)

    def haupt(w):
        return hullen(HAUPT, [("Wand_Feder", 2, F(1, 16), 11, 12, 64),
                              ("Zeiger", 1, 4, 11, 2, 0)], w)

    wc, wl = F(9, 8), F(31, 32)
    daten = {"Rplus_Vorzone": vor(5, wc), "L_Vorzone": vor(5, wl),
             "Rplus_Hauptkontakt": haupt(wc), "L_Hauptkontakt": haupt(wl),
             "Zentrum_4_Vorzone": vor(1, wc)}
    muster = {}
    for mitte in (0, 4):
        s = "" if mitte == 0 else "_Zentrum_4"
        muster["Nominal"+s] = beispiel(F(1), F(0), F(1), F(0), mitte)
        for iv, ie in product((1, -1), (1, -1)):
            name = ("vorwaerts" if iv == 1 else "rueckwaerts")+("_frueh" if ie == 1 else "_spaet")
            muster[name+s] = beispiel(wc, F(ie, 16), F(5*iv, 4), F(1, 32), mitte)
    grenzen = {k: d["Grenze"] for k, d in daten.items()}
    alt = max(grenzen[k] for k in grenzen if k != "Zentrum_4_Vorzone")
    neu = max(grenzen[k] for k in ("Zentrum_4_Vorzone", "Rplus_Hauptkontakt", "L_Hauptkontakt"))
    assert alt < 210000 and neu < 50000
    assert F(muster["Nominal"]["m_b_ddot"]["unten"]) > 85642
    assert F(muster["rueckwaerts_frueh"]["p_z_dot"]["unten"]) > 151029
    return dict(Boxhuellen=daten, Rplus_Beispiele=muster, Alt_bis=alt,
                Mit_Zentrum_4_bis=neu, Nachkommastellen=STELLEN,
                Methode="Bernstein-Quotienten, rationale Halbierung, nach aussen gerundet")
