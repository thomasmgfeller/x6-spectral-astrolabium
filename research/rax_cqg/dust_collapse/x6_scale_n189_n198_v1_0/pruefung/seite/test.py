# SPDX-License-Identifier: Apache-2.0
"""Rationale Schranken und Dreieckskonstruktion ab Stand 78."""
from fractions import Fraction as Q
from itertools import product

class I:
    def __init__(self,a,b=None):
        self.l,self.h=(a.l,a.h) if isinstance(a,I) else (Q(a),Q(a if b is None else b))
        assert self.l<=self.h
    def __add__(self,v):
        v=I(v)
        return I(self.l+v.l,self.h+v.h)
    __radd__=__add__
    def __neg__(self):
        return I(-self.h,-self.l)
    def __sub__(self,v):
        return self+(-v)
    def __rsub__(self,v):
        return -self+v
    def __mul__(self,v):
        v=I(v)
        z=[s*t for s in (self.l,self.h) for t in (v.l,v.h)]
        return I(min(z),max(z))
    __rmul__=__mul__
    def __str__(self):
        m=10**10
        return f'[{self.l*m//1},{-((-self.h*m)//1)}]/10^10'

def root(f,a,b,n):
    a,b=Q(a),Q(b)
    assert I(f(a)).h<0<I(f(b)).l
    for _ in range(n):
        t=(a+b)/2
        r=I(f(t))
        if r.h<0:
            a=t
        else:
            assert r.l>0
            b=t
    return I(a,b)

x,t=Q(1,64),Q(1,4)
B=4096*Q(137,1062)
V=Q(37,2)-12*x-x*x
def W(y):
    return Q(201,2)+x*x+(64-2*x)*y+8*y*y
y=root(lambda u:9*u*W(u)-45-x*V,x,t,180)
assert Q('.04855')<y.l<y.h<Q('.04856')
def parts(a,b):
    c=[1,-9,16,-8]+[0]*6
    return [(c[k-i],s) for k in (a,b) for i,s in enumerate((0,x,y),1) if i<=k]+[
        (2*c[a+b+i],-3-i) for i in range(3)]

def M(a,b,u):
    return I(Q(137,2))+sum(k*(u-s)*(u-s) for k,s in parts(a,b))

H=M(3,3,t)
E=16*t*H
F=V*(6+x)+W(y)*(y-x)-9*(t-x)*H
G=-W(y)*(32-x+8*y)+(t-y)*H
D=3*E+2*F+G
L=E+9*F+65*G
print('78',E,F,G,D,L)
assert -3341<G.l<G.h<-Q('3340.62') and F.h<-33 and L.h<-217161
assert (-F-9*G).l>30098
assert (2*(E+Q('10.6')*F+Q('77.8')*G)).h<-519800
allowed=[]
u=Q('1.25')
for a,b in product(range(4),repeat=2):
    if a+b==0:
        continue
    A=sum(k for k,s in parts(a,b))
    P=I(sum(-2*k*s for k,s in parts(a,b)))
    C=M(a,b,0)
    m=M(a,b,u)
    print(a,b,A,P,C,m)
    if 0<m.l<=m.h<B:
        allowed.append((a,b))
        assert C.l>0
        if A>=0:
            assert P.l>0
        else:
            assert P.h<0
    else:
        assert A<0 and P.h<0 and C.h<0
assert len(allowed)==11
d=D+(31*u+18*x-y)*M(3,3,u)
assert 1090<d.l<d.h<1091
print('D gg',d)
for a,b,end in [(1,1,'3.412'),(0,2,'4.337'),(3,3,'6'),(0,1,'2'),(2,2,'3')]:
    m=M(a,b,Q(end))
    assert m.h<0 if (a,b) in [(0,1),(2,2)] else m.l>B
    if (a,b)==(2,2):
        assert M(a,b,0).h<69
assert Q('3.412')*B<1803 and Q('4.322')*B<2284
assert Q('4.337')-x<Q('4.322') and 6*B<3340
assert 2*119*1803+6682>2*217161>2*118*1803+6682
assert 23*2284+6682<2*30098
assert 13*2284<30098
for a in [119,120]:
    assert a*1803<217161
    assert 2*(217161+30098)>3606*a+2284*(147-a-3)+6682
assert 2*217161+9*x*53514/Q('4.322')+(65*y.l-81*x)*6680/Q('44.5')>121*3606
assert (Q('1.6')*Q('4.337')-Q('10.6')*x)*B<3606
assert 144*3606<519800
assert 2*B<1803 and 2*3*69==414
assert 23*2284+414<53514 and 26*2284<2*30098
assert 3341+(y.h-x)*B<3359 and 11*2284+3359<30098
assert (65*y.l-81*x)>y.h and 9*(y.l-x)>y.h-x
assert (Q('95.4')*x-Q('77.8')*y.l)<0
assert 2*Q('1.6')*3*69<3606
assert 2*217161+9*x*53514/Q('4.322')+(65*y.l-81*x)*6680/Q('44.5')>436346
print('minimum exact >=148, mean >519800/3606, maximum in support >=145')
r=root(lambda u:G+(u-y)*M(2,3,u),44,'44.5',130)
R=M(2,3,r)
s=root(lambda u:F+12*(u-x)*M(0,2,u)-8*(r-x)*R,'4.28','4.30',90)
S=M(0,2,s)
v=root(lambda u:E+122*u*M(1,1,u)-108*s*S+7*r*R,'3.39','3.411',60)
U=M(1,1,v)
for tag,clock,m in [('fg',r,R),('0f',s,S),('ee',v,U)]:
    assert 0<m.l<=m.h<B
    print(tag,clock,m)
for val in [E+122*v*U-108*s*S+7*r*R,F+12*(s-x)*S-8*(r-x)*R,G+(r-y)*R]:
    assert -Q(1,10**11)<val.l<0<val.h<Q(1,10**11)
print('PASS 122+24+2=148')

# Scharfe maximale Zahl für die konvexe Mischung der Direktanschlüsse.
def divide(n,d):
    assert d.l>0
    return n*I(1/d.h,1/d.l)
r,s,v=Q(1000),Q('4.33'),Q('3.41')
R,S,U=M(2,3,r),M(0,2,s),M(1,1,v)
for m in (R,S,U):
    assert 0<m.l<=m.h<B
a=divide(-G,(r-y)*R)
b=divide(8*(r-x)*R*a-F,(s-x)*S)
c=divide(9*s*S*b-E-7*r*R*a,v*U)
total=2*a+2*b+c
assert min(a.l,b.l,c.l)>0 and 144<total.l<=total.h<145
for tag,clock,m,count in [('fg',r,R,a),('0f',s,S,b),('ee',v,U,c)]:
    print('mix',tag,clock,m,count)
print('expected',total,'P78',1-Q(1,145)*total)
for val in (E+v*U*c-9*s*S*b+7*r*R*a,F+(s-x)*S*b-8*(r-x)*R*a,G+(r-y)*R*a):
    assert -Q(1,10**11)<val.l<=0<=val.h<Q(1,10**11)
print('PASS minimum maximum in support = 145')
