# SPDX-License-Identifier: Apache-2.0
"""I1.18 · Originale Paarregel, erst M und z, danach die beiden Kontraste.

Der reduzierte Aufbau folgt der Elimination von I1.15 in ref/ref/ref/auswahl.py.
Weder versuch noch berechne der Referenz werden aufgerufen.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne Optimierung starten.')
REF = Path(__file__).resolve().parent/'ref'/'ref'/'ref'
sys.path.insert(0,str(REF))
from auswahl import S,K,TAU,AUS,regel,quellen,dez,gauss

G = frozenset({4,5,6})
M = 'M'

def uhren(z,s,p,graph,zeitorte):
    t = {0:D(0),1:D(1),2:dez(2+Q(32,S)),3:z,**{j:dez(TAU[j]+p[j]/K) for j in TAU}}
    for j in zeitorte:
        sp = [(i,v) for (i,k),v in graph.items() if k==j]
        a = sum(v for i,v in sp)
        b = sum(v*t[i] for i,v in sp)
        c = 19+sum(v*t[i]*t[i] for i,v in sp)
        sig = s if j==21 else 1 if j==11 or j>=23 else -1
        t[j] = (b+sig*(b*b-a*c).sqrt())/a if a else c/(2*b)
    assert t[4]==t[5]==t[6]
    return t

def reduziert(start,s,d,a,W,z):
    """Für gegebenes z nur eine Summenspalte und eine Summenzeile."""
    e,graph,zeitorte,fix = regel(s)
    c = {ij:dez(v) for ij,v in graph.items() if v}
    p = quellen(a,d)
    t = uhren(z,s,p,c,zeitorte)
    w = {j:dez(q) for j,q in fix.items()}
    frei = [j for j in range(e) if j not in w and j not in G]
    zeilen = [M]+[i for i in range(e) if i not in G and i not in (7,*AUS)]
    spalten = [M,*frei,*(e+j for j in AUS),7,e]
    assert G.isdisjoint(zeilen) and G.isdisjoint(spalten) and G.isdisjoint(w)
    assert len(spalten)==len(zeilen)==e-6
    rhs = {**{i:dez(v) for i,v in enumerate(start)},**{j:dez(v) for j,v in p.items()},
           3:S*(z-dez(Q(19,6)))-(dez(W)-2048)}
    A = {i:dict.fromkeys(spalten+[-1],D(0)) for i in zeilen}
    for i in zeilen:
        A[i][-1] = rhs.get(i,D(0))
    for (i,j),v in c.items():
        if j in G:
            # Einmal je Vorgänger. Alle drei Spalten haben denselben Faktor.
            if j==4:
                assert i in range(4) and c[i,5]==v==c[i,6]
                coef = v*(t[j]-t[i])
                A[i][M] += coef
                A[M][M] -= coef
            continue
        # Die ausgehenden Terme aller drei Rollen tragen zur Summe bei.
        h = M if i in G else i
        if h not in A:
            continue
        for k in ((h,j) if j in A else (h,)):
            b = v if k==h else -v
            if j in (7,e):
                A[k][j] += b*w[j]
                A[k][-1] += b*w[j]*t[i]
            elif j in w:
                A[k][-1] -= b*w[j]*(t[j]-t[i])
            elif j in AUS:
                A[k][e+j] += b
                A[k][j] -= b*t[i]
            else:
                A[k][j] += b*(t[j]-t[i])
    # Normierte Quellendifferenz nach I1.15. Keine der drei Rollen ist Ziel.
    A[20] = dict.fromkeys(spalten+[-1],D(0))
    A[20][18] = t[18]-t[17]
    A[20][-1] = dez(d)
    for (i,j),v in c.items():
        if i!=20:
            continue
        assert j not in G
        if j in w:
            A[20][-1] += dez(d/K)*v*w[j]
        else:
            A[20][j] -= dez(d/K)*v
    assert all(list(r)==spalten+[-1] for r in A.values())
    sol = dict(zip(spalten,gauss([list(A[i].values()) for i in zeilen]),strict=True))
    w.update({i:sol[i] for i in frei})
    t[7],t[e] = sol[7],sol[e]
    rest = sum(v*(sol[e+j]-w[j]*t[7]) for (i,j),v in c.items() if i==7)
    rest -= w[7]*sum(v*(t[7]-t[i]) for (i,j),v in c.items() if j==7)
    return rest-S*(t[7]-7),t,w,sol

def vorab(start,s,Dquelle,a,W):
    """Kandidatensuche im projizierten System, Ergebnis ohne Einzelgewichte."""
    if len(start)!=3 or not all(type(x) in (int,Q) for x in (*start,Dquelle,a,W)):
        raise ValueError('Rationale Anfangsdaten erforderlich.')
    d,a,W = Q(Dquelle)/10**6,Q(a),Q(W)
    with localcontext() as ctx:
        ctx.prec = 120
        links,rechts = (dez(Q(19,6)+Q(k,S)) for k in (-32,34))
        alt,z = links,rechts
        r0 = reduziert(start,s,d,a,W,alt)[0]
        r = reduziert(start,s,d,a,W,z)[0]
        assert r0<0<r
        for k in range(1,17):
            alt,z = z,z-r*(z-alt)/(r-r0)
            assert links<z<rechts
            r0 = r
            r,t,w,loesung = reduziert(start,s,d,a,W,z)
            if abs(r)<D('1e-85'):
                e = max(t)
                t,w = {i:Q(v) for i,v in t.items()},{i:Q(v) for i,v in w.items()}
                for j in AUS:
                    t[j] = Q(loesung[e+j])/w[j]
                assert set(w)==set(t)-G
                return t,w,Q(loesung[M]),k
    raise ArithmeticError('Unzureichende Konvergenz.')

def aufteilung(s,t,w,masse):
    """Erst nach dem projizierten Lauf. Die Rückrechnung ist rational."""
    assert G.isdisjoint(w)
    e,c,_,_ = regel(s)
    f = t[4]
    B = 16-9*t[2]+t[3]
    assert B>Q('1.1665')
    A = {i:sum(v*w[k]*(t[k]-f) for (j,k),v in c.items() if j==i) for i in G}
    assert A[4]==A[5]
    # Direkte Differenz der Anschlusszeilen. Fehlende Kanten tragen null bei.
    diff = {j:c.get((6,j),0)-c.get((4,j),0) for j in range(e+1)}
    kurz = {7:-8,11:-1,12:10,14:24}
    if s==1:
        kurz[e] = -8
    assert {j:v for j,v in diff.items() if v}==kurz
    delta = sum(b*w[j]*(t[j]-f) for j,b in kurz.items())/B
    assert B*delta==A[6]-A[4]
    x,y = (masse+delta)/3,(masse-2*delta)/3
    assert x-y==delta and 2*x+y==masse
    assert A[4]+B*x==A[5]+B*x==A[6]+B*y
    return delta,x,y

def rund(v,fehler):
    def text(x):
        n = int(abs(x)*10**12+Q(1,2))
        return ('-' if x<0 else '')+f'{n//10**12}.{n%10**12:012d}'
    assert text(v-fehler)==text(v)==text(v+fehler)
    return text(v)

def pruefe():
    from punktbeweis import zertifiziere, RADIUS
    sys.path.insert(0,str(REF.joinpath(*(['ref']*12))))
    from schalter import schalte, GRENZEN
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    from start18 import erzeuge
    # Alle Direktvorgaben in einem ersten Durchgang ohne Rückgriff auf die Projektion.
    vorbereitet={(m,s,d):erzeuge(m,d,s) for m,s in product('LBU',(-1,1))
                 for d in (Q(1941),GRENZEN[m][0],sum(GRENZEN[m])/2,GRENZEN[m][1])}
    assert len(vorbereitet)==24
    abstand={}
    n = schritte = zeilen = 0
    rest = qmax = fehler = Q()
    for m,s in product('LBU',(-1,1)):
        lo,hi = GRENZEN[m]
        e,c,f,fix = regel(s)
        for d,a,W in product((Q(1941),lo,(lo+hi)/2,hi),
                             (Q(),Q('-1.5e-9'),Q('1.5e-9')),
                             (Q(2049),Q('2048.99'),Q('2049.01'))):
            start = schalte(m,d,s,0)[:3]
            t,w,masse,k = vorab(start,s,d,a,W)
            delta,x,y = aufteilung(s,t,w,masse)
            w = {**w,4:x,5:x,6:y}
            p = quellen(a,d/10**6)
            assert t[0]==0 and t[1]==1 and t[2]==2+Q(32,S)
            assert all(t[i]==TAU[i]+p[i]/K for i in TAU)
            assert -5<S*(t[3]-Q(19,6)-RADIUS)<S*(t[3]-Q(19,6)+RADIUS)<-2
            for j in f:
                sig = s if j==21 else 1 if j==11 or j>=23 else -1
                sp = [(i,b) for (i,h),b in c.items() if j==h]
                assert sig*sum(b*(t[j]-t[i]) for i,b in sp)>2*RADIUS*sum(abs(b) for i,b in sp)
            soll = {**dict(enumerate(start)),**p,3:S*(t[3]-Q(19,6))-(W-2048),7:S*(t[7]-7)}
            r,_,_,q,beta = zertifiziere(t,w,soll,c,f,fix)
            err = beta/(1-q)
            rest,qmax,fehler = max(rest,r),max(qmax,q),max(fehler,err)
            ziel=vorbereitet[m,s,d]
            assert ziel.z>t[3]+err
            abstand.setdefault((m,d,a,W),{})[s]=abs(delta-ziel.delta)-2*err
            n += 1
            schritte = max(schritte,k)
            zeilen += len(f)+e-len(AUS)
            if d==1941 and not a and W==2049:
                print(f'{m}{e+1} |',*(rund(v,u*err) for v,u in
                      ((delta,2),(masse,3),(x,1),(y,1),(t[3],1))),flush=True)
    assert n==216 and zeilen==7344
    assert schritte<=7 and rest<Q('9.06e-89')
    assert qmax<Q('9.18e-24') and fehler<Q('7.83e-65')
    assert len(abstand)==108 and all(set(v)=={-1,1} for v in abstand.values())
    assert min(max(v.values()) for v in abstand.values())>Q('.00250')
    print('PASS | 108 Zweigpaare, Direktvorgabe in mindestens einem Zweig um mehr als 0.00250 verfehlt.')
    print('PASS | 216 Projektionen | 18/19 Unbekannte | höchstens 7 Sekantenschritte.')
    print('PASS | 7344 Originalgleichungen | Rest < 9.06e-89 | q < 9.18e-24 | Abstand < 7.83e-65.')

if __name__=='__main__':
    pruefe()
