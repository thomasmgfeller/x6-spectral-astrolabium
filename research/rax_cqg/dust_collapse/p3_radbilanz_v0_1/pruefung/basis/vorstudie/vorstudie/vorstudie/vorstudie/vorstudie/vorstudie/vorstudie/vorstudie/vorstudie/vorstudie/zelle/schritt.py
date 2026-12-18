# SPDX-License-Identifier: Apache-2.0
"""Retardierte Entscheidung für EINE neu eintreffende Zelle. Keine gemeinsame Neulösung."""
from fractions import Fraction as Q
from math import floor,ceil
SCALE=10**68
class Box:
    def __init__(self,a,b=None):
        if b is None:b=a
        assert a<=b
        self.a=floor(Q(a)*SCALE)
        self.b=ceil(Q(b)*SCALE)
    @classmethod
    def grid(cls,a,b):
        q=object.__new__(cls);q.a=a;q.b=b
        assert a<=b
        return q
    def bounds(self):return (Q(self.a,SCALE),Q(self.b,SCALE))
    def centre(self):return Q(self.a+self.b,2*SCALE)
    def __add__(self,v):
        v=box(v);return Box.grid(self.a+v.a,self.b+v.b)
    __radd__=__add__
    def __neg__(self):return Box.grid(-self.b,-self.a)
    def __sub__(self,v):return self+(-box(v))
    def __rsub__(self,v):return box(v)+(-self)
    def __mul__(self,v):
        v=box(v)
        pts=self.a*v.a,self.a*v.b,self.b*v.a,self.b*v.b
        return Box.grid(min(pts)//SCALE,-((-max(pts))//SCALE))
    __rmul__=__mul__
    def __truediv__(self,v):
        v=box(v)
        assert v.a>0
        return self*Box.grid(SCALE*SCALE//v.b,-((-SCALE*SCALE)//v.a))
    def __rtruediv__(self,v):return box(v)/self
    def haszero(self):return self.a<=0<=self.b
    def fmt(self):return [self.a,self.b]
def box(a):return a if isinstance(a,Box)else Box(a)
def bound(a,r):return Box(a-r,a+r)
def value(c,t):
    y=Box(0)
    for a in reversed(c):y=y*t+a
    return y
def isolate(c,lo,hi):
    # Nur die Mittelpunktsrechnung wählt ein Zentrum. Endpunkte werden nach aussen geprüft.
    mid=[x.a+x.b for x in c]
    def s(i):
        a,b,d,e=mid
        return (((e*i+d*SCALE)*i+b*SCALE**2)*i+a*SCALE**3)>0
    p=lo*SCALE;q=hi*SCALE;left=s(p)
    assert left!=s(q)
    while q-p>1:
        y=(q+p)//2
        if s(y)==left:p=y
        else:q=y
    for j in range(60,9,-1):
        radius=10**(68-j)
        l=p-radius;h=q+radius
        f=value(c,Box.grid(l,l));g=value(c,Box.grid(h,h))
        if (f.a>0>g.b or g.a>0>f.b) and lo*SCALE<l<h<hi*SCALE:
            return Box.grid(l,h)
    raise ArithmeticError('Keine trennende Box')
def next_cell(t0,prev,parents,k,H,S,jump,last,drive):
    # parents gibt (bereits eingetretene Zeit, Anzahl strikter Zwischenereignisse, direkter Traeger).
    # H=k*m, last ist die hier eintreffende Endkraft k*m*b, sonst null.
    assert k.a>0 and (H-k).a>0 and S.a>0
    assert sum(role for _,_,role in parents)==1
    assert all(0<=r for _,r,_ in parents)
    C=[((1,-9,16,-8,0)[min(4,r)]+(jump if role else 0),Box(0)if role else t0-ti)
        for ti,r,role in parents]
    c0=sum(box(c)for c,x in C)
    c1=sum(c*x for c,x in C)
    c2=sum(c*x*x for c,x in C)
    # Betrag der Abweichung u - (w/S-1). d = neue Zeit minus Traegerzeit.
    d0=S*(19+c2)/(2*k);d1=S*c1/k;d2=S*c0/(2*k)
    u0=(H*prev+last+k*(d0+1))/(H-k)
    u1=k*(d1-1)/(H-k)
    u2=k*d2/(H-k)
    w0=S*(1+u0-d0);w1=S*(u1-d1);w2=S*(u2-d2)
    coeff=[k*(u0+1)-w0*c1+drive,k*(u1-1)-w0*c0-w1*c1,k*u2-w1*c0-w2*c1,-w2*c0]
    assert coeff[3].a>0
    roots=[isolate(coeff,a,b)for a,b in [(-5000,0),(0,2),(2,5000)]]
    weights=[value([w0,w1,w2],x)for x in roots]
    assert weights[2].b<0 or weights[2].a>SCALE
    dt=roots[1];u=value([u0,u1,u2],dt);w=weights[1];t=t0+dt
    assert w.a>0 and w.b<SCALE and all(t.a>time.b for time,_,_ in parents)
    # Ursprüngliche drei lokalen Gleichungen unabhängig mit sämtlichen Vorgängern.
    Cs=[(box((1,-9,16,-8,0)[min(4,r)])+(jump if role else 0),t-ti)for ti,r,role in parents]
    E=t-t0-1;R=w/S-1
    res=[-w*sum(c*d for c,d in Cs)+k*(u-E)+drive,
        -(19+sum(c*d*d for c,d in Cs))/2+k*(u-R)/S,
        H*(u-prev)-k*(u-E)-k*(u-R)-last]
    assert all(a.haszero()for a in res)
    return (t,w,u),dict(zeiten=[a.fmt() for a in roots],gewichte=[a.fmt()for a in weights],
        residual=[a.fmt()for a in res],werte=[a.fmt()for a in (t,w,u)])
