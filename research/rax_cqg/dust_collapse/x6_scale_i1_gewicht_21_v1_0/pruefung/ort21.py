# SPDX-License-Identifier: Apache-2.0
"""I1.14. Rechner am Ort 21. Eingänge aus dem strikten Vorbereich, keine Dateien."""
from fractions import Fraction as Q
from math import isqrt

K=2**22
E=Q(1,10**11)
H=Q(1,2**20)
P7=Q(786361718748578919257229775609,2*10**32)
TAU22=Q(3103509814784168160466873,604462909807314587353088)
DELTA=Q(19969,256)
KAP=Q(89,8)
VOR=frozenset((0,1,2,15,16,17,19,20,22))
ZEILEN={
    4:{0:-8,1:16,2:-9,3:1},
    16:{0:-8,1:16,2:-9,15:1-E},
    18:{1:-8,2:16,15:-9,16:1-E,17:1-E,20:1},
    19:{1:-8,2:16,15:-9,16:1},
    21:{2:-8,15:16,16:-9,17:-9,19:1,20:-9,22:1+DELTA},
    23:{3:-8,4:1,5:1,6:1,15:-8,16:16,17:16,19:-9,20:16,21:1,22:-9}}
L,R=Q('3.1666'),Q('3.1667')
SKALA=10**68

def rund(x):
    return Q(x*SKALA//1,SKALA)

def g(t,j):
    return sum(a*(t[j]-t[i]) for i,a in ZEILEN[j].items())

def wurzel(t,j,wahl):
    row=ZEILEN[j]
    A=sum(row.values())
    B=sum(a*t[i] for i,a in row.items())
    C=19+sum(a*t[i]*t[i] for i,a in row.items())
    if not A>0 or B*B<=A*C:
        raise ValueError('Keine getrennten Wurzeln')
    r=Q(isqrt((B*B-A*C)*SKALA**2//1),SKALA)
    return rund((B+wahl*r)/A)

def uhr4(z,b):
    return (35-9*b*b+z*z)/(2*(16-9*b+z))

def basis(z,b,j0):
    return ((1-9*b+16*z)/8-j0)/8

def abgleich(z,f,t,x,y,j0,j1,v):
    b=t[2]
    return (((b-2-9*(z-1))/8-j1)/8 + 2*(1-1/f)*(basis(z,b,j0)-t[16]*x)
            +2*(t[16]-1)*x-(t[19]-1)*y-(t[18]-1)*v)

def matrix(t,x,y,v,s):
    """C + B q + D r = 0, -G21 q + M r + b H X = 0."""
    m=(3+s)//2
    b,h=((-9,16) if s==-1 else (16,-8))
    u=t[23]
    X=u-t[21]
    th=(t[18]-t[19])/(t[22]-t[19])
    lam=E-th*KAP
    a=((1-E)*x*(t[16]-t[15])-9*v*(t[18]-t[15])-9*y*(t[19]-t[15]))/8
    p22=K*(t[22]-TAU22)
    C=(v*g(t,18)-(1-th)*y*g(t,19)-th*p22+lam*a
       +P7*(E*(t[15]-t[18])-th*KAP*(t[15]-t[22]))+h*H*(u-t[18]))
    B=t[21]-t[18]+th*DELTA*(t[21]-t[22])+2*lam*(t[21]-t[15])
    D=-9*m*(u-t[18])-m*lam*(u-t[15])+h*g(t,23)
    M=m*X+b*g(t,23)
    return C,B,D,g(t,21),M,b*H*X

def lese(t,x,y,j0,j1,s):
    """x=w16, y=w19. j0 und j1 sind frühe Sollreaktionen. s wird von 2 gemeldet."""
    if frozenset(t)!=VOR or s not in (-1,1) or not all(type(a) in (int,Q) for a in (*t.values(),x,y,j0,j1,s)):
        raise ValueError('Es werden genau die rationalen Eingangsdaten des Vorbereichs erwartet')
    if not (0<x<1 and 0<y<1 and t[20]>t[17] and t[22]>t[19]):
        raise ValueError('Eingänge ausserhalb der Familie')
    t={i:Q(a) for i,a in t.items()}
    t[18]=wurzel(t,18,-1)
    t[21]=wurzel(t,21,s)
    d=K*(t[20]-t[17])/E
    v=d*((Q(39,8)-t[16])+(g(t,16)*x-(t[19]-t[16])*y)/K)/((t[17]-t[16])*(t[18]-t[20]))
    def f(z):
        return abgleich(z,uhr4(z,t[2]),t,x,y,j0,j1,v)
    l,r=L,R
    if not f(l)<0<f(r):
        raise ValueError('Keine eingeschlossene Hilfsuhr')
    for _ in range(192):
        z=(l+r)/2
        if f(z)<0:l=z
        else:r=z
    t[3]=(l+r)/2
    t[4]=t[5]=t[6]=uhr4(t[3],t[2])
    t[23]=wurzel(t,23,1)
    C,B,D,G,M,N=matrix(t,x,y,v,s)
    det=B*M+D*G
    if not (abs(det)>1000 and abs(M)>170):
        raise ValueError('Lineares System ausserhalb des nachgewiesenen Bereichs')
    q=rund((D*N-C*M)/det)
    if not (0<q<1 and s*G>0):
        raise ValueError('Unzulässiges Ergebnis')
    return dict(t21=t[21],w21=q,z=t[3],v18=v,t18=t[18],u=t[23],r=(G*q-N)/M,det=det)
