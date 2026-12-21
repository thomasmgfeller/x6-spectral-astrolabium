# SPDX-License-Identifier: Apache-2.0
"""Autonome Vorzone F. Rationale erste Variation in den festen Messachsen."""
from fractions import Fraction as Q
from mechanik import Jet,shape,tj
A,B,C=Q(13,32),Q(11,32),Q(3,8)
L=A-B
def profil(t):
    if t<=-A:return Q(0),Q(0),Q(0),Q(0)
    if t>=-B:return Q(1),Q(0),Q(0),t+C
    r=(t+A)/L
    g=r**4*(35+r*(-84+r*(70-20*r)))
    gp=140*(r*(1-r))**3/L
    gpp=420*(r*(1-r))**2*(1-2*r)/L**2
    j=L*r**5*(7+r*(-14+r*(10-Q(5,2)*r)))
    return g,gp,gpp,j

def basis(u,q,rho):
    # Für beliebige lokale rationale Geschwindigkeit in y. Sie bestimmt v².
    f,fp,_,j=profil(u)
    g,gp,_,k=profil(q)
    x=tj(u+j,1+f,fp)
    y=tj(2*q-k,2-g+rho,-gp)
    v2=1+(y.t**2-(2-g)**2)/4
    return x,y,tj(0),v2

def matrix(ell):
    h,hp=shape((16*ell+Q(19,2))/7)
    hp=hp*Q(16,7)
    return 1-2*h,4*h*(1-h),-2*hp,4*(1-2*h)*hp

def messung(x,y,e):
    ell=(x+y)/3
    d=x-y-C
    a,b,_,_=matrix(ell)
    D=a*d-b*e
    return ((3*ell+C+D)/2-Q(1,8),4+(3*ell-C-D)/4,b*d+a*e)

def rueck(q,v,fehler=None):
    z,r,E=q
    dz,dr,dE=v
    X,Y=z+Q(1,8),2*(r-4)
    ell=(X+Y)/3
    dell=(dz+2*dr)/3
    D,dD=X-Y-C,dz-2*dr
    a,b,ap,bp=matrix(ell)
    det=a*a+b*b
    assert det.v>=Q(3,4)
    def inv(m,n):
        return (a*m+b*n)/det,(-b*m+a*n)/det
    d,e=inv(D,E)
    sheardot=0 if fehler=='ohne_Ableitung' else dell
    dd,de=inv(dD-(ap*d-bp*e)*sheardot,dE-(bp*d+ap*e)*sheardot)
    return ((3*ell+C+d)/2,(3*ell-C-d)/2,e),((3*dell+dd)/2,(3*dell-dd)/2,de)

def stufe(x,t,ist_x):
    # Taylorjet der impliziten räumlichen Potentialstufe, nicht eine zeitliche Steuerung.
    # dV_x/dx=-G'(t), dV_y/dy=G'(t); x=X(t) oder y=Y(t).
    g,gp,gpp,j=profil(t)
    c=t+j if ist_x else 2*t-j
    assert x.v==c
    w=1+g if ist_x else 2-g
    s=-1 if ist_x else 1
    return ((1 if ist_x else 4)-w*w)/2+s*gp*(x-c)+s*gpp/(2*w)*(x-c)**2

def lag(q,v,u,t,fehler=None):
    pos,vel=rueck(q,v,fehler)
    x,y,e=pos
    dx,dy,de=vel
    z,r,E=q
    dz,dr,dE=v
    chi=shape(32*(z+Q(25,32)))[0]-shape(16*(z+Q(3,16)))[0]
    T=(dx**2+dy**2)/2+de**2/32
    V=2*e**2+stufe(x,u,True)
    if fehler!='ohne_Gegenstufe':V+=stufe(y,t,False)
    frei=dz**2/2+2*dr**2+dE**2/32-2*E**2
    return (1-chi)*frei+chi*(T-V)

def pruefe(u,t,rho,fehler=None):
    x,y,e,v2=basis(u,t,rho)
    phys=messung(x,y,e)
    p,v=rueck([Jet(a.v,a.t) for a in phys],[Jet(a.t,a.tp) for a in phys])
    for f,k,l in zip((x,y,e),p,v,strict=True):
        assert (k.v,k.t,l.v,l.t)==(f.v,f.t,f.t,f.tp)
    def eval_jet(i,impuls):
        q=[Jet(f.v,f.t,int(i==j and not impuls)) for j,f in enumerate(phys)]
        vel=[Jet(f.t,f.tp,int(i==j and impuls)) for j,f in enumerate(phys)]
        return lag(q,vel,u,t,fehler)
    mom=[eval_jet(i,True) for i in range(3)]
    EL=[m.tp-eval_jet(i,False).p for i,m in enumerate(mom)]
    E=sum(f.t*m.p for f,m in zip(phys,mom))-mom[0].v
    if fehler:return any(EL)
    assert not any(EL)
    assert E==Q(1,2)+2*v2
    P=[m.p for m in mom]
    # Unabhängiger Vergleich der kanonischen Einsformen J^T P.
    for j,target in enumerate((x.t,y.t,0)):
        J=messung(*[Jet(a.v,0,int(i==j)) for i,a in enumerate((x,y,e))])
        assert sum(jet.p*pk for jet,pk in zip(J,P))==target
    assert phys[0].t>0 and phys[1].t>0
    return v2

def run():
    n=0
    us=sorted({Q(i,64) for i in range(-41,-7)}|{Q(i,256) for i in range(-105,-86)})
    for u in us:
        for a,rho in [(0,0),(Q(1,128),Q(1,128)),(-Q(1,128),-Q(1,128))]:
            v2=pruefe(u,u+a,rho)
            assert Q(127,128)**2<=v2<=Q(129,128)**2
            n+=1
    for name in ['ohne_Ableitung','ohne_Gegenstufe']:
        assert pruefe(-C,-C,Q(1,128),name)
    return dict(Zustaende=n,EL_Zeilen=3*n,Impulse=3*n,Energien=n,
                Gegenproben=['Fehlende Ableitung der Drehmatrix','Fehlende positive Potentialstufe'],
                Methode='Rationale lokale Variationen und Vergleich der kanonischen Einsformen. Keine Integration.')

