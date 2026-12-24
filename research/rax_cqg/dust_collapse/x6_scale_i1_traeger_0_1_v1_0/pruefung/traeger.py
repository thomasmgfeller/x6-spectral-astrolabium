# SPDX-License-Identifier: Apache-2.0
"""I1.22. Autonome Übertragung mit zwei Zeigerkoordinaten. Exakte Brüche."""
from fractions import Fraction as Q
from math import comb
if not __debug__: raise SystemExit('Ohne Optimierung starten.')
W=Q(1,8)
A=Q('1.5e-9')
B=(0,0,0,0,0,126,-420,540,-315,70)
def d(p):
    return tuple(i*p[i] for i in range(1,len(p)))
def integral(p):
    return (Q(0),)+tuple(Q(x,i) for i,x in enumerate(p,1))
def mul(a,b):
    p=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):p[i+j]+=x*y
    return tuple(p)
def val(p,s):
    r=Q()
    for x in reversed(p):r=r*s+x
    return r
def stufe(t):
    return Q() if t<=0 else Q(1) if t>=1 else val(B,t)
L=Q(7,8)
P=Q(32,21)
R=Q(32,7)
G=val(integral(mul(B,B)),1)
Q0=L*(1+G)/2
I=P*P*Q0
MU=1/(2*I)  # Masse je Zielachse geteilt durch das Gewicht
KAPPA=48
def hub(z):
    """Weg, Geschwindigkeit, Beschleunigung, Ruck. Vor und nach dem Hub in Ruhe."""
    z=Q(z)
    if z<=Q(1,16):return (Q(),)*4
    if z>=Q(15,16):return (Q(1),Q(),Q(),Q())
    if z>Q(1,2):
        f,v,a,j=hub(1-z)
        return 1-f,v,-a,j
    s=(z-Q(1,16))*R
    if s>=1:return Q(1,6)+P*(z-Q(9,32)),P,Q(),Q()
    return P*val(integral(B),s)/R,P*val(B,s),P*R*val(d(B),s),P*R**2*val(d(d(B)),s)
def richtung(x):
    x=Q(x)
    return 2*x/(1+x*x),(1-x*x)/(1+x*x)
def sk(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def skala(r,a):return tuple(r*x for x in a)
def diff(a,b):return tuple(x-y for x,y in zip(a,b,strict=True))
def invers(y):
    if 1+y[1]<=0:raise ValueError('Ausserhalb der Auslese.')
    return min(Q(1),max(Q(-1),Q(y[0],1)/(1+y[1])))
def chi(r2):
    return 1-stufe((64*r2-1)/3)
def potential(x,y,z,w=W):
    f,v,a,_=hub(z)
    r=richtung(x)
    e=diff(y,skala(f,r))
    u=sk(e,e)
    innen=chi(u)*(w/2+w*MU*(-v*v/2-a*sk(r,e)+KAPPA**2*u/2))
    h=sk(y,y)-1
    ring=chi(h*h)*w*(1+h*h)/2
    eta=stufe(32*z-30)
    return (1-eta)*innen+eta*ring
def spur(x,t,w=W,phase=Q(0)):
    x,t=Q(x),Q(t)
    if abs(x)>1 or w<=0:raise ValueError('Präparation oder Gewicht.')
    z=t+phase
    f,v,a,_=hub(z)
    r=richtung(x)
    y=skala(f,r)
    m=w*MU
    T=m*v*v/2
    V=potential(x,y,z,w)
    assert T+V==w/2
    return dict(x=x,z=z,y=y,p=skala(m*v,r),kraft=skala(m*a,r),
                takt=w/2,bewegung=T,potential=V,H=w/2+T+V)
if __name__=='__main__':
    import sys
    if len(sys.argv) not in (3,4):raise SystemExit('traeger.py a t [Taktversatz]')
    x=Q(sys.argv[1])/A
    s=spur(x,Q(sys.argv[2]),phase=Q(sys.argv[3]) if len(sys.argv)==4 else Q())
    for k,h in s.items():print(k,h)
    if s['z']>=Q(31,32):print('Ausgelesenes a',A*invers(s['y']))
