# SPDX-License-Identifier: Apache-2.0
"""I1.25. Referenzkoordinaten, keine Energie am Schnitt zugeführt."""
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__: raise SystemExit('Ohne -O starten')
src=Path(__file__).resolve().parents[1]/'ref'
sys.path[:0]=[str(src),str(src/'ref/bestand22')]
import bestand as b, simulation as sim, relais as rel
L=rel.L
U=Q(1,8)
R=U*(L-1)
k=2*U-U*L
mass=rel.MU*k*L**2
assert mass/rel.M==Q(65535,65537)
assert mass*Q(1393376,969969)/L==U*L-U*L**2/2
assert rel.MU*((Q(32,21))**2+(Q(32,21)*Q(32,7)*Q(5,2)/48)**2)/2<Q('0.4275')
assert U/2>Q('.4275')*k>0
for s in [-1,1]:
    b.zweig(s)
    x,y,z,u,w=map(b.var,[0,1,2,101,102])
    A,T=y-x,z-y
    old=-(u*A*A+w*T*T)*Q(1,2)
    passive=u*(Q(1,2)-A)-u*T+(2*u-w*L)*L*Q(1,2)
    D=passive-old
    assert D==u*(A-1)*(A-1)*Q(1,2)+w*(T-L)*(T-L)*Q(1,2)+(w*L-u)*(T-L)
    V={0:0,1:1,2:1+L,101:U,102:U}
    assert not D.setze(V)
    assert [D.d(i).setze(V) for i in V]==list(map(b.P,[0,-R,R,0,0]))
    assert D.d(1).d(1).setze(V)==b.P(2*U)
    assert D.d(1).d(101).setze(V)==b.P(1)
    assert D.d(2).d(102).setze(V)==b.P(L)
    print('PASS | passive Differenz (I,J0,J1,J2,du,dw) = (0,0,-R,R,0,0)')
# Auf der Bahn fällt der Projektionsterm aus. Die drei Potenziale werden einzeln berechnet.
for i in range(257):
    z=1+L*i/256
    f,v,a,j,B,h=rel.profil(z)
    pre=U/2+mass*48**2*f*f*rel.chi(f*f)/2
    active=U/2-mass*v*v/2
    post=U*rel.ring((0,f))/2
    V=(1-B)*pre+(B-h)*active+h*post
    assert U/2+mass*v*v/2+V==U
    if 0<B<1: assert pre==active
    if 0<h<1: assert active==post
print('PASS | 257 Energiebilanzen, Schaltfenster, Massenverhältnis',mass/rel.M)
# Separates Kraftprogramm aus I1.23 mit der neuen Massennormierung.
sim.M=float(mass/U)
sim.R=0.
sim.C=.5
sim.masses=(sim.U,sim.U,sim.M,sim.M,1.,1.)
for n in [1024,2048,4096]:
    err=drift=0.
    for y in [(-1.,0.),(-.8,.6),(0.,1.),(.8,.6),(1.,0.)]:
        X,d=sim.run(y,n)
        err=max(err,max(abs(x-t) for x,t in zip(X,(*y,*y,1+sim.L,0,0,0,0,0,1,0),strict=True)))
        drift=max(drift,d)
    emax,dmax={1024:(6e-8,3e-9),2048:(5e-9,2e-10),4096:(3e-10,1e-11)}[n]
    assert err<emax and drift<dmax,(err,drift)
    print('RK4',n,'| 5 Richtungen | Endfehler <',emax,'Drift / u <',dmax)
for n in (2048,4096):
    X,d=sim.run((0.,1.),n,error=1e-6)
    assert 1.4e-6<X[0]<1.5e-6 and -1.5e-6<X[2]<-1.4e-6
print('PASS | Störung mit Rückwirkung. I1.25, P3 HOLD')
