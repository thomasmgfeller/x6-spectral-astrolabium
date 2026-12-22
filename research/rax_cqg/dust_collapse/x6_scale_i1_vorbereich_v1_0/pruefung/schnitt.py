# SPDX-License-Identifier: Apache-2.0
"""Schnittgleichungen in N25/N26. Aufruf mit python3 -IBS schnitt.py.

Verwendet nur Modell, Ordnung, Polynome und rationale Intervallarithmetik
aus old/i13. Keine Lösungsvektoren, Antworttafeln oder Näherungswerte.
Die geprüften Strukturidentitäten sind in schnitt.md hergeleitet.
"""
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Prüfung ohne -O oder -OO starten.")
sys.path.insert(0, str(Path(__file__).resolve().parent / 'old' / 'i13'))
from arithmetik import C, S, Z, M, tau, relation, sym
from intervalle import I, roots

K = 2*S
EPS = Q(1, C)
D = I('0.0019', '0.0021')
H = I('-1e-8', '1e-8')
WORT = I(2048, 2050)
J0 = I('-1.51', '-0.187')


def zeiten(n, E, c):
    # Bedingt auf |J3|<32. Der Vorbeweis steht in der Vorstudie, § 2.4.
    assert S == 2**21 and C == 10**11 and tuple(Z) == (15, 17, 20, 22)
    soll = dict(zip(Z, map(Q, tau['H']['32']), strict=True))
    assert soll[17] == soll[20] == Q(39, 8)
    p = {15: I(0), 17: H-D/(2*C), 20: H+D/(2*C), 22: -2*H}
    t = {0: I(0), 1: I(1), 2: I(2+Q(32, S)),
         3: Q(19, 6)+(WORT-2048+I(-32, 32))/S}
    t.update({j: soll[j]+p[j]/K for j in Z})
    G = {}
    for j in (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, *range(23, n-1)):
        row = {i: v for (i, k), v in c.items() if j == k}
        past = {i for i, k in E if j == k}
        assert past <= t.keys()
        vals = roots(row, t)
        good = [v for v in vals if all(v.l > t[i].h for i in past)]
        assert all(v in good or any(v.h < t[i].l for i in past) for v in vals)
        assert len(good) == (2 if j in (18, 21) else 1)
        t[j] = good[-1 if j == 21 and n == 26 else 0]
        G[j] = sum(v*(t[j]-t[i]) for i, v in row.items())
        assert G[j].h < 0 or G[j].l > 0
    assert G[18].h < 0 and ((2*n-51)*G[21]).l > 0
    assert {i for i, k in E if k in (16, 18, 19, 21)}.isdisjoint({3})
    assert t[22].l > t[19].h and t[14].l > Q('6.334')
    return t, G


def schnitte(n, E, c):
    # Bei festen Zeiten ist der Eintrag der Aussenspalte j in Zeile i
    # gleich c_ij*(t_j-t_i). Auf einer Relation ist die Zeitdifferenz > 0.
    rows = (0, 1, 15, 2, 16, 19, 3)
    cols = (4, 18, 21, 11, 8, 9, 13)
    diag = (-8, -8, 16, -8, -8, 16, -8)
    assert set(rows[:5]) == {i for i, j in E if j == 16} | {16}
    assert set(rows[:6]) == {i for i, j in E if j == 19} | {19}
    for k in (5, 6, 7, 10):
        ideal = set((rows+(17, 20, 22))[:k])
        assert len(ideal) == k and all(i in ideal for i, j in E if j in ideal)
    for k, (i, j, h) in enumerate(zip(rows, cols, diag, strict=True)):
        assert c[i, j] == h and (i, j) in E
        assert all((i, l) not in c for l in cols[k+1:])
    # Erweiterter Schnitt, Pivotblöcke ohne J16. Das Paar in Spalte 8
    # steht für w8,z8. Die späteren Spalten sind in früheren Zeilen null.
    blocks = [((0,), (4,)), ((1,), (18,)), ((15,), (21,)),
              ((17, 20), (8,)), ((19, 22), (9, 10)), ((2,), (11,)), ((3,), (13,))]
    outer = {j for _, js in blocks for j in js}
    assert outer.isdisjoint({0, 1, 2, 3, 7, *Z, n-1, 16, 19})
    for k, (rs, js) in enumerate(blocks):
        assert all((i, j) not in c for i in rs for _, later in blocks[k+1:] for j in later)
        assert all((i, j) in c for i in rs for j in js)
    assert c[17, 8] == c[20, 8] == -8
    assert all((c[i, 9], c[i, 10]) == (16, -8) for i in (19, 22))
    assert (9, 10) in E and (D/(C*K)).l > 0
    # Determinanten der beiden 2x2-Blöcke als formale Polynome.
    a, b, r, s = map(sym, range(4))
    assert 8*a*(-8)-8*b*(-8) == 64*(b-a)
    assert 16*(r-a)*(-8)*(s-b)-16*(r-b)*(-8)*(s-a) == -128*(s-r)*(b-a)


def identitaet(n, E, c, t, G):
    def aus(i):
        return {j: h for (k, j), h in c.items() if i == k and j not in Z}
    assert aus(0) == {1: 1, 2: -9, 3: 16, 4: -8, 5: -8, 6: -8, 16: -8}
    assert aus(1) == {2: 1, 3: -9, 4: 16, 5: 16, 6: 16, 16: 16, 18: -8, 19: -8}
    assert {i: h for (i, j), h in c.items() if j == 1} == {0: 1}
    for j in (4, 5, 6):
        assert {i: h for (i, k), h in c.items() if k == j} == {0: -8, 1: 16, 2: -9, 3: 1}
    # Gemeinsames affines H der drei Zeilen, einschliesslich 18 mit c=1.
    basis = aus(20)
    assert basis[18] == 1 and 19 not in basis
    assert aus(17) == (basis | {18: 1-EPS})
    assert aus(16) == (basis | {18: 1-EPS, 19: 1})
    # Die zwei Identitäten für die Extrapolation, mit den Nennern
    # multipliziert. a=t16, b=t17, r=t20, s=t18, o=tau17=tau20.
    a, b, r, s, o = map(sym, range(5))
    assert (r-a)*(b-o)+(a-b)*(r-o) == (r-b)*(a-o)
    assert (r-a)*(s-b)-(r-b)*(s-a) == (b-a)*(s-r)
    gamma = K*(t[17]-t[16])*(t[18]-t[20])/D
    assert 254000000 < gamma.l <= gamma.h < 281000000
    # Ableitungen der verbleibenden Gleichung L nach x und y,
    # multipliziert mit (t18-1)/Gamma, sowie das exakte Steigungsintervall.
    a = t[4]
    lx = 2*(t[16]/a-1)-G[16]*(t[18]-1)/gamma
    ly = 1-t[19]+(t[19]-t[16])*(t[18]-1)/gamma
    slope = -lx/ly
    assert lx.l > 0 and ly.h < 0
    assert Q('.01691') < slope.l <= slope.h < Q('.01695')
    # u=w18 bei festem x,y. A=w4+w5+w6 ist positiv und A<=B/a.
    B = ((1-9*t[2]+16*t[3])/8-J0)/8
    A = I(0, (B/a).h)
    assert A.h < Q('.185')
    da = (a-t[3])/G[4]
    du = (-Q(9, 64)+(1-1/a)/2+2*da*A/a)/(t[18]-1)
    assert Q('.042') < du.l <= du.h < Q('.058')
    assert (du*gamma).l > 10**7


def fluss(n, E, c, t, G, w7):
    assert c[16, 19] == 1 and c[16, 7] == 16 and c[19, 7] == 1
    assert (14, 7) in E and (16, 19) in E
    assert Q('.99987') < -G[16].h <= -G[16].l < Q('.99988')
    assert Q('1.00036') < -G[19].h <= -G[19].l < Q('1.00037')
    assert (t[19]-t[16]).l > Q('.99902')
    assert (G[16]*G[19]).l > 1
    for i, minimum in ((16, '.1468'), (19, '.00524')):
        assert c[i, 7]*w7*(t[14].l-t[i].h) > Q(minimum)
    neg = lambda i: {j for (k, j), v in c.items() if k == i and v < 0}
    assert neg(16) == ({8, 21, 24} if n == 25 else {8, 21})
    assert neg(19) == ({8, 10, 23} if n == 25 else {8, 10, 23, 24, 25})


def pruefe():
    for n in (25, 26):
        E, kanten = relation(n, M)
        c = {(i, j): Q(h, C) for i, j, h in kanten}
        fixed = M[str(n)]['fixed']
        assert all(Q(fixed[str(n+i)]) == 0 for i in Z)
        assert all(Q(fixed[str(n+i)]) == Q(1, 8) for i in range(4))
        w7 = Q(fixed[str(n+7)])
        t, G = zeiten(n, E, c)
        schnitte(n, E, c)
        identitaet(n, E, c, t, G)
        fluss(n, E, c, t, G, w7)
        print(f'PASS N{n} | Ränge 5/5, 6/6, 7/7 | Quellen mit festem t3: 9/10, '
              '0.01691 < dy/dx < 0.01695 | mit freiem t3: dL/dt3 > 10^7')
        print(f'PASS N{n} | Flüsse aus dem Schnitt: Rang 2, det > 1 | '
              'negative Bruttobeträge > 0.1468 und > 0.00524')


if __name__ == '__main__':
    pruefe()
