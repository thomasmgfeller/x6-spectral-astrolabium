# SPDX-License-Identifier: Apache-2.0
"""I1.20. Untergrenzen fuer Beitraege ausserhalb der drei Geschwister."""
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne Optimierung starten.')
root = Path(__file__).resolve().parent.parent
R = root / 'ref'
sys.path.insert(0, str(R / 'grenze19'))
from zeiten import GRENZEN, H, I, quellen, regel, schalte, uhren

S = 2**21
TMAX = 17
LAST = H * TMAX
# Vorschlaege einer linearen Optimierung. Die Pruefung verwendet nur Brueche.
# Reihenfolge 0 bis 6, 11 bis 23. In N26 wiederholt 24 den Faktor von 23.
VEKTOREN = {
    -1: """-5.71840122 -4.44870522 -1.48684774 -1 1.89501137 1.89501137 1.89501137
    2.17354154 1.89197849 -1.79246927 2.73426131 4.48644625 -0.69854462
    -0.66597620 15.86307112 10.43873018 -0.66597620 -14.60878564 -28.98630800 2.29276614""",
    1: """-5.71737874 -4.44775402 -1.48613669 -1 1.89496356 1.89496356 1.89496356
    2.17037192 1.89196468 -1.79245618 2.73028220 4.48579243 -0.69803016
    -0.66464915 15.83971943 10.42276843 -0.66464915 9.37561762 -28.94301581 3.76385741""",
}

# Alle Ganzzahlen in Millionensteln. Erste Zeile je Zweig fuer U und L(1941),
# zweite Zeile einschliesslich L bis 1942.75. Obere Grenzen vor den unteren.
GRENZWERTE = {
    -1: (543788000, ((3902615, 130200, 129900, 5180), (3919059, 113700, 113500, 4520))),
    1: (552380000, ((3989357, 43300, 43000, 1710), (4006003, 26600, 26400, 1050))),
}


def uhr7(e, g, w, felder):
    """Die Zeilen 15, 11, 12, 14, 7 mit einer Schranke je offener Endsumme."""
    t = dict(felder)
    wt = {j: I(w[j]) if j in w else I(0, 1) for j in range(e)}
    X = {}

    def reaktion(i):
        val = I(-16*LAST, 16*LAST)
        for (k, j), c in g.items():
            if k == i:
                val += c * (X[j]-wt[j]*t[i] if j in (8, 9, 10) else wt[j]*(t[j]-t[i]))
            if j == i:
                val -= c * wt[j] * (t[j] - t[k])
        return val

    assert g[15, 7] == -8 and w[15] == 0 and w[7] > 0
    # Die jeweils gesuchte Variable zunaechst null setzen, dann isolieren.
    t[7] = I(0)
    t[7] = -reaktion(15) / (g[15, 7]*w[7])
    assert -3000 < t[7].l <= t[7].h < 1200
    for radius in (Q('0.031'), Q('0.001')):
        for i, j in ((11, 8), (12, 9), (14, 10)):
            assert g[i, j] == -8 and not any(k == i and j < h <= 10 for k, h in g)
            X[j] = I(0)
            X[j] = -reaktion(i) / g[i, j]
        t[7] = 7 + reaktion(7)/S
        assert 7-radius < t[7].l <= t[7].h < 7+radius
    return I('6.999', '7.001')


def pruefe(s):
    e, alle, f, w = regel(s)
    g = {ij: c for ij, c in alle.items() if ij[1] < e and c}
    P = {i: {j for j, k in alle if k == i} for i in range(e)}
    assert all(P[i] <= P[j] for j in P for i in P[j])
    assert {i: g[i, 3] for i in P[3]} == {0: 16, 1: -9, 2: 1}
    assert {j: c for (i, j), c in g.items() if i == 3} == {
        4: 1, 5: 1, 6: 1, 11: 16, 13: -8, **{j: -8 for j in range(23, e)}}
    assert {j for j in P if 3 in P[j] and not any(3 in P[k] for k in P[j])} == {4, 5, 6}
    for j in (4, 5, 6):
        assert j in f and {i: g[i, j] for i in P[j]} == {0: -8, 1: 16, 2: -9, 3: 1}
    assert all(7 in P[j] for j in (8, 9, 10))
    assert w[3] == Q(1, 8) and H == Q(1, 2**20)
    p = quellen(I('-1.5e-9', '1.5e-9'), I(1901, 2050)/10**6)
    assert p[15] == 0
    breit, _ = uhren(s, g, f, I(-32, 34), p)
    assert set(breit) == set(P) - {7, 8, 9, 10}
    assert all(v.l >= 0 for v in breit.values())
    assert 0 < (16*(breit[11]-breit[3])).l and (16*(breit[11]-breit[3])).h < Q('25.075')
    t7 = uhr7(e, g, w, breit)
    L = dict(zip([*range(7), *range(11, 24)], map(Q, VEKTOREN[s].split()), strict=True))
    if s == 1:
        L[24] = L[23]
    assert set(L) == set(breit) and L[3] == -1

    def d(j):
        return sum(L[i]*g[i, j] for i in L if (i, j) in g)

    for j, i in ((10, 14), (9, 12), (8, 11)):
        L[i] -= max(0, d(j))/g[i, j]
    assert all(d(j) <= 0 for j in (8, 9, 10))
    # Alle moeglichen Endspalten, einschliesslich Enden nach 7 bis 10.
    ideals = [set()]
    for i in sorted(P, key=lambda j: len(P[j])):
        ideals += [V | {i} for V in ideals if P[i] <= V]
    assert len(ideals) == (452 if s < 0 else 488)
    alpha = Q(0)
    for V in ideals:
        col = {i: (1, -9, 16, -8, 0)[min(4, sum(i in P[j] for j in V))] for i in V}
        assert all(abs(c) <= 16 for c in col.values())
        alpha = max(alpha, sum(max(0, L[i]*col[i]) for i in V if i in L))

    def rest(Z):
        t, _ = uhren(s, g, f, Z, p)
        val = -sum((L[i]*v for i, v in p.items()), I(0))
        for j in range(e):
            if j in L:
                k = sum(((L[i]-L[j])*g[i, j]*(t[j]-t[i])
                         for i in P[j] if (i, j) in g), I(0))
                if j in (4, 5, 6):
                    k += t[j]-t[3]
            else:
                # An 8,9,10 traegt dieselbe Formel wegen d(j)<=0 nach oben ab.
                k = d(j)*t7 - sum((L[i]*g[i, j]*t[i] for i in L if (i, j) in g), I(0))
            val += w[j]*k if j in w else I(0, max(0, k.h))
        return val.h

    basis = max(rest(I(i, i+2)) for i in range(-32, 34, 2))
    E = (breit[3] + (9-breit[2])/8).l
    assert E > Q('4.04164') and GRENZEN['L'][0] <= 1941 < Q('1942.75') <= GRENZEN['L'][1]
    ober, werte = GRENZWERTE[s]
    assert 0 <= alpha <= Q(ober, 10**6)
    print('N%d | %d Ideale | 33 Z-Intervalle | 6.999 < t7 < 7.001 | alpha x 10^6 <= %d'
          % (e+1, len(ideals), ober))
    cases = [('L', Q(1941)), *[('U', D) for D in GRENZEN['U']]]
    for name, gr, (B, A, R0, W) in (
            ('U/L1941', cases, werte[0]),
            ('L1941..1942.75', cases+[('L', Q('1942.75'))], werte[1])):
        b = basis - min(sum(L[i]*v for i, v in enumerate(schalte(m, D, s, 0)[:3]))
                        for m, D in gr)
        assert b <= Q(B, 10**6)
        roh = Q('4.04164') - Q(B, 10**6) - Q(ober, 10**6)*LAST
        stamm = roh - 16*LAST
        assert roh > Q(A, 10**6) and stamm > Q(R0, 10**6) > Q('25.075')*Q(W, 10**6)
        print('PASS', name, '| x 10^6 | b <=', B, '| A3-F456 >', A,
              '| Stammrest >', R0, '| w11 >', W)


if __name__ == '__main__':
    for s in (-1, 1):
        pruefe(s)
    print('PASS | I1.20 | Nicht unmittelbare Ausgaenge bei 3, Tmittel <= 17')
