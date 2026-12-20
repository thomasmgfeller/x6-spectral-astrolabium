# SPDX-License-Identifier: Apache-2.0
"""Intervallzeuge. Determinante direkt per Leibniz, zusätzlich geschlossene Formel.
Zeitpunkte über pi definiert. Sinus und Kosinus der vier Endphasen sind exakt.
"""
from fractions import Fraction as Q
from itertools import permutations
from math import factorial

class I:
    def __init__(self,a,b=None):
        self.l=Q(a)
        self.h=Q(b) if b is not None else Q(a)
        assert self.l<=self.h
    def __add__(self,b):
        b=cast(b)
        return I(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,b):return self+(-cast(b))
    def __rsub__(self,b):return cast(b)+(-self)
    def __mul__(self,b):
        b=cast(b)
        if self.l==self.h==0 or b.l==b.h==0:return I(0)
        x=[u*v for u in (self.l,self.h) for v in (b.l,b.h)]
        return I(min(x),max(x))
    __rmul__=__mul__
    def __pow__(self,k):
        assert k>=0
        a=I(1)
        for _ in range(k):a=a*self
        return a
    def __truediv__(self,k):return self*Q(1,k)
    def out(self,n=20):
        m=10**n
        return [Q((self.l*m)//1,m),Q(-((-self.h*m)//1),m)]
    def short(self):return I(*self.out(25))

def cast(a):return a if isinstance(a,I) else I(a)
def atan_inv(x):
    f=lambda k:Q((-1)**k,(2*k+1)*x**(2*k+1))
    a=sum(f(k) for k in range(24))
    return I(a,a+f(24))

pi=(16*atan_inv(5)-4*atan_inv(239)).short()
assert Q('3.14159')<pi.l<pi.h<Q('3.14160')
def sine7():
    # 0<7-2pi<1. Alternating series with adjacent truncations.
    x=7-2*pi
    assert 0<x.l<x.h<1
    part=sum(Q((-1)**n,factorial(2*n+1))*x**(2*n+1) for n in range(12))
    return I(part.l,(part+x**25/factorial(25)).h).short()

def h(x):
    return (x**4*(35+x*(-84+x*(70-20*x)))).short()
def hp(x):return (140*x**3*(1-x)**3).short()

def det(cols):
    ans=I(0)
    for p in permutations(range(len(cols))):
        sign=(-1)**sum(i>j for k,i in enumerate(p) for j in p[k+1:])
        value=I(sign)
        for col,i in zip(cols,p):
            value=value*col[i]
            if value.l==value.h==0:break
        ans+=value
    return ans

def rank(second,c):
    # (y,p_y,d,p_d,r,p_r) at 3+ or 8+, measured in the attached work axes.
    # In the second window a fixed small prior impulse gives D != 0.
    b=Q(1,4) if second else Q(1)
    P=Q(1,128)
    h0=h(I(Q(1,8)))
    d0=-2*b*P*h0*sine7()
    cols=[[32,1,0,0,0,0],[16,1,0,0,0,0]]
    for i,(u,sn,cs) in enumerate([(pi/4,0,1),(pi/8,0,-1),(pi/16,1,0),(I(0),0,1)]):
        H=h(1-u)
        if second:
            # Third time: sin(7-pi/2) enclosed by [-1,1]. The minor
            # multiplying this entry vanishes because of the endpoint phase.
            dist=[d0,-d0,2*b*P*h0*I(-1,1),d0][i]
            y=I(1)
        else:
            dist=I(1)  # factor out c1 from both clock rows before interval evaluation
            y=1-H
        z=-b*hp(1-u)*dist
        cols.append([16*u*y,y,-2*b*H*sn,-b*H*cs,z*u/4,z])
    a=det(cols)*(1 if second else c**2)
    value=-a if a.h<0 else a
    expr=pi*b**4*h(1-pi/16)*hp(1-pi/4)*hp(1-pi/8)*(d0 if second else c)**2
    assert value.l>0 and max(value.l,expr.l)<=min(value.h,expr.h)
    bad=det(cols[:4]+[cols[-1]]*2)
    assert bad.l==bad.h==0
    return dict(Det_Betrag=value.out(),Formel=expr.out(),Rang=6,
                Negativkontrolle='Viertelperiode durch Endtreffer ersetzt. Determinante null.')

def run(g):
    c=I(*g['c1'])
    a,b=rank(False,c),rank(True,c)
    # Two impulses in the new window. Until the second hit the wall is inactive.
    P,T=Q(1,16),Q(7,16)
    H=h(I(Q(1,4)))
    assert H.l==H.h==Q(289,4096)
    D=-P*H/2
    v=I(Q(1,4))+pi/16
    assert Q(9,40)+pi.h/16<Q(1,2)
    jump=-T*hp(v)*D/16
    assert jump.l>0 and P+T==Q(1,2)
    # A weak first hit can reduce total mechanical energy.
    small=Q(1,65536)
    t=Q(35,16)*c
    work=-small*t+small**2*(4+t**2/8)
    assert work.h<0
    return dict(pi=pi.out(),sin7=sine7().out(),Erstes_Fenster=a,Zweites_Fenster=b,
                Arbeit_bei_kleinem_Erststoss=work.out(),
                D_vor_zweitem_Stoss=D.out(),Sprung_der_Zeigergeschwindigkeit=jump.out())

