# SPDX-License-Identifier: Apache-2.0
"""I1.16 · Lokale Rechnung an 7 und den Ausgängen. Der Vergleich folgt separat."""
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne Optimierung starten.')

S=2**21
H=Q(1,2**20)
EPS=Q(1,10**11)
W7=Q(786361718748578919257229775609,2*10**32)
TAU={15:Q(196609,65536),17:Q(39,8),22:Q(3103509814784168160466873,604462909807314587353088)}
ELTERN={0:(),1:(0,),2:(1,),3:(2,),4:(3,),5:(3,),6:(3,),11:(4,5),
        12:(6,11),13:(4,5,6),14:(12,13),15:(2,),16:(15,),17:(0,),
        18:(16,17,20),19:(16,),20:(0,),22:(1,17,20),7:(14,18,19,22)}
VOR=frozenset(ELTERN)-{7}
EXTRA={(15,16):-EPS,(16,18):-EPS,(17,18):-EPS,(18,7):-EPS,(22,7):Q(-89,8)}

def vor(j):
    return frozenset(ELTERN[j]).union(*(vor(i) for i in ELTERN[j]))

P={j:vor(j) for j in ELTERN}
C={(i,j):(1,-9,16,-8,0)[min(4,sum(i in P[k] for k in P[j]))]+EXTRA.get((i,j),Q())
   for j in ELTERN for i in P[j]}
assert P[7]==VOR

def gerade(x,y,a,b):
    """Funktion u − w v durch (x,a), (y,b)."""
    w=(a-b)/(y-x)
    return a+w*x,w

def wert(p,v):
    u,w=p
    return u-w*v

def doppelt(t,R,L,r):
    """Die beiden affinen Reste 15 und 11 bei zwei Kindern."""
    f=t[4]
    def z(i):
        return R[i]+C.get((i,7),0)*(W7*(f-t[i])+L)
    def q(i):
        return -R[4]+r*(f-t[i])
    def Y(i):
        return (z(6)-R[4])/8+H*(f-t[i])
    c=gerade(t[14],t[18],-z(14),-z(18))
    def p0(i):
        return (-z(i)-wert(c,t[i])+9*q(i)+8*Y(i))/(Q(20225,256) if i==22 else 1)
    p=gerade(t[19],t[22],p0(19),p0(22))
    def a0(i):
        return -z(i)+9*wert(p,t[i])-16*q(i)
    a=gerade(t[16],t[17],a0(16),a0(17))
    return z(15)+16*wert(p,t[15])-8*q(15), z(11)+wert(a,t[11])+Y(11)

def sieben(t,w,n=None):
    """Vor der Setzung von 7. Ohne festes Muster n wird es aus dem Vorbereich erkannt."""
    assert t.keys()==w.keys()==VOR
    assert t[4]==t[5]==t[6]
    R={i:-2*S*(t[i]-TAU[i]) if i in TAU else Q() for i in (4,6,11,12,13,14,15,16,17,18,19,22)}
    for (i,j),c in C.items():
        if not c or j==7:continue
        v=c*w[j]*(t[j]-t[i])
        if i in R:R[i]+=v
        if j in R:R[j]-=v
    if n is None:
        assert R[4]
        n=25 if R[4]>0 else 26
    assert n in (25,26)
    f=t[4]
    if n==25:
        L=(R[6]-R[4])/8
        det=None
    else:
        h,k=doppelt(t,R,0,0)
        a,c=doppelt(t,R,1,0)
        b,d=doppelt(t,R,0,1)
        a,b,c,d=a-h,b-h,c-k,d-k
        det=a*d-b*c
        assert det<0
        L=(b*k-d*h)/det
        r=(c*h-a*k)/det
        assert doppelt(t,R,L,r)==(0,0)
    v=f+L/W7
    assert v>max(t.values())
    def z(i):
        return R[i]+C[i,7]*W7*(v-t[i])
    def ende(i):
        return (z(6)-R[4])/8+H*(f-t[i]) if n==26 else Q()
    A11=-z(11)-ende(11)
    B=gerade(t[12],t[13],-z(12),-z(13)-ende(13))
    D=gerade(t[14],t[18],-z(14),-z(18))
    soll=W7*sum(C[i,7]*(v-t[i]) for i in P[7])+S*(v-7)
    return n,v,det,(t[11],A11,B,D,soll)

def ausgaenge(v,meldung,zusatz=0):
    """Drei lokale Festlegungen. Der Zusatz dient nur dem Eingriffstest."""
    a,A11,B,D,soll=meldung
    A7=-(8*(soll+zusatz)+23*wert(B,v)+16*wert(D,v))/29
    A=gerade(a,v,A11,A7)
    acht=tuple(-u/8 for u in A)
    neun=tuple((16*x-b)/8 for x,b in zip(acht,B,strict=True))
    zehn=tuple((-9*x+16*y-c)/8 for x,y,c in zip(acht,neun,D,strict=True))
    offen=soll+zusatz
    zuletzt=v
    felder={}
    for j,k,p in ((8,1,acht),(9,-9,neun),(10,16,zehn)):
        X,w=p
        assert 0<w<1 and X>w*zuletzt
        zuletzt=X/w
        felder[j]=(zuletzt,w)
        offen-=k*wert(p,v)
    assert offen==0
    return felder

def matrix(t):
    """Zwei Zeilen nach L und r abgeleitet. Auch für rationale Intervalle."""
    f=t[4]
    def z(i):
        return (t[14]-t[i])/(t[14]-t[18])
    u19=-8-EPS*z(19)
    u22=(Q(25,8)-EPS*z(22))/Q(20225,256)
    v19=9*(f-t[19])
    v22=9*(f-t[22])/Q(20225,256)
    def p(i,x,y):
        return x+(y-x)*(t[i]-t[19])/(t[22]-t[19])
    a=16*p(15,u19,u22)-8
    b=16*p(15,v19,v22)-8*(f-t[15])
    c=9*p(11,u19,u22)-1
    d=9*p(11,v19,v22)-16*(f-t[11])
    return a*d-b*c

def bereiche():
    from monoton import I,uhren
    from auswahl import regel,quellen
    for s in (-1,1):
        e,g,f,fix=regel(s)
        assert C=={ij:v for ij,v in g.items() if ij[1] in ELTERN}
        assert fix[7]==W7 and fix[e]==H
        assert all(g.get((i,j),0)==g.get((i,23),0) for i in ELTERN for j in range(23,e))
        # Pro Zeile die Koeffizienten zu 8,9,10,21, einem Kind und dem mittleren Ende.
        sp={4:(0,0,0,0,1,-9 if s<0 else 0),6:(0,0,0,0,1,-9 if s<0 else -8),
            7:(1,-9,16,0,0,0),11:(-8,0,0,0,0,int(s>0)),12:(16,-8,0,0,0,0),
            13:(16,-8,0,0,0,int(s>0)),14:(-9,16,-8,0,0,0),18:(-9,16,-8,0,0,0)}
        if s>0:
            sp.update({15:(0,0,0,16,-8,0),16:(-8,0,0,-9,16,0),17:(-8,0,0,-9,16,0),
                       19:(-9,16,-8,1,-9,-8),22:(-9,16,-8,Q(20225,256),-9,-8)})
        assert all(row==tuple(g.get((i,j),0) for j in (8,9,10,21,23,e)) for i,row in sp.items())
        # Die Hülle deckt alle D-Modi und beide geschlossenen Parametergrenzen ab.
        p=quellen(I('-1.5e-9','1.5e-9'),I(1901,2050)/10**6)
        t,_=uhren(s,g,f,I(-5,-2),p)
        assert (t[12]-t[13]).l>Q('.11') and (t[14]-t[18]).l>Q('1.3')
        assert (t[17]-t[16]).l>Q('.87') and (t[22]-t[19]).l>Q('.13')
        assert (t[14]-t[11]).l>Q('1.6')
        G=sum(k*(t[23]-t[i]) for (i,j),k in g.items() if j==23 and k)
        assert G.l>19 and t[23].h<30
        if s>0:
            det=matrix(t)
            assert -27240<det.l<det.h<-27217
            print('PASS | N26 Determinante',det.ints(1),'| beide Spaltenmuster und alle Nenner getrennt.')

def rest(t,w,soll,c,f,e):
    """Gegenprüfung über die vollständige Ordnung mit zwei Enden."""
    assert all(t[i]<t[j] for i,j in c)
    assert all(w[i]==0 if i in (15,17,20,22) else 0<w[i]<1 for i in w)
    J={i:-soll.get(i,0) for i in range(e) if i not in (8,9,10)}
    F={i:Q(19) for i in f}
    for (i,j),k in c.items():
        if not k:continue
        g=k*w[j]*(t[j]-t[i])
        if i in J:J[i]+=g
        if j in J:J[j]-=g
        if j in F:F[j]+=k*(t[j]-t[i])**2
    assert len(J)+len(F)==2*e-15
    return J,F

def protokoll(t,w,soll,c,J):
    """Aussenprüfung aller Ideale und legalen Einzelschritte an einem Kontrollpunkt."""
    past={i:{a for a,b in c if b==i} for i in t}
    start={i:soll.get(i,0)+sum(c[k,i]*w[i]*(t[i]-t[k]) for k in past[i]) for i in (6,7)}
    beitrag={(i,j):v*w[j]*(t[j]-t[i]) for (i,j),v in c.items() if i in start}
    offen={frozenset():{}}
    for j in sorted(t,key=lambda i:(len(past[i]),i)):
        for U,d in list(offen.items()):
            if past[j]<=U:
                neu={i:x-beitrag.get((i,j),0) for i,x in d.items()}
                if j in start:neu[j]=start[j]
                offen[U|{j}]=neu
    schritte=0
    for U,d in offen.items():
        for j in set(t)-U:
            if past[j]<=U:
                schritte+=1
                neu=offen[U|{j}]
                for i,x in d.items():
                    assert neu[i]==x-beitrag.get((i,j),0)
                if j in start:assert neu[j]==start[j]
    assert all(offen[frozenset(t)][i]==-J[i] for i in start)
    return len(offen),schritte

def pruefe():
    from positiv import kandidaten
    from auswahl import regel,quellen
    werte={25:[],26:[]}
    testpunkte=zeilen=ideale=schritte=0
    for m,s,d,a,W,start,t0,w0,k in kandidaten():
        # Nur die beiden Wörterbücher der 18 Vorgänger werden weitergegeben.
        t={i:t0[i] for i in VOR}
        w={i:w0[i] for i in VOR}
        n,v,det,meldung=sieben(t,w)
        aus=ausgaenge(v,meldung)
        if det is not None:assert det==matrix(t)
        # Erst nach der Berechnung kommen die verborgenen Daten hinzu.
        e,g,f,fix=regel(s)
        assert n==e+1 and len(VOR)==18
        assert sieben(t,w,e+1)==(n,v,det,meldung)
        c={**g,**{(i,n):b for (i,j),b in g.items() if j==e}}
        delta=Q(999,1000)*(t0[e]-t0[23])
        t={**t0,7:v,e:t0[e]+delta,n:t0[e]-delta,**{i:u for i,(u,x) in aus.items()}}
        w={**w0,e:H/2,n:H/2,**{i:x for i,(u,x) in aus.items()}}
        soll={**dict(enumerate(start)),**quellen(a,d/10**6),
              3:S*(t[3]-Q(19,6))-(W-2048),7:S*(v-7)}
        J,F=rest(t,w,soll,c,f,e)
        assert J[7]==0
        diff=(abs(v-t0[7]),max(abs(t[i]-t0[i]) for i in aus),max(abs(w[i]-w0[i]) for i in aus),
              max(map(abs,[*J.values(),*F.values()])),abs(J[20]-J[17])/EPS)
        werte[n].append(diff)
        zeilen+=len(J)+len(F)
        if d==1941 and a==0 and W==2049:
            anz,wechsel=protokoll(t,w,soll,c,J)
            print(m,n,'| Ideale',anz,'| Einzelschritte',wechsel)
            assert (anz,wechsel)==((506,1563) if n==25 else (518,1591))
            ideale+=anz
            schritte+=wechsel
            testpunkte+=1
        # Gleiche Felder bis 7 und im Seitenzweig, veränderte gewünschte Last.
        xi=Q('1e-9')
        neu=ausgaenge(v,meldung,xi)
        t1={**t,**{i:u for i,(u,x) in neu.items()}}
        w1={**w,**{i:x for i,(u,x) in neu.items()}}
        J1,F1=rest(t1,w1,soll,c,f,e)
        assert F1==F and J1[7]-J[7]==xi
        assert {i for i in J if J1[i]!=J[i]}=={7,16,17,20}
        for i in (16,17,20):
            assert J1[i]-J[i]==-8*xi*(t[i]-t[11])/(29*(v-t[11]))
    assert (testpunkte,zeilen,ideale,schritte)==(6,7344,3072,9462)
    print('PASS | 3072 Ideale und 9462 legale Schritte an sechs Kontrollpunkten.')
    print('Obere Schranken in Einheiten 1e-110, 1e-85, 1e-92, 1e-92, 1e-101')
    print('N | Uhr 7 | Uhren 8–10 | Gewichte 8–10 | Rest | normierte Differenz')
    for n,L in werte.items():
        assert len(L)==108
        maximum=list(map(max,zip(*L)))
        skalen=(110,85,92,92,101)
        grenzen=(312,225,396,809,539)
        assert all(x*10**k<b for x,k,b in zip(maximum,skalen,grenzen,strict=True))
        print(n,*(-(-x*10**k//1) for x,k in zip(maximum,skalen,strict=True)),sep=' | ')
    print('PASS | 216 Vorwärtsläufe, 7344 Gleichungen, 216 Eingriffe bei 7.')

if __name__=='__main__':
    sys.path.insert(0,str(Path(__file__).resolve().parent/'ref'))
    bereiche()
    pruefe()
