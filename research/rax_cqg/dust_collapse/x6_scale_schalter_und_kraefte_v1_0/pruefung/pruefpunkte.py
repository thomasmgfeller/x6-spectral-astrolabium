# SPDX-License-Identifier: Apache-2.0
"""Erste Variationen in festen Messachsen, getrennt vom Integrator."""
from fractions import Fraction as F
from itertools import product
from mechanik import Jet,tj
from reserve import rampe
from ladung import potential as laden,tausch
from vorstufe import fenster
from mechanik import shape
from bilanz import einheit,eingeschraenkt

def lag(y,v,L,mitte=4,ohne=False):
    u,z,r,b=y
    du,dz,dr,db=v
    B,f,fp,A=rampe(u)
    V=2*(1-f*f)-4*fp*(b-B)+A*(b-B)**2
    chi=fenster('R+',z)
    P=laden(y) if L else chi*V+2*(1-chi)*(1-shape(4*z+2)[0])
    w=tausch(z)[2]*dz
    if ohne:w=0
    return 2*du**2+dz**2/2+2*(dr-w*(b-mitte))**2+2*(db+w*(r-mitte))**2-P

def messen(X,L,**kw):
    def var(k,tempo):
        y=[Jet(q.v,q.t,int(i==k and not tempo)) for i,q in enumerate(X)]
        v=[Jet(q.t,q.tp,int(i==k and tempo)) for i,q in enumerate(X)]
        return lag(y,v,L,**kw)
    V=[var(k,True) for k in range(4)]
    P=[q.p for q in V]
    H=sum(a*b.t for a,b in zip(P,X))-V[0].v
    return [q.tp-var(k,False).p for k,q in enumerate(V)],P,H

def run():
    rampen=dreh=0
    for L,i,j in product((False,True),range(17),(-1,1)):
        u=F(-1,2)+F(i,64)
        B,f,fp,A=rampe(tj(u,1))
        D=F(j,8192)
        p,q=F(1,1024),F(-j,4096)
        # Partiell nach u bei festem b. Auch an den beiden Nähten.
        U=(fp.t+A.v*f.v/2)*D-A.t*D*D/4
        V=fp.v-A.v*D/2
        w=F(15,16) if L else F(7,8)
        v=F(3,16) if L else F(-5,4)
        z=tj(w*u-F(1,8),w)
        r=tj(3+v*(1+u) if L else 4+v*u,v)
        X=[tj(u,1+p,U),z,r,tj(B.v+D,f.v+q,V)]
        el,P,H=messen(X,L)
        pot=2*(1-f.v**2)-4*fp.v*D+A.v*D**2
        assert not any(el) and P==[4*(1+p),w,4*v,4*(f.v+q)]
        assert H==2*(1+p)**2+w*w/2+2*v*v+2*(f.v+q)**2+pot
        rampen+=1
    for L,i,j in product((False,True),range(17),(-1,1)):
        z0=F(-17,64)+F(i,256)
        w=F(15,16) if L else F(9,8)
        nu=F(3,16) if L else F(5*j,4)
        eta=F(-1,16) if L else F(j,16)
        t=(z0+F(1,8)-eta)/w
        z=tj(z0,w)
        phi,p,d,q=(F(j,1024),F(j,2048),F(-j,512),F(j,4096))
        u=tj(phi+(1+p)*t,1+p)
        assert u.v>F(-1,4)
        a,h,k=tausch(z)
        R=tj(-1+nu*(1+t) if L else F(j,32)+nu*t,nu)
        B=tj(d+(1+q)*t,1+q)
        X=[u,z,4+a*R+h*B,4-h*R+a*B]
        el,P,H=messen(X,L)
        assert not any(el)
        assert P==[4*(1+p),w+4*k.v*(R.v*(1+q)-B.v*nu),
                   4*(a.v*nu+h.v*(1+q)),4*(-h.v*nu+a.v*(1+q))]
        assert H==2*(1+p)**2+w*w/2+2*nu**2+2*(1+q)**2
        if i==8:
            assert any(messen(X,L,mitte=0)[0])
            assert any(messen(X,L,ohne=True)[0])
        dreh+=1
    rank={}
    for N in (10,12,14):
        n,r,k,m=eingeschraenkt([einheit(N,i,4 if i in (9,11,13) else 1) for i in range(N)])
        assert n==r==m==N and k==0
        rank[str(N)]=dict(Rang=r,Paare=m//2)
    return dict(Rampe=rampen,Zentrierte_Drehung=dreh,EL=4*(rampen+dreh),
                Impulse=4*(rampen+dreh),Energien=rampen+dreh,Fehlerproben=8,Rang=rank)

