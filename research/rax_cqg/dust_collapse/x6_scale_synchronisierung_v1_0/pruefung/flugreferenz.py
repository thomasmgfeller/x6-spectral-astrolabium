# SPDX-License-Identifier: Apache-2.0
"""Rationale Variation der rein räumlichen Variante A* in den Messachsen.
Die erste freie Trägerachse y bleibt innerhalb der flachen Wand.
"""
from fractions import Fraction as F
from mechanik import Jet, shape, tj, phi

def pol(h):
    return 1-5*h,4*h*(1-h)

def raum(z):
    return shape(16*(z+F(3,4)))[0]-shape(32*(z+F(1,16)))[0]

def quelle(x,delta):
    h=shape(4*x+2)[0]
    f,p=pol(h)
    return [x-F(4,5)*f*delta,x+F(33,8)+f*delta/5,p*delta]

def wirkung(q,v,fehler=False):
    z,r,y=q
    dz,dr,dy=v
    x=(z+4*(r-F(33,8)))/5
    dx=(dz+4*dr)/5
    b=r-F(33,8)-z
    h,hp=shape(4*x+2)
    f,p=pol(h)
    df,dp=-20*hp,16*(1-2*h)*hp
    m=f*f+p*p
    assert m.v>0
    # M'M^{-1}, M=((f,-p),(p,f)).
    A=(df*f+dp*p)/m
    B=(dp*f-df*p)/m
    L=raum(z)*dx
    w=dr-dz-L*(A*b-B*y)
    v2=dy-(0 if fehler else L*(B*b+A*y))
    return F(5,2)*dx**2+F(2,5)*w**2+v2**2/32-phi(y)

def pruefe(x,delta,fehler=False):
    bahn=quelle(tj(x,1),delta)
    def auswertung(i,impuls):
        q=[Jet(t.v,t.t,int(not impuls and i==j)) for j,t in enumerate(bahn)]
        v=[Jet(t.t,t.tp,int(impuls and i==j)) for j,t in enumerate(bahn)]
        return wirkung(q,v,fehler)
    P=[auswertung(i,True) for i in range(3)]
    el=[a.tp-auswertung(i,False).p for i,a in enumerate(P)]
    E=sum(a.p*b.t for a,b in zip(P,bahn))-P[0].v
    return bahn,el,[a.p for a in P],E

def run():
    n=0
    grenze=F(1,64)
    vmax=F(0)
    for i in range(-33,-14):
        x=F(i,64)
        for j in (-4,-2,-1,0,1,2,4):
            delta=F(j,256)
            bahn,el,P,E=pruefe(x,delta)
            z,r,y=bahn
            assert el==[0,0,0] and P==[1,4,0] and E==F(5,2)
            assert abs(y.v)<=grenze and z.t>=F(29,64) and r.t>=F(221,256)
            if -F(1,2)<=x<=-F(1,4):assert raum(z).v==1
            u=x+F(1,8)-F(4,5)*delta
            if x>=-F(1,4):
                assert (z.v,r.v,y.v)==(u-F(1,8)+4*delta,4+u,0)
                assert (z.t,r.t,y.t)==(1,1,0)
            if x<=-F(1,2):
                assert (z.v,r.v,y.v)==(u-F(1,8),4+u+delta,0)
            vmax=max(vmax,z.t)
            n+=1
    assert vmax==F(99,64)
    assert any(pruefe(-F(7,16),grenze,True)[1])
    # Bei f=0 garantiert p=16/25 die Invertierbarkeit. Ohne Querachse scheitert sie.
    assert pol(F(1,5))==(0,F(16,25))
    return dict(Zustaende=n,EL_Zeilen=3*n,Impulse=3*n,Energien=n,
                Bewegung_z=['29/64','99/64'],Bewegung_r=['221/256','291/256'],
                Inverse_bei_f_null='p=16/25',
                Gegenprobe='Fehlende Geschwindigkeitskopplung der Querachse erkannt.')

