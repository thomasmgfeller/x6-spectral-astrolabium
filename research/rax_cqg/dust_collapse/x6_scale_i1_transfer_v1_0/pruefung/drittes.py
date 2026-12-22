# SPDX-License-Identifier: Apache-2.0
"""Gegenprobe C. N27, Paarregel, eingefrorene Felder und globaler Ausschluss."""
import json
import sys
from functools import lru_cache
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from prognose import Q, REF, TOL, A, FENSTER, raster, vorhersage
from wachstum import RATEN, TAU, GEW7, quelle, wachse
from abschluss import sende, angebote, eltern
sys.path[:0] = [str(REF/'ref'/'ref'), str(REF/'ref'/'ref'/'old'/'i13')]
from schalter import schalte, GRENZEN
from modell import (I, S, EPS, R, Z, w7, graph, G, early, solve_inner, hull,
                    edge_time, WIDE, target)

K = 2*S
WT = Q(1, 2**20)
D_BREIT = I('.0019', '.0021')   # d, nicht D
FEST = {0: Q(1, 8), 1: Q(1, 8), 2: Q(1, 8), 3: Q(1, 8), 7: w7, **dict.fromkeys(Z, Q())}
assert S == 2**21 and w7 == GEW7 and EPS == Q('1e-11') and GRENZEN == FENSTER
assert TAU == dict(zip(Z, map(Q, target['H']['32']), strict=True))
assert A == Q('1.5e-9') and A + D_BREIT.h*EPS < R
VERLETZT = {3, 4, 5, 6, 15, 16, 17, 19, 20, 21, 22}


def ordnung():
    """T der Referenz entfernen, identisches Kind hinzufügen, T neu schliessen."""
    alt, basis, _ = graph(26)
    p = {j: frozenset(alt[j]) for j in range(25)}
    p[25] = p[23]
    kinder = frozenset((23, 24, 25))
    zusatz = frozenset((11, 13))
    ziel = kinder | zusatz
    assert all(eltern(p[j], p) == {4, 5, 6, 21} for j in kinder)
    post = [m for j in p if (m := sende(j, p, {2: 1})) is not None]
    assert {m[1] for m in post if m[0] == 'H'} == kinder
    assert {m[1] for m in post if m[0] == 'R'} == zusatz
    assert angebote(post) == {zusatz.union(pair) for pair in combinations(kinder, 2)}
    assert ziel not in angebote(post)
    p[26] = ziel.union(*(p[j] for j in ziel))
    assert eltern(p[26], p) == ziel and sum(map(len, p.values())) == 222
    assert all(j not in p[j] and all(p[i] < p[j] for i in p[j]) for j in p)

    def spalte(past):
        kern = (1, -9, 16, -8, 0)
        werte = {i: Q(kern[min(4, sum(i in p[h] for h in past))]) for i in past}
        return {i: v for i, v in werte.items() if v}

    assert spalte(p[25]) == basis[23] == basis[24]
    assert spalte(alt[25] | zusatz) == {6: -8, 11: 1, 13: 1, 19: -8, 21: 16,
                                       22: -8, 23: 1, 24: 1}
    c = {j: basis[j] for j in range(25)}
    c[25], c[26] = spalte(p[25]), spalte(p[26])
    assert c[26] == {11: 1, 13: 1, 21: -8, 23: 1, 24: 1, 25: 1}
    return p, c


@lru_cache(None)
def vorbereich():
    """Zeitgrenzen aus den F-Zeilen. Noch beide Wurzeln bei 18 und 21."""
    c = graph(26)[1]
    t, _ = early('H', 32)
    b = t[2].h
    assert 18*b-32 < 8 and 3 + 8*(4-2)**2 - 9*(4-b)**2 < 0
    assert Q(19, 5) < 4 and c[13] == {3: -8, 4: 1, 5: 1, 6: 1}
    grob = t | {3: I(1, 4), 4: I(1, 6), 5: I(1, 6), 6: I(1, 6)}
    for j, z in ((11, 25), (23, 30)):
        a = sum(c[j].values())
        bmax = sum(v*grob[i] for i, v in c[j].items()).h
        dmin = (19 + sum(v*grob[i]*grob[i] for i, v in c[j].items())).l
        assert a > 0 and a*z > bmax and a*z*z - 2*bmax*z + dmin > 0
    assert 3*6 + 16*25 + 8*6 + 24*30 + 26*4 == 1290
    assert Q('3.165') < Q(19, 6) - Q(1292, S) < Q(19, 6) + Q(1292, S) < Q('3.169')
    teile = [solve_inner(t | {3: Q('3.165') + I(k, k+1)/25000}) for k in range(100)]
    u = {i: hull(z[i] for z in teile) for i in teile[0]}
    g = {j: G(c[j], u, j) for j in (3, 14, 19, 21, *WIDE)}
    assert g[14].h < -10 and g[19].h < 0 and g[23].l > 19
    assert Q('-.004') < g[21].l <= g[21].h < Q('.004')
    assert u[19].h < u[18].l <= u[18].h < u[14].l and u[23].h < 30
    assert (u[21]-u[19]).l > Q('.2') and (u[23]-u[21]).l > 1
    assert (u[23]-u[19]).h < Q('1.5')
    # Zeilen 21, 19, 18 und 3, höchstens drei Kinder.
    assert Q('3.5') - 3*Q('1.5')/19 > 3
    assert 16 + 9*3*Q('1.5')/19 < 24 and Q('.2') - 24*Q('.004')/3 > 0
    assert Q('.004')/(3*19) < Q(1, 10000)
    assert g[3].l > 0 and 3*(u[4]-u[3]).h + 16*(u[11]-u[3]).h < 28
    assert g[3].h/8 + 8*(u[13]-u[3]).h + 24*(u[23]-u[3]).h/10000 < 28
    # Zusätzlicher Beitrag in J11 und Grenzen für X8, X9, X10, t7.
    assert Q('.004')/3 + 30*WT < 1 < u[14].l
    assert 16+1+26+8+1 < 8*7 and 16*7+1+20+8 < 8*18 and 1+16*18+43+8 < 8*43
    assert 7+9*18+16*43+120 < 1000 and Q(7000, S-1000) < Q('.0034')
    # Implizite Ableitungen nach t3 bei festen Quellen.
    dr = dict.fromkeys(u, I(0))
    dr[3] = I(1)
    for j in WIDE:
        dr[j] = (sum(v*dr[i]*(u[j]-u[i]) for i, v in c[j].items())/g[j]).raster()
        assert dr[j].l*dr[j].h > 0
    return dr


def zeiten(c):
    """Zeitintervalle für jede zulässige Lösung. Auch für die synchronen Ausgänge in D."""
    T = len(c)-1
    assert T in (24, 25, 26)
    basis = graph(26)[1]
    assert all(c[j] == basis[min(23, j)] for j in range(T))
    assert all(c[T].get(j, 0) == 0 for j in (3, 7, 8, 9, 10, 12, 14, 18))
    assert abs(c[T].get(11, 0)) <= 1 and abs(c[T].get(19, 0)) <= 16
    assert abs(c[T][21]) >= Q('3.5') and all(0 < c[T][j] <= 1 for j in range(23, T))
    dr = vorbereich()
    # edge_time wählt bei 18 die kleinere, bei 21 je nach Argument die
    # kleinere (25) oder grössere (26). Am Ende wird nur der Stamm gebraucht.
    ast = 25 + int(c[T][21] > 0)
    l, h = [edge_time('H', 32, ast, 2048+i) for i in (-30, 30)]
    t = dict(l)
    for j in (3, *WIDE):
        a, b = (l[j], h[j]) if dr[j].l > 0 else (h[j], l[j])
        t[j] = I(a.l, b.h)
    t[7] = I('6.9966', '7.0034')
    t.update(dict.fromkeys(range(23, T), t[23]))
    assert set(t) == set(range(T)) - {8, 9, 10}
    assert G(c[18], t, 18).h < 0 and (c[T][21]*G(c[21], t, 21)).l > 0
    return t


def ausschluss(c):
    t = zeiten(c)
    # Rationale Multiplikatoren. Der Beitrag der normierten Differenz
    # (J20-J17)/EPS ist separat in m enthalten.
    y = dict.fromkeys(range(27), Q())
    y.update({0: Q(1000), 1: Q('662.8186946'), 2: Q('-31.0826936'),
              11: Q('138.5167096'), 12: Q('.5598094'), 14: Q('173.9032075'),
              15: Q('-352.9175935'), 17: Q('-115.9878050'), 18: Q('-17553.7423673'),
              19: Q('16364.3245119'), 21: Q('-4241.0968259')})
    y[4] = y[5] = y[6] = Q('2.0451505')
    y[13] = -y[12]
    y[22] = -y[14]-y[18]-y[19]
    y[16] = -y[11]-y[17]
    y[23] = y[24] = y[25] = (8*y[21]-y[11]-y[13])/3
    m = Q('198715.4137085')
    assert all(c[j].get(20, 0)-c[j].get(17, 0) == (EPS if j == 18 else 0) for j in c)
    assert not any(y[i] for i in (3, 7, 8, 9, 10, 20, 26))
    B = {}
    for j, col in c.items():
        a = {i: cij*(y[i]-y[j]) for i, cij in col.items()}
        # Koeffizienten gleicher Zeiten vor der Intervallauswertung sammeln.
        h = {i: -v for i, v in a.items()}
        h[j] = sum(a.values())
        if j == 18:
            h[18] += m
            h[17] -= m
        assert all(h.get(i, 0) == 0 for i in (8, 9, 10, 26))
        B[j] = sum((v*t[i] for i, v in h.items() if v), I(0)) - m*D_BREIT/K*col.get(20, 0)
    fest = FEST | {26: WT}
    frei = B.keys() - fest.keys()
    assert len(frei) == 17 and min(B[j].l for j in frei) > Q('.00004')
    grund = sum(B[j]*w for j, w in fest.items())
    for modus, (lo, hi) in FENSTER.items():
        # Das Tripel aus schalte und sämtliche weiteren Sollterme sind affin in D und a.
        for D in (lo, hi):
            d = D/10**6
            assert D_BREIT.l <= d <= D_BREIT.h
            soll = sum(y[i]*v for i, v in enumerate(schalte(modus, D, 1, 0)[:3]))
            for a in (-A, A):
                C = grund - soll - y[17]*(a-EPS*d)/2 + y[22]*a - m*d
                assert C.l > Q('.041')
    assert Q('.041')/sum(abs(y[j]) for j in range(3)) > Q('2.42e-5')


def feldintervall(modus, c):
    daten = RATEN[modus, 1]
    def bereich(k):
        mitte = sum(v for i, j, h, v in daten[k] if i+j+h == 0)
        radius = sum(abs(v) for i, j, h, v in daten[k] if i+j+h)
        return mitte + I(-radius, radius)
    assert daten['t23'] == daten['t24'] and daten['w23'] == daten['w24']
    t = {i: bereich('t'+str(i)) for i in (3, 4, 5, 6, 16, 19, 21, 23, 25)}
    t[2] = I(2+Q(32, S))
    assert (A + D_BREIT.h*EPS)/K < Q('1e-15')
    t.update({i: v + I('-1e-15', '1e-15') for i, v in TAU.items()})
    g = G(c[21], t, 21)
    r = 3*bereich('w23')*(t[23]-t[21]) - 8*WT*(t[25]-t[21]) - g*bereich('w21')
    assert g.l > Q('.0039') and Q('-7.38e-5') < r.l <= r.h < Q('-7.25e-5')
    # t[25] bezeichnet hier noch die I1.6-Endzeit. Das zusätzliche Kind
    # übernimmt die Rolle 23. Die alte Endspalte wird in ordnung() überprüft.
    alt = {6: -8, 11: 1, 13: 1, 19: -8, 21: 16, 22: -8, 23: 1, 24: 1}
    dc = {i: c[26].get(i, 0)-alt.get(i, 0) for i in range(25)}
    assert {i for i, v in dc.items() if v} == {6, 19, 21, 22}
    assert c[25].keys() == VERLETZT
    for i in VERLETZT:
        diff = c[25][i]*bereich('w23')*(t[23]-t[i]) + dc[i]*WT*(t[25]-t[i])
        assert diff.l > Q('2.4e-7')+TOL[2] or diff.h < -Q('2.4e-7')-TOL[2]
    return r


def feldprobe(p, c):
    daten = (ROOT/'Prognosen.json').read_bytes()
    assert daten == vorhersage()
    soll = [r for r in json.loads(daten)['Prognosen'] if r['s'] == 1]
    faelle = [(m, k, D, a, W) for m in 'LBU' for k, (D, a, W) in enumerate(raster(m))]
    assert len(faelle) == len(soll) == 84
    grenzen = {m: feldintervall(m, c) for m in 'LBU'}
    for r, (m, k, D, a, W) in zip(soll, faelle, strict=True):
        assert r['Modus'] == m and r['N'] == 26 and r['k'] == k
        assert (D, a, W) == tuple(Q(r[v]) for v in ('D', 'a', 'W'))
        past, f, _ = wachse(m, D, a, 1, W)
        assert past['T'] == p[26] - {25} and all(past[i] == p[i] for i in range(25))
        assert f[23] == f[24]
        f[25], f[26] = f[23], f.pop('T')
        t, w = zip(*(f[i] for i in range(27)), strict=True)
        assert (w[16], w[19]) == (Q(r['x']), Q(r['y']))
        assert all(t[j] > t[i] for j in p for i in p[j])
        assert all(w[i] == v for i, v in (FEST | {26: WT}).items())
        assert all(0 < w[j] < 1 for j in c if j not in Z)
        assert all(t[i] == TAU[i]+quelle(i, D, a)/K for i in Z)
        F = {j: Q(19) for j in (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, 23, 24, 25)}
        J = dict.fromkeys(c, Q())
        for j, col in c.items():
            for i, v in col.items():
                if j in F:
                    F[j] += v*(t[j]-t[i])**2
                fluss = v*w[j]*(t[j]-t[i])
                J[i] += fluss
                J[j] -= fluss
        assert not sum(J.values())
        for j in (8, 9, 10, 26):
            del J[j]
        for j, v in enumerate(schalte(m, D, 1, 0)[:3]):
            J[j] -= v
        J[3] -= S*(t[3]-Q(19, 6)) - (W-2048)
        J[7] -= S*(t[7]-7)
        for j in Z:
            J[j] -= quelle(j, D, a)
        assert len(F) + len(J) == 37 and max(map(abs, F.values())) < TOL[2]
        assert grenzen[m].l <= J[21] <= grenzen[m].h
        verletzt = {i for i, v in J.items() if abs(v) >= TOL[2]}
        assert verletzt == VERLETZT and min(abs(J[i]) for i in verletzt) > Q('2.4e-7')


if __name__ == '__main__':
    p, c = ordnung()
    print('C | N27, 222 Relationen. 3 Paarangebote, keines mit allen drei Kindern.')
    feldprobe(p, c)
    print('C | 84 Feldproben mit je 37 Zeilen, je 11 Verletzungen. Alle Quader J21 < -7.25e-5.')
    ausschluss(c)
    print('PASS C | Keine zulässige Lösung in L, B, U. C > 0.041, alle 17 B_j > 0.00004.')
