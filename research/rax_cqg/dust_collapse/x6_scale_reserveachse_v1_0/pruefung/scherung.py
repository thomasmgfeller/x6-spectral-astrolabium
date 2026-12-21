# SPDX-License-Identifier: Apache-2.0
"""Autonome Impulskopplung im Auslauf, exakte Hamilton- und Rangprüfungen."""
from fractions import Fraction as F
from itertools import product
from mechanik import Jet,shape
from ausgleich import U,H

def G(p,q):
    return (U*(p-4)**2+H*(q-4)**2)/8

def abb(zustand):
    # Frei -> gekoppelt. Reihenfolge z,u,h,Pz,Pu,Ph.
    z,u,h,w,p,q=zustand
    g,d=shape(8*z-18)
    return (z,u-g*U*(p-4)/4,h-g*H*(q-4)/4,w+8*d*G(p,q),p,q)

def energie(x,probe=False):
    z,u,h,w,p,q=x
    b=8*shape(8*z-18)[1]
    mu=shape(10*(u-1))[0]-shape(10*(u-3))[0]
    return (w-(0 if probe else mu*b*G(p,q)))**2/2+(p*p+q*q)/8

def variation(x,k):
    return [Jet(a.v,0,int(i==k)) for i,a in enumerate(x)]

def pruefe(z,w,eta,p,q):
    t=(z+F(1,8)-eta)/w
    x=(Jet(z,w),Jet(t*(1+p)+F(1,64),1+p),Jet(t*(1+q)-F(1,64),1+q),
       Jet(w),Jet(4*(1+p)),Jet(4*(1+q)))
    y=abb(x)
    assert F(11,10)<y[1].v<3
    assert min(y[1].t,y[2].t)>F(3,4)
    assert energie(y).v==w*w/2+2*(1+p)**2+2*(1+q)**2
    jac=[]
    for i in range(6):
        gradient=energie(variation(y,i)).p
        assert gradient==(-y[i+3].t if i<3 else y[i-3].t)
        jac.append([a.p for a in abb(variation(x,i))])
    for i,j in product(range(6),repeat=2):
        assert sum(jac[i][k]*jac[j][k+3]-jac[i][k+3]*jac[j][k] for k in range(3))==int(j==i+3)-int(i==j+3)
    if z in (F(9,4),F(19,8)):
        g=int(z==F(19,8))
        assert y[1].v==x[1].v-g*U*p and y[2].v==x[2].v-g*H*q
        assert y[3].v==w and y[3].t==0
    return int(energie(y,True).v!=energie(y).v)

def run():
    # Am Maximum der zweiten Ableitung ist x(1-x)=1/5.
    w=F(9,8)
    b=F(35,2)
    b2=481
    assert (64*420)**2<481**2*25**2*5
    r=F(1,400)
    inert=4*w*w*b2*U*r
    kan=w*b2*2*(U+H)*r*r
    assert inert<30 and kan<F(66,1000) and 1-r-w*b*U*r>F(3,4)
    frueh=(F(9,4)+F(1,8)-F(1,16))/w
    spaet=(F(19,8)+F(1,8)+F(71,1000))/F(7,8)
    abw=F(1,64)+max(spaet,U-frueh)*r
    assert frueh-abw>F(11,10) and spaet+abw<3
    # Schur-Komplement der Impulshesse in der Kontaktmitte.
    assert 1-F(7,8)*b*H<0
    n=abweichungen=0
    for j,tempo,eta,p,q in product(range(9),(F(7,8),F(1),w),
                                    (-F(71,1000),F(1,16)),(-r,F(0),r),(-r,F(0),r)):
        abweichungen+=pruefe(F(9,4)+F(j,64),tempo,eta,p,q)
        n+=1
    assert n==486 and abweichungen==336
    return dict(Zustaende=n,Hamilton_Gleichungen=6*n,Symplektische_Matrizen=n,
                Gegenprobe_ohne_Kopplungsenergie=abweichungen,
                T=[str(frueh),str(spaet)],Kraft_Traegheit=str(inert),
                Kraft_kanonisch=str(kan),Tempo_mindestens=str(1-r-w*b*U*r),
                Impulshesse_ueberall_positiv=False)
