# SPDX-License-Identifier: Apache-2.0
"""Unabhängige erste Ableitung des Potentials über rationale Dualzahlen.

Lokale orthonormale Koordinaten der beiden Richtungen. Je eine tangentiale
Ableitung pro Unterraum genügt durch Linearität und Rotationssymmetrie.
Die Nullstellenwerte der F sind null, ihre partiellen Ableitungen NICHT.
"""
from fractions import Fraction as Q
from itertools import product
from math import factorial

class Dual:
    __slots__=('v','d')
    def __init__(self,v,d=0):
        self.v,self.d=Q(v),Q(d)
    def __add__(self,y):
        y=dual(y)
        return Dual(self.v+y.v,self.d+y.d)
    __radd__=__add__
    def __neg__(self):
        return Dual(-self.v,-self.d)
    def __sub__(self,y):
        return self+(-y)
    def __rsub__(self,y):
        return y+(-self)
    def __mul__(self,y):
        y=dual(y)
        return Dual(self.v*y.v,self.d*y.v+self.v*y.d)
    __rmul__=__mul__
    def __truediv__(self,y):
        y=dual(y)
        return Dual(self.v/y.v,(self.d*y.v-self.v*y.d)/(y.v*y.v))
    def __rtruediv__(self,y):
        return dual(y)/self
    def __pow__(self,k):
        assert isinstance(k,int) and k>0
        return Dual(self.v**k,k*(self.v**(k-1))*self.d)

def dual(x):
    return x if isinstance(x,Dual) else Dual(x)

def norm2(x):
    return sum(t*t for t in x)

def profile(x,k):
    return sum(Q(factorial(j),factorial(j-k))*c*x**(j-k)
               for j,c in enumerate([35,-84,70,-20],4))

def run():
    R=Q(11,5)
    levels=(Q(1,64),Q(1,32))
    n=0
    for leg,(e1,e2),v in product(range(3),product(levels,repeat=2),
                                  (Q(0),Q(1,5),Q(1,2),Q(4,5),Q(1))):
        z=int(leg!=0)
        for key in ('s','F1','F2','P','Q','u0','u1','u2','u3','eta1','eta2','w1','w2'):
            def var(value,name):
                return Dual(value,int(name==key))
            x=var(v,'s')
            g,d,dd=[profile(x,i) for i in range(3)]
            c=g+dd/256
            b=2*c-g
            h=c*b
            h1,h2=[(h,0),(1,0),(1,h)][leg]
            # Abstract tangent directions; the absent P has no derivative.
            P=(z,z*var(0,'P'),0,0)
            Y=(0,0,1,var(0,'Q'))
            a=[R*((1-c)*p+c*q) for p,q in zip(P,Y)]
            t=[R*((1-g)*p+g*q)/2 for p,q in zip(P,Y)]
            B=[ai-ti for ai,ti in zip(a,t)]
            u=[var(ti.v,'u'+str(i)) for i,ti in enumerate(t)]
            F1,F2=var(0,'F1'),var(0,'F2')
            m1,m2=var(e1,'eta1'),var(e2,'eta2')
            w1,w2=var(dual(h1).v*e1,'w1'),var(dual(h2).v*e2,'w2')
            if leg==0:
                X=[c*(R-m1*F1/(2*R))*q for q in Y]
            else:
                H=h1*m1*F1+h2*m2*F2
                X=[ai-bi*H/(4*norm2(B)) for ai,bi in zip(a,B)]
            V=R*R/2-R*R/4*(b*b+g*g+z*((1-b)**2+(1-g)**2)+(1+z)*d*d/128)
            U=(w1*F1+w2*F2)/2+norm2([i-j for i,j in zip(X,u)])+norm2(u)+V
            expected=0
            if key.startswith('u'):
                i=int(key[-1])
                expected=-R*dd.v*dual(Y[i]-P[i]).v/128
            assert U.d==expected,(leg,v,key)
            assert U.v+Q(1,2)+(1+z)*(R*d.v/2)**2/128==Q(73,25)
            n+=1
    # Transverse perturbation at first readout. Work and derivative.
    trials=[]
    for eta,e in product(levels,(Q(-1,1000),Q(1,1000))):
        # Tangent direction gives D f_18=-1 and D F=0.
        # The unperturbed first derivative is zero by normalization.
        delta=Dual(e)
        dX18=Dual(0,-eta)
        change=2*delta*delta-2*delta*dX18
        assert change.v==2*e*e and change.d==2*e*eta!=0
        trials.append([str(x) for x in (eta,e,change.v,change.d)])
    assert n==780
    return dict(Partielle_Ableitungen=n,Stellen_pro_Stufe=5,
                Variationen=['eta','epsilon','Delta_U','D_U'],Querstoerungen=trials)
