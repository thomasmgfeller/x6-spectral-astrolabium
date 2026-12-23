# SPDX-License-Identifier: Apache-2.0
"""I1.16 · Stationäre Fortsetzungen derselben strikten Vergangenheit von 6."""
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Bitte ohne -O ausführen.')
sys.path.insert(0, str(Path(__file__).resolve().parent/'ref'/'ref'))
from gegenprobe import (N, INFO, Q, H, HALB, RHO, Poly, sym, sub, lo, hi,
                       FIDS, JIDS, OFFEN, Z, daten, referenz, direkt,
                       ordnung, beweis, einschluss)
from einzel import ausgabe, gleiche_zeiten, TOL
from wachstum import wachse, S

P6 = {0, 1, 2, 3}
ALT = (11, 13, 23, 24)
VAR = (((12, 23, 24), (14, 23, 24)), ((12, 13, 23, 24), (14, 23, 24)))
ZUSATZ = ((11, 13, 18, 23, 24), (11, 23))
EPS = Q('1e-11')


def grenzen(p, r, n):
    """Strikte Grenzen in Einheiten von 10^(-n)."""
    l, h = lo(p, r)*10**n, hi(p, r)*10**n
    a = l//1
    assert a < l <= h < a+1
    return a


def eingang(c, i):
    return {j: u for (j, k), u in c.items() if k == i}


def test_stamm(c, c0, t, w, b, r, stern):
    """Alle Ordnungs- und Gewichtsbedingungen, lokale Daten und Uhr bei 6."""
    assert {i for i, j in c if j == 6} == P6
    assert all(eingang(c, j) == eingang(c0, j) for j in P6 | {6})
    assert all(t[i] == Poly(b[i]) for i in (0, 1, 2, *Z))
    assert all(w[i] == Poly(Q(1, 8)) for i in P6)
    assert all(w[i] == Poly() for i in Z)
    assert min(min(lo(p, r), 1-hi(p, r)) for i, p in enumerate(w)
               if i not in Z) > Q('9.4e-8')
    # Bei 8 bis 10 sind t[i] die Produkte w_i*t_i, bei A und B die
    # mit dem jeweiligen Anteil multiplizierten Uhren.
    d = [w[i] if i in OFFEN else Poly(1) for i in range(25)]
    d.extend(w[i]/H for i in (25, 26))
    assert d[25]+d[26] == Poly(1)
    assert min(lo(t[j]*d[i]-t[i]*d[j], r) for i, j in c) > Q('2.4e-5')
    if stern:
        assert set(FIDS) <= gleiche_zeiten(c, t, b, r)
    co = {0: -8, 1: 16, 2: -9, 3: 1}
    assert all(eingang(c, i) == co for i in (4, 5, 6))
    assert sum(co.values()) == 0
    # 4 und 5 bleiben austauschbar. Die Ausgänge von 6 unterscheiden sich.
    assert all(c.get((4, j), 0) == c.get((5, j), 0) for j in range(27))
    B = sum(u*t[i] for i, u in co.items())
    einschluss(B, r, '1.16652', '1.16654')
    einschluss(t[6], r, '3.86926', '3.86928')
    return d, B


def vorgaben(ref):
    h, z, G, _, b, frei = ref
    assert INFO == ('L', 1941, 0, 1, 2049) and N == 26
    assert H == Q(1, 2**20) and RHO == Q('1e-76')
    assert len(FIDS) == 13 and len(JIDS) == 22 and 6 in JIDS
    assert {k for k in frei if k in P6 or k-N in P6} == {3}
    assert b[:3] == [0, 1, 2+Q(32, S)]
    assert all(z[N+i] == Poly(Q(1, 8)) for i in P6)
    _, P, _, alt = daten(N)
    assert P[6] == P6 and all(P[i] == set(range(i)) for i in P6)
    assert alt == set(ALT).union(*(P[i] for i in ALT))
    # Die Vorwärtsvorschrift aus I1.6 wertet vorberechnete Feldpolynome aus.
    past, feld, kanal = wachse(*INFO)
    assert past[6] == P6 and kanal[2][3] == kanal[3] == kanal[6] == INFO
    assert feld[3] == (ausgabe(INFO, 't3'), Q(1, 8))
    assert feld[6] == (ausgabe(INFO, 't6'), ausgabe(INFO, 'w6'))
    assert RHO < b[3]-feld[3][0] < Q('2e-28')-RHO
    # Doppelte Referenz mit gleicher Enduhr, für jeden Anteil exakt.
    E0 = ordnung(G, P, (ALT, ALT))
    lam = sym(36)
    g, c0 = direkt(E0, z[:N]+[z[25]], z[N:-1]+[H*lam, H*(1-lam)])
    assert g == h == direkt(G, z[:N], z[N:])[0]
    assert all(c0.get((4, j), 0) == c0.get((5, j), 0) for j in range(27))
    return P, c0, feld[3][0]


def system(ref, E, anteil):
    """Uhren X_A und X_B sind bereits mit dem Anteil multipliziert."""
    h0, z, _, x, b, _ = ref
    X = (z[25], sym(35))
    w = z[N:-1]+[H*anteil, H*(1-anteil)]
    h, c = direkt(E, z[:25]+[Poly()]*2, w)
    assert h[:len(FIDS)] == h0[:len(FIDS)] and set(c) == E
    for l, i in enumerate(JIDS, len(FIDS)):
        h[l] += H*sum(c.get((i, j), 0)*X[j-25] for j in (25, 26))
    assert len(h) == 35 and all(k >= 0 for p in h for ij in p for k in ij)
    start = x+[b[25]/2]
    (idx,) = (v[0] for v in z[25] if v)
    start[idx] -= b[25]/2
    return h, c, z[:25]+list(X), w, start


def haelften(ref, P, c0, hut, stern):
    _, _, G, _, b, _ = ref
    E0, E1 = [ordnung(G, P, el) for el in VAR]
    assert E1 == E0 | {(13, 25)} and (13, 25) not in E0
    pin = b[3]+RHO*sym(-1) if stern else hut
    gr = []
    for bit, E in enumerate((E0, E1)):
        h, c, t, w, start = system(ref, E, Poly(Q(1, 2)))
        assert c[6, 25] == (-8, 0)[bit] and c[6, 26] == 0
        assert w[25] == w[26] == Poly(HALB)
        ziel = {7: -8, 12: 1, 13: 1, 14: 16, 23: 1, 24: 1}
        if not bit:
            ziel[25] = -8
        assert {j: a for (i, j), a in c.items() if i == 6 and a} == ziel
        # X_A ist die mit dem Anteil 1/2 multiplizierte Uhr.
        B = 16*t[1]-9*t[2]+t[3]
        phi = sum(a*w[j]*(t[j]-t[6]) for j, a in ziel.items() if j < 25)
        phi += c[6, 25]*HALB*(2*t[25]-t[6])
        assert h[len(FIDS)+JIDS.index(6)] == phi+B*w[6]
        assert all(c[i, j] == 0 for i in P6 for j in (25, 26))
        h.append(t[3]-pin)
        shift, r, _, _ = beweis(h, start, 36)
        t = [sub(p, shift) for p in t]
        w = [sub(p, shift) for p in w]
        d, B = test_stamm(c, c0, t, w, b, r, stern)
        assert TOL[:2] == (Q('2.2e-9'), Q('5.3e-11'))
        for i, tol in zip((16, 19), TOL[:2], strict=True):
            assert max(hi(w[i], r), -lo(w[i], r)) < 1
            einschluss(w[i]-ausgabe(INFO, 'w'+str(i)), r, -tol, tol)
            assert hi(w[i], r) < b[N+i]-RHO
        # J_6=0. Ein- und Ausgang sind gleich -B*w_6.
        gr.append((lo(w[6], r), hi(w[6], r), lo(B, r), hi(B, r)))
        lower = tuple(grenzen(t[i]*2, r, 12) for i in (25, 26))
        print('V'+str(bit), 't3*' if stern else 't3-Polynom',
              '| 10^12 tA,tB ab', *lower, '| 10^16 w6 ab', grenzen(w[6], r, 16))
    x, y = gr
    dw = (x[0]-y[1], x[1]-y[0])
    db = (dw[0]*x[2], dw[1]*x[3])
    assert Q('1.85561925826e-5') < dw[0] <= dw[1] < Q('1.85561925827e-5')
    assert Q('2.16463173938e-5') < db[0] <= db[1] < Q('2.16463173939e-5')
    assert dw[0]/2 > Q('9.2780962913e-6') and db[0]/2 > Q('1.08231586969e-5')
    print('PASS | gleiche P6 und t6 | w6(V0)-w6(V1) > 1.85561925826e-5',
          '| Bilanzabstand > 2.16463173938e-5')


def differenzen(c):
    """Identitäten der Zeilen 0, 1, 16, 17, 20 für den Zusatzvergleich."""
    def aus(i):
        return {j: u for (k, j), u in c.items() if k == i and u and j not in Z}
    assert aus(0) == {1: 1, 2: -9, 3: 16, 4: -8, 5: -8, 6: -8, 16: -8}
    assert aus(1) == {2: 1, 3: -9, 4: 16, 5: 16, 6: 16, 16: 16, 18: -8, 19: -8}
    a, b, d = map(aus, (16, 17, 20))
    assert a == {**b, 19: 1} and 19 not in b
    assert d == {**b, 18: 1} and b[18] == 1-EPS


def zusatz(ref, P, c0):
    _, _, G, _, b, _ = ref
    E = ordnung(G, P, ZUSATZ)
    h, c, t, w, start = system(ref, E, sym(36))
    h += [t[3]-b[3]-RHO*sym(-1), w[16]-b[N+16]-RHO*sym(-2)]
    shift, r, _, _ = beweis(h, start+[Q(1, 2)], 37)
    t = [sub(p, shift) for p in t]
    w = [sub(p, shift) for p in w]
    d, _ = test_stamm(c, c0, t, w, b, r, True)
    for graph in (c0, c):
        differenzen(graph)
    # Der positive Faktor erzwingt w18=w18* und dann w19=w19*.
    alpha = (b[20]-b[17])/EPS
    assert 0 < alpha < Q('5e-10')
    a, b1, d1 = (lo(p, r) for p in (t[17]-t[16], t[18]-t[20], t[19]-1))
    assert min(a, b1, d1) > 0
    assert a*b1*d1-alpha*hi((t[19]-t[16])*(t[18]-1), r) > Q('.50')
    einschluss(d[25], r, '.87501364586502', '.87501364586503')
    for i, l in ((25, '9.047880511289'), (26, '7.548353587869')):
        assert lo(t[i]-Q(l)*d[i], r) > 0
        assert hi(t[i]-(Q(l)+Q('1e-12'))*d[i], r) < 0
    for i, s, l, u in ((6, -1, '3.01612314945e-6', '3.01612314946e-6'),
                        (21, 1, '2.84489346699e-8', '2.84489346700e-8')):
        delta = s*(w[i]-b[N+i])
        assert Q(l) < lo(delta, r)-RHO and hi(delta, r)+RHO < Q(u)
    print('PASS | gleicher Anteil 0.87501364586502... | t3*, w16*, w18*, w19*',
          '| w6*-w6 > 3.01612314945e-6 | w21-w21* > 2.84489346699e-8')


if __name__ == '__main__':
    ref = referenz()
    P, c0, hut = vorgaben(ref)
    for stern in (True, False):
        haelften(ref, P, c0, hut, stern)
    zusatz(ref, P, c0)
