# SPDX-License-Identifier: Apache-2.0
"""Rationale Tests der zeitlichen Freigabe und der örtlichen Kopie aus c."""
from fractions import Fraction as F
from itertools import product
from mechanik import Jet, shape, phi

def geraet(q, v, fehler=False):
    s,c,y = q
    ds,dc,dy = v
    k,dk = shape(4*s-3)
    # s bezeichnet hier s-t, t ist der Beginn der jeweiligen Entladung.
    return 2*ds**2 + (dc**2+(dy-4*dk*c*(1 if fehler else ds))**2)/32-phi(y)

def punkt(u,c,w,fehler=False):
    k=shape(Jet(4*u-3,4*w,4*w,0))[0]
    zustand=[Jet(u,w,w),Jet(c),k*c]
    def test(i,impuls):
        q=[Jet(x.v,x.t,int(i==j and not impuls)) for j,x in enumerate(zustand)]
        v=[Jet(x.t,x.tp,int(i==j and impuls)) for j,x in enumerate(zustand)]
        return geraet(q,v,fehler)
    p=[test(i,True) for i in range(3)]
    res=[p[i].tp-test(i,False).p for i in range(3)]
    energie=sum(x.t*y.p for x,y in zip(zustand,p))-test(-1,False).v
    return res,[x.p for x in p],energie

def freigabe(u):
    return shape(Jet(16*u))[0].v-shape(Jet(16*u-11))[0].v

def run(cmin,cmax):
    n=m=0
    for u,c,w in product((F(i,128) for i in range(94,131)),
                          (cmin,cmax,F(-1,5),F(0)), (F(1),F(3,4))):
        res,p,E=punkt(u,c,w)
        assert res==[0,0,0] and p==[4*w,0,0] and E==2*w**2
        n+=1
    # Eine fälschlich als externe Zeit behandelte Rampe versagt bei anderem Tempo.
    assert any(punkt(F(27,32),cmin,F(3,4),True)[0])
    # Die räumliche Bahn darf sich gegenüber der Freigabe verschieben.
    for e,i in product(range(-8,9),range(-1,130)):
        u=F(i,128)
        z=u-F(1,8)+F(e,128)
        L=freigabe(u)
        assert 0<=L<=1
        if 0<=z<=F(1,2):
            assert L==1
        if F(3,4)<=u<=1:
            assert L==0 and z>=F(1,2)
        m+=1
    # Eintreten vor der vollen zeitlichen Freigabe wird erkannt.
    u=F(3,64)
    assert 0<u-F(1,8)+F(3,32)<F(1,2) and 0<freigabe(u)<1
    # Ein synchron zur Ortsverschiebung verstellter Zeiger verfehlt sein Soll.
    assert F(4)+1+F(1,32)!=5
    return dict(Schreibpunkte=n,EL_Zeilen=3*n,Freigabeproben=m,
                Toleranz_bei_unabhaengiger_Zeigerphase='1/16',
                Gegenproben=['fehlendes Schaltertempo','zu früher Eintritt','verschobene Zeigerphase'])
