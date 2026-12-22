# SPDX-License-Identifier: Apache-2.0
"""Zwei Auslesen auf einem Schnitt der offenen Variante A. Exakte rationale Tests."""
from pathlib import Path
from fractions import Fraction as Q
import sys
if not __debug__:
    raise SystemExit('Ohne -O starten.')
sys.path.insert(0,str(Path(__file__).resolve().parent/'ref'/'ref'/'ref'/'ref'))
from einzel import (S, N, RHO, OFFEN, HALB, INFO, Poly, sym, sub, lo, hi, schalte,
                    referenz, daten, ideal, direkt, fixpunkt, gleiche_zeiten, spalten, Z)
from wachstum import T16,T19,TAU,BASIS
from entscheidung import FEST
from starre import alt
from intervalle import I

D=frozenset((0,1,2,3,15,16,19))
def zwischen(v,a,b):
    assert Q(a)<v.l<=v.h<Q(b),(v,a,b)
def klein(v,tol='1e-22'):
    assert -Q(tol)<v.l<=0<=v.h<Q(tol),v
def zeile(c,j):
    return {i:a for (i,k),a in c.items() if k==j}
def faktor(c,j,t,g):
    return sum(a*(t[j]-t[i])*(g(t[j])-g(t[i])) for i,a in zeile(c,j).items())
def quadrat(x):
    return x*x
def konst(x):
    return 1
def linear(x):
    return x
def stamm(n):
    E=alt(n)
    c=spalten(n,E)
    for ij,b in FEST.items():
        c[ij]+=b
    assert all(j not in D or i in D for i,j in E)
    assert {i for i,j in E if j==3}=={0,1,2}
    assert {i for i,j in E if j==19}=={0,1,2,15,16}
    assert all((i,j) not in E for i,j in [(3,19),(19,3)])
    assert sum(zeile(c,n-1).values())==(-27 if n==25 else -4)
    return c
C=stamm(26)
assert all(zeile(stamm(25),j)==zeile(C,j) for j in D)
assert S==2**21 and TAU[15]==Q(196609,65536)
assert (BASIS[0],BASIS[1],BASIS[2])==(0,1,2+Q(32,S))

def uhren():
    t={i:I(BASIS[i]) for i in (0,1,2,15)}
    for j,v,r in ((16,T16,Q('1e-55')),(19,T19,Q('1e-52'))):
        row=zeile(C,j)
        assert set(row)==set(t)
        # Ab der letzten Vorgängeruhr ist F streng fallend.
        z=t[max(t)]
        assert sum(row.values())<=0 and sum(a*(z-t[i]) for i,a in row.items()).h<Q('-.99')
        def F(x):
            return 19+sum(a*quadrat(x-t[i]) for i,a in row.items())
        assert v-r>z.h and F(v-r).l>0 and F(v+r).h<0
        t[j]=I(v-r,v+r)
        klein(faktor(C,j,t,linear)+19,'1e-47')
    return t
T=uhren()
B16,B19=[faktor(C,j,T,quadrat) for j in (16,19)]
gamma=-B16/19
beta=B19-B16
tau=Q(19,6)
def g(t):
    return (t-tau)*(t+tau-gamma)
zwischen(B16,'-.996674','-.996673')
zwischen(B19,'-39.007901','-39.007900')
zwischen(beta,'-38.011228','-38.011227')
zwischen(gamma,'.0524564','.0524566')
klein(faktor(C,16,T,g),'1e-47')
klein(faktor(C,19,T,g)-beta,'1e-47')
print('×10^12 | t16, t19, B16, B19, gamma, beta')
print(*(v.ints(10**12) for v in (T[16],T[19],B16,B19,gamma,beta)))
# Zielsicherheit bei Intervallen der rekonstruierten Daten, exakte Eingangsdaten.
assert Q('2e-16')/S<Q('1e-22') and Q('3.8e-16')/(-beta.h)<Q('1e-17')
# Gleiche Eingaben und exakte Stationarität. Intervall enthält die Referenz mit Reserve.
X=I('3.16666','3.16667')
def norm(v):
    return max(abs(v.l),abs(v.h))
dg=2*X-gamma
j3=S*(X-tau)-I('.99','1.01')
Hprime=dg*j3+S*g(X)+sum(c*(g(X)-g(T[i])+(X-T[i])*dg) for i,c in zeile(C,3).items())/8
assert norm(Hprime)<400
assert (Q('3.8e-16')+400*Q('2e-16')/S)/(-beta.h)<Q('1e-17')
print('×10^3 | Ableitung H auf [3.16666,3.16667]',Hprime.ints(10**3))
def pruefe_frei(n):
    c=stamm(n)
    P={i:set() for i in range(n)}
    for i,j in c:P[j].add(i)
    # Absichtlich keine stationären Felder. Test der algebraischen Identität für alle Ideale.
    t=[2*len(P[i])+Q(i+1,37) for i in range(n)]
    w=[Q((11*i+3)%29+1,31) for i in range(n)]
    f={(i,j):v*w[j]*(t[j]-t[i]) for (i,j),v in c.items()}
    ideals=[frozenset()]
    for j in sorted(P,key=lambda k:t[k]):
        ideals += [A|{j} for A in ideals if P[j]<=A]
    assert D in ideals and len(set(ideals))==len(ideals)
    for reader in (konst,linear,quadrat):
        J=[Q() for k in range(n)]
        for (i,j),v in f.items():
            J[i]+=v
            J[j]-=v
        b=[reader(t[k])*J[k]+w[k]*faktor(c,k,t,reader) for k in range(n)]
        a=[(i,j,reader(t[i])*v) for (i,j),v in f.items()]
        for U in ideals:
            assert sum(v for i,j,v in a if i in U and j not in U)==sum(b[k] for k in U)
    print('N',n,'| freie Kontrollfelder, alle Ideale',len(ideals),'je 3 Auslesen')
    # Identische doppelte Spalten, gleicher Mittelwert. Vergleich nur des End-Staubterms.
    j=n-1
    u=Q(1,128)
    def L(x):
        return -HALB/2*(19+sum(v*quadrat(x-t[i]) for i,v in zeile(c,j).items()))
    assert L(t[j]+u)+L(t[j]-u)-2*L(t[j])==-HALB*u*u*sum(zeile(c,j).values())
    print('D1 | Änderung des End-Staubterms bei u=1/128',-HALB*u*u*sum(zeile(c,j).values()))

for n in (25,26):
    pruefe_frei(n)

def vergleich():
    H,z,G,x,b,frei=referenz()
    m,d,a,s,W=INFO
    assert (m,d,a,s,W)==('L',1941,0,1,2049) and len(x)==35 and 3 in frei
    J0,J1,J2=schalte(m,d,s,0)[:3]
    def H3(v):
        return g(v)*(S*(v-Q(19,6))-(W-2048))+faktor(C,3,{**T,3:v},g)/8
    def auslese(G,c,t,w):
        assert all(j not in D or i in D for i,j in G)
        assert all(zeile(c,k)==zeile(C,k) for k in D)
        for i in (0,1,2,3):
            klein(w[i]-Q(1,8))
        klein(w[15])
        for i in T:klein(t[i]-T[i])
        # Nur über die äusseren Relationen, ohne Einsetzen irgendeiner J-Zeile.
        q=I(0)
        k=I(0)
        for (i,j),u in c.items():
            if i not in D or j in D:continue
            f=u*(t[j]-w[j]*t[i] if j in OFFEN else w[j]*(t[j]-t[i]))
            q+=f
            k+=g(t[i])*f
        u=Q(19,6)+(q-(J0+J1+J2)+(W-2048))/S
        klein(u-t[3])
        basis=sum(g(T[i])*v+faktor(C,i,T,g)*Q(1,8) for i,v in enumerate([J0,J1,J2]))
        y=(k-basis-H3(u))/beta
        klein(y-w[19])
        return q,k
    # I1.6 und I1.9. Bei gleicher exakter Uhr 3 ist Q identisch.
    assert direkt(G,z[:N],z[N:])[0]==H
    vor=[I(v-RHO,v+RHO) for v in b]
    q0,k0=auslese(G,C,vor[:N],vor[N:])
    _,p,_,_=daten(N)
    A,B=[ideal(v,p) for v in [(12,23,24),(14,23,24)]]
    E={(i,j) for i,j in G if j<25}|{(i,25) for i in A}|{(i,26) for i in B}
    t=z[:N]+[sym(35)]
    w=z[N:-1]+[Poly(HALB)]*2
    h,c=direkt(E,t,w)
    shift,r=fixpunkt(h+[z[3]-b[3]-RHO*sym(-1)],x+[b[25]])
    tn=[sub(v,shift) for v in t]
    wn=[sub(v,shift) for v in w]
    gleiche_zeiten(c,tn,b,r)
    assert all(wn[i]==Poly() for i in Z)
    assert min(min(lo(v,r),1-hi(v,r)) for i,v in enumerate(wn) if i not in Z)>Q('9.4e-8')
    den=[wn[i] if i in OFFEN else Poly(1) for i in range(27)]
    assert min(lo(tn[j]*den[i]-tn[i]*den[j],r) for i,j in E)>Q('2.4e-5')
    def box(v):
        return I(lo(v,r),hi(v,r)).raster(10**55)
    nach=list(map(box,tn+wn))
    q1,k1=auslese(E,c,nach[:27],nach[27:])
    dy=nach[27+19]-vor[N+19]
    zwischen(dy,'-4.057e-12','-4.055e-12')
    klein(q1-q0)
    klein(k1-k0-beta*dy)
    zwischen(k1-k0,'1.541e-10','1.543e-10')
    print('N26, V0 bei gleichem t3 | ×10^20 | Q, Differenz K, Differenz w19')
    print(*(v.ints(10**20) for v in (q0,k1-k0,dy)))
    print('PASS | direkte Schnittprobe und Rekonstruktion aus zwei Summen')
vergleich()

def toleranz():
    """Restfassung für die genauen Voraussetzungen von I1.9, kegel.md."""
    from starre import zeiten
    r=Q('7e-21')
    dt3=(Q('2e-16')+7*r)/S
    assert dt3<Q('1e-22')
    for n in (25,26):
        v=zeiten(n)[3]
        assert X.l<v.l-dt3<v.h+dt3<X.h
    d16,d19=Q('4e-21'),Q('8e-21')
    row=zeile(C,16)
    assert sum(row.values())<0
    assert (2*sum(a*(T[15]-T[i]) for i,a in row.items())).h<Q('-1.98')
    assert r/Q('1.98')<d16
    assert 0<(T[19]-T[16]).l<(T[19]-T[16]).h<1
    row=zeile(C,19)
    TT={**T,16:T[16]+I(-d16,d16)}
    assert sum(row.values())==0 and row[16]==1
    assert (2*sum(a*(T[19]-TT[i]) for i,a in row.items())).h<Q('-1.98')
    assert 2+d16<Q('2.1') and (r+Q('2.1')*d16)/Q('1.98')<d19
    assert T[19].h+d19<5 and T[16].h+d16<5
    assert all(sum(map(abs,zeile(C,j).values()))<=34 for j in (16,19))
    # g ist konvex, Maximum an den Rändern, Minimum im Scheitel.
    assert all(norm(g(y))<16 for y in (I(0),I(5),gamma/2))
    db=125*(34*(d16+d19)+d16)
    gesamt=Q('3e-16')+400*dt3+7*16*r+db
    assert gesamt/(-beta.h)<Q('1e-17')
    print('PASS | Restfassung. Obergrenze für Fehler w19 ×10^21 aufgerundet',-(-gesamt*10**21/(-beta.h)//1))
toleranz()
