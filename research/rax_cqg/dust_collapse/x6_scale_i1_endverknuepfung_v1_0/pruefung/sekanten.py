# SPDX-License-Identifier: Apache-2.0
"""I1.5. Sekanten für 21 Endverknüpfungen, je vier Zeitintervalle.

Angepasst aus ref/old/eindeutigkeit.py. Der Sternzustand darf unzulässige
Gewichte oder Produkte an 8, 9, 10, T haben. Die zweite Lösung muss zulässig
sein. Die Begründung und die genauen Voraussetzungen stehen in sekanten.md.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Ohne Optimierung starten.")
HERE = Path(__file__).resolve().parent
REF = HERE/'ref'
if not REF.exists():
    REF = HERE.parent
sys.path.insert(0, str(REF/'old'/'i13'))
from modell import (S, Z, w7, EPS, R, I, SCALE, G, graph, broad, boxes,
                    edge_time, early, solve_inner)

W = (2048, 2050)
K = 2*S
D = I("0.0019", "0.0021")
WT = I(Q(1, 2**20))
CELLS = 4


def letzte_spalte(src, past):
    # Keines der sechs ausgezeichneten Paare hat T als Ziel.
    return {i: Q((1, -9, 16, -8, 0)[min(4, sum(i in src[k] for k in past))])
            for i in past}


@lru_cache(None)
def varianten(n):
    """Alle transitiv abgeschlossenen Erweiterungen am Ende mit c16,T und c19,T fest."""
    assert n in (25, 26)
    src, c, out = graph(n)
    T = n-1
    available = sorted(set(range(T))-src[T])
    assert available == [7, 8, 9, 10, 11, 12, 13, 14, 18] and not out[T]
    old = letzte_spalte(src, src[T])
    assert {i: v for i, v in old.items() if v} == c[T]
    ans = []
    for size in range(len(available)+1):
        for extra in combinations(available, size):
            past = src[T] | set(extra)
            if not all(src[i] <= past for i in past):
                continue
            col = letzte_spalte(src, past)
            if all(col[i] == old[i] for i in (16, 19)):
                ans.append(extra)
    basic = ((), (11,), (13,), (11, 12), (11, 13), (11, 12, 13), (11, 12, 13, 14))
    expected = set(basic) if n == 25 else set(basic) | {e+(18,) for e in basic}
    assert len(ans) == len(expected) and set(ans) == expected
    return tuple(ans)


def endgraph(n, extra):
    assert tuple(sorted(extra)) in varianten(n)
    src, c, _ = graph(n)
    T = n-1
    past = src[T] | set(extra)
    col = letzte_spalte(src, past)
    new = {**c, T: {i: v for i, v in col.items() if v}}
    changed = {i for i in range(T) if c[T].get(i, 0) != col.get(i, 0)}
    assert changed <= {4, 5, 6, 11, 12, 13, 14, 18}
    if n == 26 and set(extra) == {13}:
        assert changed == {4, 5, 6, 13}
        assert all(c[T][i] == 16 and col[i] == -8 for i in (4, 5, 6))
        assert col[13] == 1
    assert all(col.get(i, 0) == int(i in extra) for i in (14, 18))
    assert not (18 in extra and n == 25)
    assert all(abs(col.get(i, 0)) <= 16 for i in (11, 12, 14))
    for i in (0, 1, 2, 3, 7, 15, 16, 17, 19, 20, 21, 22, *range(23, T)):
        assert new[T].get(i, 0) == c[T].get(i, 0)
    new_out = {i: {j: row[i] for j, row in new.items() if i in row} for i in range(n)}
    return new, new_out


@lru_cache(None)
def vorgrenzen():
    # Gemeinsame Zeithüllen, noch mit beiden Wurzeln bei 18 und 21.
    assert 0 < D.l < D.h and (Q('1.5e-9')+EPS*D.h)/2 < R
    assert Q('1.5e-9') < R and K >= S and WT.h < Q('1e-6')
    broad("H")
    t, _ = early("H", 32)
    for k in range(100):
        u = solve_inner(t | {3: Q('3.165')+I(k, k+1)/25000})
        assert Q('6.32') < u[14].l and u[18].h < Q('5.73')
        assert Q('4.99') < u[19].l and u[19].h < u[18].l < u[18].h < u[14].l
        assert u[23].h-u[18].l < Q('1.5') and u[23].h < 30
        assert all(u[j].l > 0 for j in (11, 12, 14, 18))
    # Klammer im affinen H_0 bei t18. Das Interpolationsgewicht
    # (t14-t18)/(t14-t19) wächst in t14 und t19 und fällt in t18.
    assert Q('.11')*(Q('6.32')-Q('5.73'))/(Q('6.32')-Q('4.99')) > Q('.04')
    assert Q('.067')/6 < Q('.012') < Q('.04')
    # Die drei Zusatzterme in den Produktschranken sind jeweils < t7.
    assert 16*(Q('.067')/8 + 30*WT.h) < Q('.135') < 1
    assert 16+1+26+8+1 < 8*7 and 16*7+1+20+8+1 < 8*18
    assert 1+16*18+43+8+1 < 8*43
    assert 7+9*18+16*43+120 < 1000 and Q(7000, S-1000) < Q('.0034')


def stern(n, t, r):
    """Ausreichende Zeithüllen für den algebraischen Sternzustand.

    t und r sind die Zeitpolynome und Radien des Existenznachweises.
    Die vier Ausgangsprodukte werden hier nicht verwendet. Der Aufrufer
    zertifiziert die Gleichungen und die festen Modelldaten am Fixpunkt.
    """
    from arithmetik import lo, hi
    assert n in (25, 26) and len(t) == n
    src, c, _ = graph(n)
    assert -32 <= lo(S*(t[3]-Q(19, 6)), r)
    assert hi(S*(t[3]-Q(19, 6)), r) <= 34
    assert 7-Q('.0034') <= lo(t[7], r) <= hi(t[7], r) <= 7+Q('.0034')
    for j in (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, *range(23, n-1)):
        assert all(lo(t[j]-t[i], r) > 0 for i in src[j])
    for j, sign in ((18, -1), (21, 2*n-51)):
        gj = sum(v*(t[j]-t[i]) for i, v in c[j].items())
        assert lo(sign*gj, r) > 0
    return True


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


@lru_cache(None)
def times(n, cell):
    # Alle F-Zeilen und ihre Vorgänger stimmen in jeder Endvariante überein.
    c = graph(n)[1]
    products = (8, 9, 10, n-1)
    assert 0 <= cell < CELLS
    assert S == 2**21 and Z == (15, 17, 20, 22) and EPS == Q(1, 10**11)
    assert K >= S and 0 < D.l < D.h and EPS*D.h/2 <= R and 0 < WT.l == WT.h < 1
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


def check(n, extra, cell):
    vorgrenzen()
    assert n in (25, 26)
    T = n-1
    products = (8, 9, 10, T)
    rows = [i for i in range(n) if i not in products]
    # Diese Gewichtsschranken betreffen ausschliesslich die zweite Lösung.
    fixed = {0: Q(1, 8), 1: Q(1, 8), 2: Q(1, 8), 3: Q(1, 8), 7: w7,
             T: WT.h, **dict.fromkeys(Z, 0)}
    free = [j for j in range(n) if j not in fixed]
    size = len(rows)
    assert size == len(free)+len(products)+2
    c, out = endgraph(n, extra)
    assert all(out[i].keys() <= set(products) for i in products)
    assert all(c[j].get(20, 0)-c[j].get(17, 0) == (EPS if j == 18 else 0)
               for j in range(n))
    star, rho = times(n, cell)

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
    if n == 26 and set(extra) == {13}:
        assert q < Q(".454097")
    return q


if __name__ == "__main__":
    count = 0
    for n in (25, 26):
        for extra in varianten(n):
            upper = max(check(n, extra, cell) for cell in range(CELLS))
            count += 1
            print(f"N{n} Zusatz {extra} q < {(upper*10**12)//1+1}/10^12", flush=True)
    assert count == 21
    print("PASS 21 Endvarianten, 84 Sekantentests. Jeder zulässige Zustand stimmt mit einem vorhandenen Sternzustand überein.")
