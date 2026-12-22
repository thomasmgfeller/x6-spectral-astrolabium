# SPDX-License-Identifier: Apache-2.0
"""I1.7. Sekantentest am geteilten Ende. Angepasst aus I1.5, ref/ref/sekanten.py."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from teilung import teilen,endform
from sekanten import (vorgrenzen,w7,Z,Q,WT,endgraph,EPS,times,S,mid,rad,D,K,
                      inverse,CELLS,stern)

def mittel(n,j):
    T=n-1
    c,old=endgraph(n,tuple(sorted(endform(n))))
    a,G=teilen(n,j)
    col={i:c[T].get(i,0)+Q(a.get(i,0),2) for i in range(T)}
    if j<=4:
        assert all(not v or i in (4,5,6,11,13)for i,v in a.items())
        assert all(abs(col[i])<=16 for i in range(T))
    c={**c,T:{i:v for i,v in col.items() if v}}
    out={i: {k:row[i] for k,row in c.items() if i in row}for i in range(n)}
    return c,out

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
    c, out = mittel(n, extra)
    from drittes import zeiten
    zeiten(c)
    assert c[T][21]*(2*n-51)>0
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

    assert q < Q(".486")
    return q

if __name__=='__main__':
    for n in (25,26):
        for j in range(1,8):
            if n==25 and j in (2,5):continue
            q=max(check(n,j,k)for k in range(CELLS))
            print(n,j,float(q),flush=True)
