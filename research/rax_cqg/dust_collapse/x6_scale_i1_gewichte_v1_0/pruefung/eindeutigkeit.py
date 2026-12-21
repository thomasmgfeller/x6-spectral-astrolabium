# SPDX-License-Identifier: Apache-2.0
"""Globale Eindeutigkeit in der offenen Variante A für feste Daten.

python3 -IBS eindeutigkeit.py ORDNER_MIT_modell.py
Keine Lösungszentren. Alle Schranken und Inversen über den rationalen Zahlen.
"""
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Ohne Optimierung starten.")
root = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else Path(__file__).resolve().parent
sys.path.insert(0, str(root))
from modell import S, Z, w7, EPS, R, I, SCALE, G, graph, broad, boxes, edge_time

W = (2048, 2050)
K = 2*S
D = I("0.0019", "0.0021")
WT = Q(1, 2**20) + I("-2e-10", "2e-10")
CELLS = 4


def mid(a):
    return (a.l+a.h)/2


def rad(a):
    return (a.h-a.l)/2


def inverse(mat):
    """Gauss-Jordan. Das Ergebnis wird zusätzlich als Linksinverse geprüft."""
    n = len(mat)
    a = [list(map(Q, row))+[Q(i == j) for j in range(n)] for i, row in enumerate(mat)]
    for i in range(n):
        k = next(k for k in range(i, n) if a[k][i])
        a[i], a[k] = a[k], a[i]
        a[i] = [v/a[i][i] for v in a[i]]
        for j in range(n):
            if j != i and a[j][i]:
                a[j] = [x-a[j][i]*y for x, y in zip(a[j], a[i], strict=True)]
    return [r[n:] for r in a]


def times(n, cell, c, products):
    """Volle Zeitgrenzen für die Sekanten, engere Zelle nur für Lösung *."""
    assert 0 <= cell < CELLS
    assert S == 2**21 and Z == (15, 17, 20, 22) and EPS == Q(1, 10**11)
    assert K >= S and 0 < D.l < D.h and EPS*D.h/2 <= R and 0 < WT.l < WT.h < 1
    # An den vier Ausgängen gibt boxes nur einseitige Schranken.
    # Sie gehen weder in die Sekanten noch in die Matrix ein.
    t = {i: I(Q(l, SCALE), Q(h, SCALE))
         for i, (l, h) in enumerate(boxes("H", 32, n, W)) if i not in products}
    # Δt_i = rho_i Δt_3 + [i=7] Δt_7. Mittelpunkte zweier beliebiger
    # Lösungen dürfen im gesamten Zeitintervall t liegen.
    rho = {i: I(0) for i in (0, 1, 2, 7, *Z)}
    rho[3] = I(1)
    for j in (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, *range(23, n-1)):
        assert c[j].keys() <= rho.keys() and 7 not in c[j]
        denom = G(c[j], t, j)
        assert denom.l*denom.h > 0
        rho[j] = (sum(v*(t[j]-t[i])*rho[i] for i, v in c[j].items())/denom).raster(SCALE)
    assert rho.keys() == t.keys()
    assert all(rho[j].l == rho[j].h == 0 for j in (16, 18, 19, 21))
    # Teilbereich des Arguments 2048+S(t_3*-19/6). Die strikte
    # Monotonie wird in broad auf dem ganzen t_3-Bereich geprüft.
    slope = broad("H")
    def at(i):
        z = W[0]-32 + Q(i*(W[1]-W[0]+64), CELLS)
        assert Q("3.165") <= Q(19, 6)+(z-2048)/S <= Q("3.169")
        a = edge_time("H", 32, n, z).copy()
        if n == 26:
            a[24] = a[23]
        return a
    a, b = at(cell), at(cell+1)
    assert a.keys() == b.keys() == t.keys()-{7}
    assert all(slope[j].l*slope[j].h > 0 for j in (3, 4, 5, 6, 11, 12, 13, 14, 23))
    star = {j: I(min(a[j].l, b[j].l), max(a[j].h, b[j].h)) for j in a}
    star[7] = t[7]
    return star, rho


def check(n, cell):
    assert n in (25, 26)
    T = n-1
    products = (8, 9, 10, T)
    rows = [i for i in range(n) if i not in products]
    # Werte der festen Gewichte, bei w_T genügt die obere Schranke.
    fixed = {0: Q(1, 8), 1: Q(1, 8), 2: Q(1, 8), 3: Q(1, 8), 7: w7,
             T: WT.h, **dict.fromkeys(Z, 0)}
    free = [j for j in range(n) if j not in fixed]
    size = len(rows)
    assert size == len(free)+len(products)+2
    _, c, out = graph(n)
    assert all(out[i].keys() <= set(products) for i in products)
    assert all(c[j].get(20, 0)-c[j].get(17, 0) == (EPS if j == 18 else 0)
               for j in range(n))
    star, rho = times(n, cell, c, products)

    def terms(y0):
        y = dict(zip(rows, y0, strict=True))
        # Anstelle von J20 steht die Zeile (J20-J17)/EPS.
        m = y[20]
        y[20] = 0
        def a(i, j):
            return c[j][i]*(y.get(i, 0)-y.get(j, 0))
        return y, m, a

    def central(y0):
        """y^T A0 in Koordinaten SΔt3, SΔt7, Δ(wt) an Ausgängen, Δw."""
        y, m, a = terms(y0)
        p = [-y[3], -y[7]]
        p.extend(sum(a(i, j) for i in c[j]) for j in products)
        for j in free:
            h = sum(a(i, j)*((mid(star[j]) if j not in products else 0)-mid(star[i]))
                    for i in c[j] if i not in products)
            if j == 18:
                h += m*(mid(star[18])-mid(star[17]))
            p.append(h-m*mid(D)/K*c[j].get(20, 0))
        return p

    unit = [[Q(i == j) for j in range(size)] for i in range(size)]
    Y = inverse([central(e) for e in unit])
    H = []
    for y0, e in zip(Y, unit, strict=True):
        assert central(y0) == e
        y, m, a = terms(y0)
        dh = [Q(0), Q(0)]
        dw = []
        for j in range(n):
            if j in Z:
                continue
            # Zeitkoeffizienten nach Zusammenfassung aller Kanten nach j.
            coeff = [Q(0)]*n
            for i in c[j]:
                coeff[i] -= a(i, j)
                if j not in products:
                    coeff[j] += a(i, j)
            assert all(not coeff[i] for i in products)
            if j in free:
                tt = coeff[:]
                if j == 18:
                    tt[18] += m
                    tt[17] -= m
                dw.append(sum(abs(tt[i])*rad(v) for i, v in star.items())
                          +abs(m)*rad(D)*abs(c[j].get(20, 0))/K)
            # Rest der Produktdifferenz mit dem Gewicht der zweiten Lösung.
            # Die normierte Zeile liefert hier wegen Δt18=Δt17=0 nichts.
            slope = sum(coeff[i]*v for i, v in rho.items())
            weight = fixed.get(j, Q(1))
            dh[0] += max(abs(slope.l), abs(slope.h))*weight/S
            dh[1] += abs(coeff[7])*weight/S
        H.append(dh + [Q(0)]*len(products) + dw)

    r = [1000, 30000, 10, 3200, 6400, 1, 40, 40, 80, 1,
         630, 1260, 1, 12, 80, 1, 1, 1, 1, 1] + [1]*(n-24)
    assert len(r) == len(H) == size and min(r) > 0
    assert all(type(h) is Q and h >= 0 for row in H for h in row)
    q = max(sum(h*b for h, b in zip(row, r, strict=True))/x
            for x, row in zip(r, H, strict=True))
    assert q < (Q("0.385") if n == 25 else Q("0.455"))
    return q


if __name__ == "__main__":
    for n in (25, 26):
        for cell in range(CELLS):
            q = check(n, cell)
            print(f"N{n} Zelle {cell+1}  q < {(q*10**12)//1+1}/10^12", flush=True)
    print("PASS Globale Eindeutigkeit je festen Daten, acht rationale Prüfungen.")
