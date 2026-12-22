# SPDX-License-Identifier: Apache-2.0
"""I1.11 · Klassische Zeiger im dimensionslosen S1-Modell.

Die schnelle Rechnung setzt die geprüften Sätze I1.9 und I1.10 voraus.
Mit --paare werden die acht Zweigprüfungen aus kegel.py erneut ausgeführt.
"""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Bitte ohne -O ausführen.')
REF = Path(__file__).resolve().parents[1]/'ref'
for rel, digest in (
    ('antwort.py', 'a5a505d955efaa38aadee8af38ec7682dd8e2ee4bedb923ab4cc18ccb4775f2f'),
    ('ref/kegel.py', '71f55649c7ccbdd3f7a8640e842e01deb707611fc8780374b37be614d808578f')
):
    assert sha256((REF/rel).read_bytes()).hexdigest() == digest
sys.path[:0] = [str(REF),str(REF/'ref')]
import antwort as ant
import kegel as kg
from kegel import (I, S, W, EPS, O, Z, GEW7, DEN, FEST, daten, ordnung, spalten,
                   grund, altbox, nah, fix, norm, mid, inverse, mm)
from einzel import sym, Poly

LAM = Q(23,128)
D3, D19 = Q('1e-23'), Q('1e-18')
E3, E19 = Q('1.71e-24'), Q('4.6e-25')
P0 = Q('1e-52')
DELTA = Q('1e-29')
RADIUS = Q('1e-12')


def auslesen():
    # Auch die Anfangszeiten 1 und 2 bleiben bei der Ableitung symbolisch.
    t1,t2,t3,t15,t16,t19 = map(sym,range(6))
    p = {0:(Q(),Q(1,8)),1:(t1,Q(1,8)),2:(t2,Q(1,8))}
    assert ant.antwort3(p|{3:(t3,Q(1,8))}) == (27*t1-4*t2-23*t3)*Q(1,128)
    for x,y in ((1,0),(0,1)):
        a = ant.antwort19(p|{15:(t15,Q()),16:(t16,Q(x)),19:(t19,Q(y))})
        assert a == Poly(-LAM*y)
    assert ant.LAMBDA == LAM and kg.REST == Q('7e-21')
    # Maximale Fläche der Scherung im (Q,P)-Raum bei einseitigem Messbudget.
    for j,coeff,e,lower,upper in (
        (3,Q(27,128),Q('1.7e-23'),Q('2.2565e-42'),Q('2.2566e-42')),
        (19,2*LAM,Q('1.79e-18'),Q('1.3946e-37'),Q('1.3947e-37'))
    ):
        b = kg.REST/coeff
        assert lower < 4*b*e < upper
        print('Ort', j, '| Flächenobergrenze 4 e b =',4*b*e)
    # Einfache glatte Schwelle, Polynom auf [0,1].
    # S' = 30 v² (1−v)². Koeffizienten ab Grad null.
    coeff = [0,0,0,10,-15,6]
    d = [j*a for j,a in enumerate(coeff)][1:]
    dd = [j*a for j,a in enumerate(d)][1:]
    assert d == [0,0,30,-60,30]
    assert sum(coeff)==1 and sum(d)==sum(dd)==coeff[0]==d[0]==dd[0]==0
    assert 2*30*Q(1,4)**2 < 4
    for m in (1,2):
        assert Q(1,8)+P0 < Q(1,2*m) < Q(1,m)-Q(1,8)-P0
    assert Q(27,128)*P0*4/D3 < DELTA
    assert 2*LAM*P0*4/D19 < DELTA < kg.REST
    for d,e,tol in ((D3,E3,kg.ZEIT),(D19,E19,kg.MASSE)):
        assert d/LAM+e < tol and LAM*e < d/2


def sekante(n):
    C, P, sp, target = daten(n)
    T = n-1
    assert all({3,19} <= P[j] for j in C)
    assert C <= target
    assert all(sp[target][j]==1 for j in C)
    assert len(sp)*(len(sp)+1)//2 == {25:102378,26:119316}[n]
    # Eine einzige Zeitspalte für W mal die Änderung der mittleren Endzeit.
    # Die von I1.9 bereits eingeschlossenen Gewichtsspalten beziehen sich auf
    # die exakten Referenzuhren. Wir ergänzen w19 und S Δt3.
    A, rows, old, t, _, _, _, cols, _, _ = grund(n,0,[target])
    assert t == old and rows == [i for i in range(T) if i not in O]
    E = spalten(n,ordnung(n))
    for ij,v in FEST.items():
        E[ij] += v
    assert all(E.get((i,T),0)==sp[target][i] for i in rows)
    assert sp[target][17]==sp[target][20]
    assert all(E.get((20,j),0)-E.get((17,j),0)==(EPS if j==18 else 0)
               for j in range(n))
    assert all(E.get((i,19),0)==0 for i in (17,20))
    assert all(i not in O or j in O for (i,j),c in E.items() if c)
    assert 19 in cols and all(abs(c) <= 500 for c in E.values())
    # Δt_j = rho_j Δt3 + sigma_j F19 für die inneren Zeiten ausser 7.
    # Die Mittelpunkte liegen im Radius 10^-12 aus I1.9, Referenzzweig.
    rho = {i:I(0) for i in (0,1,2,7,*Z)}
    rho[3] = I(1)
    sigma = {i:I(0) for i in rho}
    b = {i:nah(t[i],RADIUS) for i in t}
    for j in (4,5,6,11,12,13,14,16,19,18,21,*sorted(C)):
        m = {i:v*(b[j]-b[i]) for (i,k),v in E.items() if k==j and v}
        assert set(m) <= set(rho) and 7 not in m
        G = sum(m.values())
        assert G.l*G.h>0
        rho[j] = fix(sum(c*rho[i] for i,c in m.items())/G)
        sigma[j] = fix((sum(c*sigma[i] for i,c in m.items())+Q(j==19,2))/G)
    assert set(rho)==set(rows) and norm(rho[18])==0
    w = {i:altbox(n)[1].get(i,I(0,1)) for i in cols}
    w.update({i:I(0) for i in Z})
    w.update({i:I(Q(1,8)) for i in (1,2,3)})
    w.update({7:I(GEW7),T:I(W)})
    assert 2*RADIUS*max(sum(abs(v) for (h,k),v in E.items() if k==j)
                        for j in cols) < Q('1e-9')

    def zeitanteil(i,f):
        # Zeile 20 ist (20 minus 17) / epsilon. Nur die Uhr 18 trägt bei.
        if i==20:
            return w[18]*f[18]
        return sum((int(h==i)-int(j==i))*c*w[j]*(f.get(j,I(0))-f[h])
                   for (h,j),c in E.items() if c and (h==i or j==i))

    for i,row in zip(rows,A,strict=True):
        cy = (E.get((i,19),0)*(t[19]-t[i]) if i!=19
              else -sum(c*(t[19]-t[h]) for (h,j),c in E.items() if j==19))
        assert len(row)==len(cols)-1+len(O)+2
        row.extend((fix(cy),fix(zeitanteil(i,rho)/S-int(i==3))))
        # Δw_j Δt bei den freien Gewichten, ausser Δt7, das schon mit
        # dem neuen Gewicht in der Spalte für S Δt7 enthalten ist.
        for j in [*range(len(cols)-1),-2]:
            row[j]=nah(row[j],Q('1e-9'))
        assert 1+norm(zeitanteil(i,sigma)) < 31

    assert all(len(row)==len(rows)==n-4 for row in A)
    # Gewichtete Zeilensummennorm mit rationaler Vorbedingung.
    V = [[Q(round(x*DEN),DEN) for x in l] for l in inverse(
         [[mid(v) for v in row] for row in A])]
    assert max(sum(map(abs,l)) for l in V) < 25_000_000
    H = [[norm(fix(int(i==j)-x)) for j,x in enumerate(l)]
         for i,l in enumerate(mm(V,A))]
    u = [1+2*sum(l) for l in H]
    assert min(u)>=1 and max(u)<23
    q = max(sum(a*b for a,b in zip(l,u,strict=True))/s for l,s in zip(H,u,strict=True))
    assert q < Q(1,2)
    print('N'+str(n), '| Dimension',len(A),'| Norm <',q*1000//1+1,'/ 1000')
    # Auch eine stationäre Lösung im Übergang müsste im inneren Bereich liegen.
    z = 23*2*25_000_000*31*DELTA
    assert z < Q('3.57e-19')
    assert LAM*(z/S+E3) < D3/2 and LAM*(z+E19) < D19/2


if __name__=='__main__':
    auslesen()
    for n in (25,26):
        if '--paare' in sys.argv:
            for fl in range(4):
                print(kg.rechnen((n,fl)))
        sekante(n)
    print('PASS | Kalibrierter Zeiger. Übergangsbereich bei beiden Stämmen ausgeschlossen.')
