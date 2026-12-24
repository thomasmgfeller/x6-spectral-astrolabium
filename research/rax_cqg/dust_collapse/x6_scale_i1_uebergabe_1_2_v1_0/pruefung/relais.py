# SPDX-License-Identifier: Apache-2.0
"""Lokale zweite Strecke. Einheiten wie in I1.22. Nur Brüche."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'ref'))
from traeger import W,MU,hub,sk,skala,diff,chi,stufe,richtung,invers,A

L=1+F(1,65536)
E=W*L
R=E-W
C=E-W/2
M=MU*E*L**2
K=48
def ring(y):
    h=sk(y,y)-1
    return chi(h*h)*(1+h*h)

def profil(z):
    s=(z-1)/L
    f,v,a,j=hub(s)
    return f,v/L,a/L**2,j/L**3,stufe(32*s-1),stufe(32*s-30)

def potential(y,q,z,r=F(),u=W,w=W):
    f,v,a,j,b,h=profil(z)
    c=w*L-u/2
    m=MU*w*L**3
    g=skala(2/(1+sk(y,y)),y)
    e=diff(q,skala(f,g))
    d=sk(e,e)
    U=c+m*(-v*v*sk(g,g)/2-a*sk(g,e)+K*K*d/2)
    pre=u*ring(y)/2+(w*L-u)*chi(r*r)*(1+r*r)+m*K*K*sk(q,q)*chi(sk(q,q))/2
    return (1-b)*pre+(b-h)*chi(d)*U+h*c*ring(q)

def lokal(y,z1,t):
    """Vorbereiteter Zustand mit ruhendem Einheitszeiger und Taktgeschwindigkeit eins."""
    y=tuple(map(F,y))
    if sk(y,y)!=1 or y[1]<0 or abs(z1-1)>F(1,64) or t<0:
        raise ValueError('Ausserhalb der Sollfamilie')
    z=z1+t
    f,v,a,j,b,h=profil(z)
    q=skala(f,y)
    T=M*v*v/2
    V=potential(y,q,z)
    assert W/2+T+V==E
    return q,skala(M*v,y),V,T,h==1

def abweichung(t01,t12,u=W,w=W):
    """Vollständiger Hub auf beiden Strecken. Reihenfolge I,J0,J1,J2,d_u,d_w."""
    a,b=t01-1,t12-L
    return (u*a*a/2+w*b*b/2,-u*a,u*a-w*b,w*b,a*a/2,b*b/2)

if __name__=='__main__':
    if len(sys.argv)!=5:raise SystemExit('relais.py y1 y2 z1 Laufzeit')
    a,b,z,t=map(F,sys.argv[1:])
    q,p,V,T,frei=lokal((a,b),z,t)
    print('Ziel',q,'Impuls',p,'Potenzial',V,'Bewegung',T,'Takt',W/2,'Gesamt',E)
    if frei: print('a am Ziel',A*invers(q))
