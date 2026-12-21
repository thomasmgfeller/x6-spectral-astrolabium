# SPDX-License-Identifier: Apache-2.0
"""Frei reagierender Schalter und Zusatzachse, in u parametrisiert.
Alle Eingabefehler sind simultan bei T=-3/4 vorgegeben.
"""
from math import isfinite
from functools import lru_cache
from itertools import product

def poly(y):
    return 126+y*(-420+y*(540+y*(-315+70*y)))

@lru_cache(maxsize=65536)
def profil(x):
    y=1-x
    f=x**5*poly(x) if x<=.5 else 1-y**5*poly(y)
    fp=2520*x**4*y**4
    fpp=40320*(x*y)**3*(1-2*x)
    w=poly(y)
    wp=4*(420+y*(-1080+y*(945-280*y)))
    T=2*2520**2/(w*(1+f))
    A=T*x**8*y**3
    Ap=T*x**7*y**2*(32*y-12*x-x*y*(wp/w+fp/(1+f)))
    return f,fp,fpp,A,Ap

def initial(errors):
    s,a,r,b=errors
    t0=-.75+(.25-s)/(1+a)
    return (r+b*(t0+.75),a,b,t0+.5)

def ableitung(coef,z):
    D,p,q,L=z
    f,fp,fpp,A,Ap=coef
    v=1+p
    return ((q-f*p)/v, ((fpp+A*f/2)*D-Ap*D*D/4)/v,
            -(fp*p+A*D/2)/v, -p/v)

def energie(coef,z):
    f,fp,fpp,A,Ap=coef
    D,p,q,L=z
    return 2*(1+p)**2+2*(f+q)**2+2*(1-f*f)-4*fp*D+A*D**2

def kraft(coef,z):
    f,fp,fpp,A,Ap=coef
    D=z[0]
    return abs((4*fpp+2*A*f)*D-Ap*D*D),abs(4*fp-2*A*D)

def plus(z,k,h):
    return (z[0]+h*k[0],z[1]+h*k[1],z[2]+h*k[2],z[3]+h*k[3])

@lru_cache(maxsize=32)
def gitter(n):
    return tuple(profil(j/(2*n)) for j in range(2*n+1))

def integrieren(z,n=256,richtung=1):
    h=richtung*.25/n
    g=gitter(n)
    if richtung<0:g=g[::-1]
    E=energie(g[0],z)
    fehler=fu=fb=0.
    for i in range(0,2*n,2):
        c,d,e=g[i:i+3]
        a=ableitung(c,z)
        b=ableitung(d,plus(z,a,h/2))
        k=ableitung(d,plus(z,b,h/2))
        l=ableitung(e,plus(z,k,h))
        z=tuple(m+h*(j+2*(t+w)+o)/6 for m,j,t,w,o in zip(z,a,b,k,l))
        fehler=max(fehler,abs(energie(e,z)-E))
        u,v=kraft(e,z)
        fu,fb=max(fu,u),max(fb,v)
        assert isfinite(sum(z)) and z[1]>-.5
    return z,fehler,fu,fb

def ende(z):
    # Freie Geraden nach u=-1/4. u(T)=phi+(1+p)T, B(T)=4+delta+(1+q)T.
    D,p,q,L=z
    t=-.25+L
    return (-L-p*t,p,D-L-q*t,q)

def umkehr(werte,n=256):
    phi,p,d,q=werte
    t=(-.25-phi)/(1+p)
    z=(4+d+(1+q)*t-3.75,p,q,t+.25)
    (D,a,b,L),err,_,_=integrieren(z,n,-1)
    dt=.25+L
    return (.25-(1+a)*dt,a,D-b*dt,b)

def flug(e,n=256):
    z,drift,fu,fb=integrieren(initial(e),n)
    return ende(z),drift,fu,fb

