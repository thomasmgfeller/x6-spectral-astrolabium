# SPDX-License-Identifier: Apache-2.0
"""Nach aussen gerundete Intervalle. Alle inneren Grenzen sind Ganzzahlen in 10^-72."""
from fractions import Fraction as Q
from math import isqrt
B=10**72
class Offen(ArithmeticError):pass
def require(p,why):
    if not p:raise Offen(why)
class I:
    __slots__='a','b'
    def __init__(self,a,b):
        assert type(a)==type(b)==int and a<=b
        self.a=a;self.b=b
    def __add__(self,y):
        if isinstance(y,int):y=num(y)
        if not isinstance(y,I):return NotImplemented
        return I(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __neg__(self):return I(-self.b,-self.a)
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        if isinstance(y,int):return I(self.a*y,self.b*y) if y>=0 else I(self.b*y,self.a*y)
        if not isinstance(y,I):return NotImplemented
        a,b=self.a,self.b;c,d=y.a,y.b
        p=a*c;q=a*d;r=b*c;s=b*d
        return I(min(p,q,r,s)//B,-(-max(p,q,r,s)//B))
    __rmul__=__mul__
    def __truediv__(self,y):
        if isinstance(y,int):y=num(y)
        if not isinstance(y,I):return NotImplemented
        require(not y.zero(),'Nenner')
        return self*I(B*B//y.b,-(-B*B//y.a))
    def __rtruediv__(self,y):return num(y)/self
    def mid(self):return (self.a+self.b)//2
    def zero(self):return self.a<=0<=self.b
    def norm(self):return max(-self.a,self.b)
    def width(self):return self.b-self.a
    def meet(self,y):
        a=max(self.a,y.a);b=min(self.b,y.b)
        return I(a,b)if a<=b else None
    def sqrt(self):
        require(self.a>=0,'Diskriminante')
        return I(isqrt(self.a*B),isqrt(self.b*B)+1)
    def pack(self,d=48):
        factor=10**(72-d)
        return [self.a//factor,-(-self.b//factor)]
    def __repr__(self):return f'[{self.a/B:.10g}, {self.b/B:.10g}]'
def pt(x):return I(x,x)
def num(q):
    if isinstance(q,I):return q
    if isinstance(q,int):return pt(q*B)
    z=Q(q)*B
    return I(z.numerator//z.denominator,-(-z.numerator//z.denominator))
def span(it):
    vals=list(it)
    return I(min(y.a for y in vals),max(y.b for y in vals))
ZERO=num(0);ONE=num(1)
def approx_inv(M):
    n=len(M)
    a=[[v.mid()for v in row]+[B*int(i==j)for j in range(n)] for i,row in enumerate(M)]
    for i in range(n):
        j=max(range(i,n),key=lambda k:abs(a[k][i]))
        a[i],a[j]=a[j],a[i]
        p=a[i][i];require(p,'Rang')
        row=[(x*B)//p for x in a[i]]
        a[i]=row
        for k in range(n):
            if k!=i and a[k][i]:
                m=a[k][i]
                a[k]=[y-m*x//B for x,y in zip(row,a[k])]
    return [r[n:]for r in a]
def prod(r,v):
    lo=hi=0
    for x,y in zip(r,v,strict=True):
        if x>=0:lo+=x*y.a;hi+=x*y.b
        else:lo+=x*y.b;hi+=x*y.a
    return I(lo//B,-(-hi//B))
def affine(M,b,free):
    """Einschluss der Geraden M_ohne y = b - M_frei x."""
    A=[row[:free]+row[free+1:]for row in M];n=len(A)
    assert all(len(row)==n for row in A)
    R=approx_inv(A)
    err=[[num(int(i==j))-prod(r,col)for j,col in enumerate(zip(*A))]for i,r in enumerate(R)]
    delta=max(sum(v.norm()for v in row)for row in err)
    require(delta<B,'Rang nicht gesichert')
    def solve(v,f):
        y=[sum(u*t.mid()for u,t in zip(r,v))//B for r in R]
        z=[h-prod(y,row)for row,h in zip(A,v)]
        dz=[prod(r,z)for r in R]
        bound=max(d.norm()for d in dz)
        full=-(-bound*B//(B-delta))
        rem=[I(-full,full)]*n
        for _ in range(3):
            rem=[d+sum((a*u for a,u in zip(row,rem)if a.a or a.b),ZERO)for d,row in zip(dz,err)]
        x=[pt(v)+d for v,d in zip(y,rem)]
        x.insert(free,num(f))
        return x
    return solve(b,0),solve([-row[free]for row in M],1),delta

