# SPDX-License-Identifier: Apache-2.0
"""I1.18 · Belastungsprobe der direkten Übertragung und Schranke aus J0 bis J3."""
from pathlib import Path
from fractions import Fraction as Q
import sys
if not __debug__: raise SystemExit('Ohne Optimierung starten.')
R=Path(__file__).resolve().parent
sys.path[:0]=[str(R),str(R/'ref'),str(R/'ref'/'ref'/'ref')]
from wachstum18 import S,H,TAU,quellen,schalte,GRENZEN
from monoton import I,uhren,regel

def trennung():
    # Benutzt die in I1.17 für alle Parameter nachgerechneten Vorzeichen
    # und die bewiesenen Polynomfehler, ausschliesslich als Gegenprüfung.
    from symmetrie import feld,wert,FEHLER
    for m,d in [('L',Q('1945.184')),('B',Q('1908.65')),('U',GRENZEN['U'][1])]:
        l,u=GRENZEN[m]
        assert l<d<=u
        for s in (-1,1):
            p=feld(m,s)
            a=s*Q('1.5e-9')
            W=2049+s*Q('.01')
            def val(j):return wert(p['w'+str(j)],d,a,W,l,u)
            def kontrast(D):
                j=schalte(m,D,s,0)
                return (j[2]-j[3])/2
            assert abs(kontrast(u)-kontrast(l))/(u-l)<Q('0.000041')
            v=val(4)-val(6)-kontrast(d)
            if m=='U' and s>0: continue
            assert s*v-2*FEHLER>Q('.00250')
            print(m,s,'| Fehler am Trennpunkt x 1e9',I(v-2*FEHLER,v+2*FEHLER).ints(10**9))

L=(11,9,5,4)
def zeit(s):
    e,g,f,_=regel(s)
    P={i:{j for j,k in g if k==i} for i in range(e)}
    ideals=[set()]
    for i in sorted(range(e),key=lambda a:len(P[a])):
        ideals+=[V|{i} for V in ideals if P[i]<=V]
    assert len(ideals)==(452 if s==-1 else 488)
    p=quellen(I('-1.5e-9','1.5e-9'),I(1901,2050)/10**6)
    t,_=uhren(s,{k:v for k,v in g.items() if k[1]<e and v},f,I(-32,34),p)
    # Jeder alte Beitrag mit freiem Zielgewicht ist nichtpositiv.
    for j in range(4,e):
        if j in TAU: continue
        sp=[(i,l*g[i,j])for i,l in enumerate(L) if g.get((i,j))]
        if sp:
            assert sum(c*(t[j]-t[i]) for i,c in sp).h<0
    for V in ideals:
        col={i:l*(1,-9,16,-8,0)[min(4,sum(i in P[j] for j in V))] for i,l in enumerate(L) if i in V}
        assert sum(col.values())<=185
        v=sum((-c*t[i] for i,c in col.items()),I(0))
        assert v.h<195
        tmin=max([t[j].l for j in V if j in t]+[Q(0)])
        assert v.h+(sum(col.values())-185)*tmin<=0
        if 2 in V:
            assert sum(col.values())<=149 and v.h+(sum(col.values())-149)*tmin<=-27
    frueh=sum((L[i]-L[j])*g[i,j]*(t[j]-t[i])/8 for j in range(4) for i in P[j])
    # Reaktionsvorgaben sind affin in D, Stellwert W <= 2049.01.
    ziel=min(sum(x*y for x,y in zip(L[:3],schalte(m,D,s,0)[:3])) for m in GRENZEN for D in GRENZEN[m])
    k=ziel-L[3]*Q('1.01')-frueh.h
    print('N',e+1,'| Ideale',len(ideals),'| K mindestens',k*10**6//1,'x 1e-6')
    assert k>Q('6.9')
    assert Q('6.9')/H/185>39000 and (Q('6.9')/H+27)/149>48558
    assert H*185*250<Q('6.9')-4*Q('1.7')
if __name__=='__main__':
    for s in (-1,1):zeit(s)
    trennung()
    print('PASS | Zweigfehler > 0.00250. Bei Z=0 ist die mittlere Enduhr > 39000, mit 2 in jeder Endvergangenheit > 48558.')
