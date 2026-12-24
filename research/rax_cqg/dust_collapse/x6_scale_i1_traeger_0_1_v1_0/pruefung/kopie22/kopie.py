# SPDX-License-Identifier: Apache-2.0
"""I1.22. Rationale Zertifikate fuer das mechanische XOR und die lokale Rueckstellung."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Ohne -O starten.")
R = Path(__file__).resolve().parent.parent / "ref"
if not R.is_dir():
    R = R.parent / "X6_SCALE_I1_21"
sys.path.insert(0, str(R))
from kanal import C, N, A, sende0, schalter2, vorhersage3

BITS = 19
K = 1 << BITS


def ableitung(f):
    return tuple(i*c for i, c in enumerate(f) if i)


def glattung():
    # Normierte Polynome in u zwischen 0 und 1, Koeffizienten aufsteigend.
    B = (0, 0, 0, 0, 35, -84, 70, -20)
    G = (0, 1, 0, 0, -Q(5, 2), 3, -1)
    for P, links, rechts in ((B, (0, 0, 0, 0), (1, 0, 0, 0)),
                             (G, (0, 1, 0, 0), (Q(1, 2), 0, 0, 0))):
        for l, r in zip(links, rechts, strict=True):
            assert P[0] == l and sum(P) == r
            P = ableitung(P)
    # B'=140 u^3(1-u)^3, G''=-30 u^2(1-u)^2. Beide Vorzeichen sind fest.
    for P, n, skala in ((ableitung(B), 3, 140), (ableitung(ableitung(G)), 2, -30)):
        assert P == (0,)*n + tuple(skala*(-1)**j*comb(n, j) for j in range(n+1))
    # u(1-u) <= 1/4 und |1-2u| <= 1. Argumente 8x+1/2 und 2(z-5/4).
    r = Q(1, 4)
    chi = [1, 8*140*r**3, 8**2*420*r**2, 8**3*840*r]
    h = [Q(3, 2), 1, 2*30*r**2, 4*60*r]
    assert chi == [1, Q(35, 2), 1680, 107520] and h == [Q(3, 2), 1, Q(15, 4), 60]
    # Schranken fuer jede partielle Ableitung mit Gesamtordnung 0 bis 3.
    assert 4**2*3 < 7**2
    faktor = Q(21+2*7+13, 2)
    P = [faktor*sum(comb(i, j)*h[j]*h[i-j] for j in range(i+1)) for i in range(4)]
    assert P == [54, 72, 318, 4860]
    W = [P[i] + sum(comb(i, j)*chi[j]*P[i-j]*(1 if j == i else 2)
                    for j in range(1, i+1)) for i in range(4)]
    assert W == [54, 1017, 96078, 6570090]
    fx = h[0]*(21+7) + chi[1]*P[0]
    fy = h[0]*(13+7)
    assert (fx, fy) == (987, 30) and fx**2+fy**2 < 988**2
    print("PASS | V ist C3 | V/(m pi^2) <= 54 | Kraftnorm/(m pi^2) < 988 | Ableitungen 96078 6570090")


def spektrum(s):
    # x-s = sqrt(3)*u. In (u,y) sind M=diag(3,1) und der Beschleunigungsoperator rational.
    a, b, l, h = (7, 3, 2, 4) if s == 1 else (21, 4, 3, 5)
    assert a+13 == l*l+h*h and 13*a-3*b*b == (l*h)**2 > 0
    assert (-1)**l == (-1)**h == s and l >= 2 and h <= 5
    # Spalten der beiden Spektralprojektoren, auf den Einheitsvektor e_y angewandt.
    r = Q(13-l*l, h*h-l*l)
    assert Q(b, h*h-l*l) == Q(1, 4) and r == (Q(3, 4) if s == 1 else Q(1, 4))
    mode = [(l, -Q(1, 4), 1-r), (h, Q(1, 4), r)]
    for n, u, y in mode:
        assert a*u+b*y == n*n*u and 3*b*u+13*y == n*n*y
        assert 3*u*u+y*y == y
    assert 3*mode[0][1]*mode[1][1]+r*(1-r) == 0
    assert sum(n*n*y for n, _, y in mode) == 13
    assert sum(n**4*y for n, _, y in mode) == (196 if s == 1 else 217)
    assert sum(abs(u) for _, u, _ in mode) == Q(1, 2)
    assert sum(abs(y) for _, _, y in mode) == 1
    # Auswertung bei 0, 1/2, 1, 2. v_u, v_y sind in Einheiten von pi.
    cos = (1, 0, -1, 0)
    sin = (0, 1, 0, -1)
    for tau in (-1, 1):
        for j in (0, 1, 2, 4):
            u, y = [tau*sum(cos[n*j % 4]*v[i] for n, *v in mode) for i in (0, 1)]
            du, dy = [-tau*sum(n*sin[n*j % 4]*v[i] for n, *v in mode) for i in (0, 1)]
            teile = (3*du**2, dy**2, 3*a*u*u, 13*y*y, 6*b*u*y)
            assert sum(teile) == 13
            if j == 1:
                assert teile == ((0, 0, Q(21, 4), Q(13, 4), Q(9, 2)) if s == 1 else (12, 1, 0, 0, 0))
                assert (u, y, du, dy) == ((Q(tau, 2), Q(tau, 2), 0, 0)
                                          if s == 1 else (0, 0, -2*tau, tau))
            else:
                assert (u, y, du, dy) == (0, tau*s if j == 2 else tau, 0, 0)
    print("PASS | sigma", s, "| Frequenzen/pi", l, h, "| Energie/(m pi^2) 13/2 | vier Zeitpunkte")


def schlauch():
    # 3 < pi < 22/7, sqrt(3) < 26/15. Der Operator sin(Omega t)/Omega
    # hat Norm hoechstens 1/(2 pi). Freies Ende nur bei festem Sollanfang.
    assert Q(26, 15)**2 > 3
    r = Q(1, 40)+Q(1, 4)/6
    assert Q(13, 15)+r < Q(15, 16) and 1+r < Q(5, 4)
    omega = 5*Q(22, 7)
    theta = omega/1024
    c = 1-theta**2/2
    assert 1 > c > Q('0.9998')
    assert omega*theta/c < Q(1, 4)
    # Abweichung der freien Endposition von der idealen Ausgabe.
    assert 1/c-1 < Q('0.00012')
    print("PASS | Schlauch 1/40, 1/4 | freie Endimpulse null, |Delta-1| <= 1/1024")


def register():
    # Vollstaendige lokale Wahrheitstafel. Jeder Bitplatz entwickelt sich unabhaengig.
    bilder = set()
    for x in (0, 1):
        for y in (0, 1):
            assert (-1)**x*(-1)**y == (-1)**(x ^ y)
            bilder.add((x, x ^ y))
            for z in (0, 1):
                aus = z ^ y
                rest = y ^ aus
                assert (rest, aus) == (z, y ^ z)
    assert len(bilder) == 4
    for wort in range(K):
        quelle, traeger, leser = wort, 0, 0
        traeger ^= quelle
        leser ^= traeger
        assert quelle == traeger == leser == wort
        traeger ^= leser
        assert (quelle, traeger, leser) == (wort, 0, wort)
    assert 510554 <= K and 510554 > K//2 and Q(13, 2)*BITS == Q(247, 2)
    assert Q(247, 2)*Q(1, 19*13) == Q(1, 2)
    print("PASS |", K, "Woerter | Kopie, lokale Auslese und Rueckstellung | Energie/(m pi^2) 247/2")


def auslese():
    # Lesbarkeit des I1.21-Zellindex aus dem gerundeten Wert bei exakten Seitendaten.
    for s in (-1, 1):
        c = C[s]
        mitte = Q(c[0, 1], N)
        rest = Q(sum(j*abs(k) for (i, j), k in c.items() if (i, j) != (0, 1)), N)
        mindestabstand = 2*(mitte-rest)/K
        fehler = Q('1e-18') + (mitte+rest)/K
        assert mindestabstand > Q('1.84e-11')
        assert fehler + Q('5e-14') < Q('9.789e-12')
        for D in (Q(1941), Q('1942.75')):
            for j in (0, K//2, K-2):
                werte = []
                for n in (j, j+1):
                    meldung = sende0(D, A*Q(2*n+1-K, K), K)
                    assert meldung.inhalt == n
                    y, _, E = vorhersage3(schalter2(meldung, s))
                    assert E == fehler
                    werte.append(y)
                assert werte[1]-werte[0] >= mindestabstand
    print("PASS | I1.21 | Abstand > 1.84e-11 | Fehler mit Rundung auf 1e-13 < 9.789e-12")


if __name__ == "__main__":
    glattung()
    for vorzeichen in (1, -1):
        spektrum(vorzeichen)
    schlauch()
    register()
    auslese()
    print("PASS | I1.22 | Klassische mechanische Kopie, Rueckwirkung und Grenzen")
