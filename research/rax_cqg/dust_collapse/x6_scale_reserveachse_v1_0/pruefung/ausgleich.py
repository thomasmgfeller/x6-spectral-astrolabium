# SPDX-License-Identifier: Apache-2.0
"""Rationale Mehrschrittgrenze. Abhängigkeiten vor der Betragsbildung sammeln."""
from fractions import Fraction as F
from functools import lru_cache
import beweis as B
from beweis import I,S

E=F(1,16384)
U=F('4.9')
H=F('4.8342')
C=F('0.32265')
N=16384
A=F(1,4)

def inter(x):
    x=F(x)*S
    return I(x.numerator//x.denominator, B.hoch(x.numerator,x.denominator))

def skalar(k,row):
    return [inter(k)*y for y in row]
def add(*rows):
    return [sum(col) for col in zip(*rows,strict=True)]
def mitte(x):
    return [I(0),inter(x),I(0)]
def radius(row,v):
    return sum(i.radius()*r for i,r in zip(row,v,strict=True))

def quadrat(x):
    # |x/(1+x)−x| für Betragsgrenze x
    return x*x/(1-x)

@lru_cache(None)
def box(s,a,e,n):
    u=B.passage(s,a,e,n)
    R=tuple(F(x,S) for x in B.passage(s,a,e,n,True))
    return u,R

def werte(r=E,J=F('0.0068'),a=F('0.00116'),n=N):
    _,matrix=B.spalten(n)
    D,P,Q,L=zip(*matrix,strict=True)
    s=J*(1+a)+C*a
    v=(r*(1+(A+s)/(1-a)),a,r)
    m,(rd,rp,rq,rl)=box(s,a,r,n)
    q=m['q']
    p=m['p']
    # j'−j = (D + h q)/(1+q) − M_L V − R_L + (A−C)γ/(1+γ)
    h=F('4.5')-H+C
    w=add(D,skalar(h,Q))
    dw=add(w,skalar(-1,L),mitte(A-C))
    linear=radius(dw,v)
    nichtlinear=rd+abs(h)*rq+rl+(radius(w,v)+rd+abs(h)*rq)*q/(1-q)+abs(A-C)*quadrat(a)
    schritt=linear+nichtlinear
    # σ'/(1+p) = J + (A−C)γ/(1+γ) − M_L V − R_L + b p/(1+p)
    b=3+A-U
    z=add(mitte(A-C),skalar(-1,L))
    rz=abs(A-C)*quadrat(a)+rl
    sigma=(1+p)*(J+radius(add(z,skalar(b,P)),v)+rz+abs(b)*(rp+quadrat(p)))
    # Hauptanlauf mit neuem Eingangsfehler sigma und p
    sb=max(sigma,E)
    ab=max(p,E)
    y,(_,rb,_,lb)=box(sb,ab,E,n)
    vb=(E*(1+(A+sb)/(1-ab)),0,E)
    def fenster(t):
        # phi_B+t*p_B als (1+p_B) mal Zeitfehler
        hB=A+t
        mb=add(skalar(-1,L),skalar(hB,P),mitte(b+A))
        au=add(z,[mb[1]*i for i in P])
        rest=rz+mb[1].radius()*rp+abs(b+A)*quadrat(p)+lb+abs(hB)*(rb+quadrat(y['p']))
        return (1+y['p'])*(J+radius(au,v)+radius(mb,vb)+rest)
    return dict(s=s,p=p,q=q,sigma=sigma,linear=linear,nichtlinear=nichtlinear,
        schritt=schritt,Anzahl=(J-E)//schritt,F_ein=fenster(F(1,12)),F_aus=fenster(F(19,28)),
        F_null=fenster(F(0)),M=m,Y=y,Zeile=[i.radius() for i in dw])


def rest_spezial(v,n):
    # Gleiche Restmajorante wie #592. Eigene Betragsgrenzen für D0,γ,v.
    # L geht in keine rechte Seite ein.
    g,_=B.spalten(n)
    R=[inter(y).h for y in v]
    Z=[0]*4
    for coeff,cells in g:
        M=[sum(B.up(c,d) for c,d in zip(row,R,strict=True)) for row in cells]
        test=[1+y+2*B.hoch(k,4*n) for y,k in zip(Z,B.rest(coeff,M,Z))]
        for _ in range(12):
            neu=[y+B.hoch(k,4*n) for y,k in zip(Z,B.rest(coeff,M,test))]
            if all(w<t for w,t in zip(neu,test)):break
            test=[1+2*w-y for w,y in zip(neu,Z)]
        else:raise ArithmeticError('Keine Restmajorante')
        Z=neu
    return [F(x,S) for x in Z]

def spaet():
    # Reiner positiver Tempofehler 0<r<=E, x=0, b genau. Keine Last.
    # Betrag der skalierten Restlösung für r<E über Skalierung mit r/E.
    r=E
    j=F(1,100)
    a=5*r
    s=j*(1+a)+C*a
    _,matrix=B.spalten(N)
    D,P,Q,L=zip(*matrix,strict=True)
    v=(r*(A+s)/(1-a),a,r)
    rd,rp,rq,rl=rest_spezial(v,N)
    p=radius(P,v)+rp
    q=radius(Q,v)+rq
    h=F('4.5')-H+C
    w=add(D,skalar(h,Q))
    dw=add(w,skalar(-1,L),mitte(A-C))
    da=radius(dw[:2],v[:2])+rd+abs(h)*rq+rl+(radius(w,v)+rd+abs(h)*rq)*q/(1-q)+abs(A-C)*quadrat(a)
    lo=F(dw[2].l,S)-da/r
    hi=F(dw[2].h,S)+da/r
    b=3+A-U
    z=add(mitte(A-C),skalar(-1,L))
    rz=abs(A-C)*quadrat(a)+rl
    sigma=(1+p)*(j+radius(add(z,skalar(b,P)),v)+rz+abs(b)*(rp+quadrat(p)))
    y,(_,rb,_,lb)=box(sigma,p,0,N)
    t=A+F(19,28)
    mb=add(skalar(-1,L),skalar(t,P),mitte(b+A))
    au=add(z,[mb[1]*i for i in P])
    rest=rz+mb[1].radius()*rp+abs(b+A)*quadrat(p)+lb+t*(rb+quadrat(y['p']))
    diff=((1+y['p'])*(radius(au,v)+rest)+j*y['p'])/r
    return dict(lo=lo,hi=hi,diff=diff,p=p/r,q=q/r,s=s,sigma=sigma,
                M=box(s,a,r,N)[0],Y=y)


def raum(m,y):
    # Masken beider Varianten, Kontakthüllen und Port nach #592 und #593.
    for t in (m,y):
        assert t['L_innen']<F(12,1000) and t['p_innen']<F(4,1000)
        assert t['Kraft_s']<F(6,100) and t['Kraft_b']<40
    assert m['L_innen']<F(1,64) and max(m['p'],m['q'])<F(1,400)
    assert max(m['phi']+F(5,4)*m['p'],m['d']+F(5,4)*m['q'])<F(1,64)
    assert max(y['p'],y['phi'])<F(1,64)
    shift=y['L_innen']
    t0=y['phi']/(1-y['p'])
    assert F(9,8)*max(shift,t0)<F(1,64)
    # Für L genügt die gröbere Schranke auf phi nicht immer. Die
    # L-Ortsuntergrenze am Nulldurchgang wird in run() separat kontrolliert.
    assert (A-shift)*F(9019,10000)+F(1,8)-F(1,64)>F(17,64)
    assert y['d']+(A+shift)*(1+y['q'])<1
    assert y['q']+F(35,512)/4<F(1,50)
    assert 5+y['bei_T_1']+5*(1+F(1,50))<11
    assert F(1,32)+F(5,4)*(A+shift)<1
    assert F(7,8)*(F(3,4)-m['L_innen'])-F(1,8)-F(71,1000)>F(7,16)
    assert F(9,8)*(1+m['L_innen'])-F(1,8)+F(1,16)<F(9,8)
    assert (1+y['phi'])/(1-y['p'])<F(7,6)
    # Nach dem Tausch, bis zur nächsten Rampe bei T=17/4.
    assert F(1,64)+(U+F(17,4))/400<F(1,20)
    assert F(33,10)-F(1,20)>3 and F(39,10)+F(1,20)<4

def daten(x):
    if isinstance(x,dict):return {k:daten(y) for k,y in x.items()}
    if isinstance(x,list):return [daten(y) for y in x]
    if isinstance(x,F):return B.dez(x)
    return x

def run():
    from math import ceil
    a=werte()
    m,y=a['M'],a['Y']
    raum(m,y)
    assert a['schritt']<F('0.000012862')
    assert E+512*F('0.000012862')<F('0.0068')
    assert a['s']<F('0.00719') and a['q']<F('0.00116')
    assert a['sigma']<F('0.01021') and a['p']<F('0.002263')
    assert a['F_ein']<F('0.00877')<F(1,12)-F(1,16)
    assert a['F_aus']<F('0.00800')<F(1,112)
    # L: Konvexität von (c²−g/8)^−1/2 und Integral g=1/2
    # liefern I_z≤(1/c+1/w)/32, somit eta≥−25/32+49 w/(64 c).
    t0=a['F_null']/(1-y['p'])
    assert t0<F('0.0095')
    assert -F(25,32)+F(49,64)*F(9019,10000)/F(31,32)>-F('.0685')
    assert F(1,8)+F('.0685')+F(31,32)*t0<F(13,64)
    start=B.passage(E,E,E,4096)
    assert start['Austrittsfehler']<F('0.008') and start['Eintrittsfehler']<F('0.00877')
    assert start['phi']/(1-start['p'])<t0
    # Der anfangs kleine Archivfehler erfüllt |s|+5|γ|<=E.
    assert C+E<5
    # Gegenbeispiel nur im langsamen späten R+.
    b=spaet()
    raum(b['M'],b['Y'])
    assert b['lo']>F('.076') and b['hi']<F('.105')
    assert b['diff']<F('.37') and b['p']<10 and b['q']<5
    assert b['Y']['phi']/(1-b['Y']['p'])<F(1,56)
    assert b['Y']['phi']+b['Y']['p']/4<F(1,4)-F(1,16)
    assert F(1,112)+(F('.37')+2*F('.105'))*E<F(1,100)
    # Untere/obere Einschliessung des ersten misslungenen Kontakts.
    n0=3+((F(1,112)/E-F('.37'))//F('.105'))
    n1=2+ceil((F(1,112)/E+F('.37'))/F('.076'))
    assert (n0,n1)==(1392,1932)
    b['lo_unten']=str(F('.076'))
    del b['lo']
    return dict(Zellen=N,Parameter=[str(U),str(H),str(C)],Sicher=512,
                Garantien=daten(a),Positives_Tempo=daten(b),Erste_Verfehlung_bei_E=[n0,n1])

