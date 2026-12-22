# SPDX-License-Identifier: Apache-2.0
"""I1.10 · Gleiche lokale Vergangenheiten bei 3 und 19, verschiedene Fortsetzungen."""
from pathlib import Path
from fractions import Fraction as Q
import sys

if not __debug__:
    raise SystemExit('Bitte ohne -O starten.')
sys.path.insert(0, str(Path(__file__).resolve().parent/'ref'))
from einzel import (N, INFO, S, HALB, RHO, OFFEN, FIDS, JIDS, Z, TOL, Poly, sym,
                    sub, lo, hi, daten, referenz, direkt, fixpunkt, ausgabe)
from wachstum import wachse, ALPHA, BETA, ELL, quelle, TAU

VOR = {3: {0, 1, 2}, 19: {0, 1, 2, 15, 16}}
# Offene Intervalle mit Breite 10^-24 für Referenz minus Zeuge.
GRENZEN = ((31921948872224, 1589411729024), (62267186775320, 3100318135018))
# Untere Grenzen für t_A, t_B in Millionsteln.
UHREN = ((9233557, 7586662), (9262920, 7557299))


def ordnung(G, P, eltern):
    E = {(i, j) for i, j in G if j < 25}
    for j, u in enumerate(eltern, 25):
        x = frozenset(u).union(*(P[i] for i in u))
        assert x - frozenset().union(*(P[i] for i in x)) == set(u)
        assert not x.intersection((7, *OFFEN, 25, 26))
        E.update((i, j) for i in x)
    assert all({i for i, j in E if j == k} == p for k, p in VOR.items())
    assert (3, 19) not in E and (19, 3) not in E
    return E


def vorgaben(z, b, frei, G):
    # Nur die unveränderte Vorwärtsrechnung trägt die I1.6-Nachrichten.
    m, D, a, s, W = INFO
    assert INFO == ('L', Q(1941), Q(), 1, Q(2049))
    assert N == 26 and 2*HALB == Q(1, 2**20)
    assert VOR[19] <= set(JIDS) and {16, 19} <= set(FIDS)
    assert quelle(15, D, a) == 0
    assert all({i for i, j in G if j == k} == p for k, p in VOR.items())
    for i, zeit in ((0, 0), (1, 1), (2, 2+Q(32, S)), (15, TAU[15])):
        assert z[i] == Poly(zeit) and z[N+i] == Poly(Q(int(i != 15), 8))
    assert set(frei) & {i+k for i in VOR[19] for k in (0, N)} == {16, N+16}
    assert {3, N+19} <= frei
    past, felder, kanal = wachse(*INFO)
    assert all(past[k] == p for k, p in VOR.items())
    assert kanal[0] == kanal[1] == (m, D, a)
    assert kanal[2][3] == INFO and kanal[2][15] == kanal[15]
    c16, c19 = kanal[15]
    assert c19 == kanal[16] and ALPHA > 0 and BETA+ELL > 0
    hat = {k: ausgabe(INFO, k) for k in ('t3', 'w16', 'w19')}
    assert felder[3][0] == hat['t3']
    assert c16/ALPHA == felder[16][1] == hat['w16']
    assert c19/(BETA+ELL) == felder[19][1] == hat['w19']
    for k, l, h in ((3, 't3', '2e-28'), (N+16, 'w16', '3e-25'), (N+19, 'w19', '7e-27')):
        assert RHO < b[k]-hat[l] < Q(h)-RHO
    return hat


def gleiche_uhren(c, t, b, r):
    # Induktion über die strikte Vergangenheit von 19 und danach die Uhr 19.
    gleich = {0, 1, 2, 15}
    for j in (16, 19):
        spalte = [(i, a) for (i, k), a in c.items() if k == j]
        assert {i for i, a in spalte} == gleich
        f = sum(a*(t[j]+b[j]-2*t[i]) for i, a in spalte)
        assert hi(f, r)+abs(sum(a for i, a in spalte))*RHO < -1
        gleich.add(j)
    assert gleich == VOR[19] | {19}


def zeuge(ref, E, c0, hat, bit, polynom):
    H, z, G, x, b, frei = ref
    t = z[:N] + [sym(len(H))]
    w = z[N:-1] + [Poly(HALB)]*2
    h, c = direkt(E, t, w)
    assert len(h) == 35 and h[:len(FIDS)] == H[:len(FIDS)]
    assert all(i >= 0 for p in h for ij in p for i in ij)
    # Vergleich der vollen eingehenden Spalten, einschliesslich der Zielorte.
    for j in VOR[19] | {3, 19}:
        assert {u: a for u, a in c.items() if u[1] == j} == {
            u: a for u, a in c0.items() if u[1] == j}
    assert (13, 26) in E and ((13, 25) in E) == bool(bit)
    assert (13, 14) in E and (14, 26) in E
    # Der zusätzliche Parameter fasst den unbekannten exakten Wert ein.
    bindung = hat['w16'] if polynom else b[N+16]+RHO*sym(-1)
    shift, r = fixpunkt(h+[w[16]-bindung], x+[b[25]])
    t = [sub(p, shift) for p in t]
    w = [sub(p, shift) for p in w]
    assert all(w[i] == Poly() for i in Z)
    assert min(min(lo(p, r), 1-hi(p, r)) for i, p in enumerate(w) if i not in Z) > Q('9.4e-8')
    den = [w[i] if i in OFFEN else Poly(1) for i in range(27)]
    assert min(lo(t[j]*den[i]-t[i]*den[j], r) for i, j in E) > Q('2.4e-5')
    gleiche_uhren(c, t, b, r)
    for p, n in zip(t[25:], UHREN[bit], strict=True):
        assert n < lo(p, r)*10**6 <= hi(p, r)*10**6 < n+1
    assert TOL[:2] == (Q('2.2e-9'), Q('5.3e-11'))
    for j, tol in zip((16, 19), TOL[:2], strict=True):
        p = w[j]-hat['w'+str(j)]
        assert -tol < lo(p, r) <= hi(p, r) < tol
    for k, p, name, n, tol in (
            (3, t[3], 't3', GRENZEN[bit][0], Q('1e-22')),
            (N+19, w[19], 'w19', GRENZEN[bit][1], Q('1e-17'))):
        for z0, e in ((b[k], RHO), (hat[name], Q())):
            l, u = z0-e-hi(p, r), z0+e-lo(p, r)
            assert tol < Q(n, 10**24) < l <= u < Q(n+1, 10**24)
    print('w16', 'Polynom' if polynom else 'Referenz', 'V'+str(bit),
          '10^24 Abstände ab', *GRENZEN[bit], '10^6 Endzeiten ab', *UHREN[bit])


def main():
    ref = referenz()
    H, z, G, _, b, frei = ref
    hat = vorgaben(z, b, frei, G)
    _, P, _, alt = daten(N)
    eltern = (11, 13, 23, 24)
    assert alt == frozenset(eltern).union(*(P[i] for i in eltern))
    E0 = ordnung(G, P, (eltern, eltern))
    h0, c0 = direkt(E0, z[:N]+[z[25]], z[N:-1]+[Poly(HALB)]*2)
    assert h0 == H == direkt(G, z[:N], z[N:])[0]
    E = [ordnung(G, P, (a, (14, 23, 24))) for a in ((12, 23, 24), (12, 13, 23, 24))]
    assert E[1] == E[0] | {(13, 25)} and (13, 25) not in E[0]
    for polynom in (False, True):
        for bit in (0, 1):
            zeuge(ref, E[bit], c0, hat, bit, polynom)
    for i, e in enumerate((Q('1.51726e-11'), Q('7.5545e-13'))):
        assert Q(GRENZEN[1][i]-GRENZEN[0][i]-1, 10**24) > 2*e
    print('PASS N26. Vier exakte Existenzbeweise, gleiche strikte Vergangenheiten, verschiedene t3 und w19.')


if __name__ == '__main__':
    main()
