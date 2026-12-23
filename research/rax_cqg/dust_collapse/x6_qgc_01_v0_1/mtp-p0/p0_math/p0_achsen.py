#!/usr/bin/env python3
"""MTP-P0. Exact dyadic computations in Q(zeta_16), no imports from X6."""
from fractions import Fraction as Q
from functools import lru_cache
import json, sys

# Basis 1,w,...,w^7. w=exp(i*pi/8), w^8=-1. No floats in assertions.
class C:
    __slots__ = ('a',)
    def __init__(self, a):
        self.a = tuple(a) if isinstance(a, (tuple, list)) else (Q(a),)+(0,)*7
    def __eq__(self, b):
        return self.a == el(b).a
    def __neg__(self):
        return C(tuple(-x for x in self.a))
    def __add__(self,b):
        return C(tuple(x+y for x,y in zip(self.a,el(b).a)))
    __radd__=__add__
    def __sub__(self,b):
        return self + (-el(b))
    def __rsub__(self,b):
        return el(b)+(-self)
    def __mul__(self,b):
        z=[Q(0)]*8
        u=el(b).a
        for j,x in enumerate(self.a):
            if x:
                for k,y in enumerate(u):
                    if y:
                        t=j+k
                        z[t%8]+=x*y if t<8 else -x*y
        return C(z)
    __rmul__=__mul__
    def bar(self):
        return C((self.a[0],)+tuple(-x for x in self.a[:0:-1]))
    def show(self):
        # Rational plus coefficient of sqrt(2). Assertion guards this domain.
        a,b=self.a[0],self.a[2]
        assert self==a+b*(w(2)+w(-2))
        if not b:return str(a)
        return (str(a)+('+' if b>0 else '') if a else '')+str(b)+'*sqrt(2)'

def el(a):
    return a if isinstance(a,C) else C(a)
@lru_cache(None)
def w(k):
    t=[Q(0)]*8
    t[k%8]=Q(1 if k%16<8 else -1)
    return C(t)
half=Q(1,2)
i=w(4)
def cs(k):
    return (w(k)+w(-k))*half
def sn(k):
    return (w(k)-w(-k))*(-i)*half
def mat(a,b,c,d):
    return tuple(map(el,(a,b,c,d)))
def scale(c,M):
    return tuple(el(c)*x for x in M)
def add(A,B):
    return tuple(x+y for x,y in zip(A,B))
def mul(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return mat(a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def adj(M):
    a,b,c,d=M
    return mat(a.bar(),c.bar(),b.bar(),d.bar())
def conj(M):
    return tuple(x.bar() for x in M)
def out(U,r):
    return mul(mul(U,r),adj(U))
def back(U,O):
    return out(adj(U),O)
def tr(M):
    return M[0]+M[3]
def mean(O,r):
    return tr(mul(O,r))
def eigen(O,sign=1):
    return scale(half,add(I,scale(sign,O)))
def dephase(r):
    return mat(r[0],0,0,r[3])
I=mat(1,0,0,1)
X=mat(0,1,1,0)
Y=mat(0,-i,i,0)
Z=mat(1,0,0,-1)
F=mat(1,0,0,i)
H=scale(cs(2),mat(1,1,1,-1))
mix=scale(half,I)
plus=eigen(X)
circ=eigen(Y)
def D(k): # phi=k*45 deg
    return mat(1,0,0,w(2*k))
def U(k):
    return mul(H,D(k))
@lru_cache(None)
def h(k): # half-wave plate, k times 11.25 deg
    return mat(cs(k),sn(k),sn(k),-cs(k))
@lru_cache(None)
def q(k): # quarter-wave plate, k times 22.5 deg
    c,s=cs(k),sn(k)
    return mat(c*c+i*s*s,(1-i)*c*s,(1-i)*c*s,s*s+i*c*c)
def cond(T,port=1):
    # <port|T_B applied to B of (HV-VH)/sqrt(2).
    a,b=T[2*port:2*port+2]
    u,v=b,-a
    r=mat(u*u.bar(),u*v.bar(),v*u.bar(),v*v.bar())
    assert tr(r)==1 # actual herald probability = 1/2
    return r
def average(a,b):
    return scale(half,add(a,b))

def check():
    assert mul(F,F)==Z and h(2)==H and back(mul(H,D(-2)),Z)==Y
    assert back(h(-2),Z)==scale(-1,X)==out(F,Y)
    assert back(h(2),Z)==X and back(h(0),Z)==Z
    assert back(q(2),Z)==Y and back(q(-2),Z)==scale(-1,Y)
    for j in range(-4,5):
        r=cond(q(j))
        assert mean(X,r)==cs(2*j)*sn(2*j)
        assert mean(Y,r)==sn(2*j)
        assert mean(Z,r)==cs(2*j)*cs(2*j)
    assert cond(q(2))==circ and cond(q(-2))==eigen(Y,-1)
    assert cond(q(2),0)==eigen(Y,-1)
    assert cond(q(0),1)==eigen(Z) and cond(q(0),0)==eigen(Z,-1)
    assert average(cond(q(2)),cond(q(-2)))==mix
    assert average(cond(q(0),1),cond(q(0),0))==mix
    assert cond(mul(h(2),q(2)))==plus
    assert cond(mul(h(0),q(2)))==circ
    assert cond(mul(h(0),q(0)))==eigen(Z)
    assert cond(mul(h(4),q(0)))==eigen(Z,-1)
    assert average(cond(mul(h(0),q(0))),cond(mul(h(4),q(0))))==mix
    assert average(cond(mul(h(0),q(2))),cond(mul(h(0),q(-2))))==mix
    assert mean(Y,add(scale(Q(3,5),circ),scale(Q(2,5),eigen(Y,-1))))==Q(1,5)
    # Physical symmetric splitter. Two identical splitters give opposite Z counts.
    bs=scale(cs(2),mat(1,i,i,1))
    assert bs==mul(mul(F,H),F)
    rows=[]
    for k in range(8):
        J=mul(h(k),q(2)) # A with HB transferred for separate output analysis
        W=mul(h(k+2),q(2)) # A in the original analyser arrangement
        G=q(2-k) # single quarter-wave plate as state generator
        assert J==scale(w(2-k),mul(mul(F,U(k)),adj(F)))
        assert W==scale(w(-k),mul(F,U(k)))
        assert back(W,Z)==back(U(k),Z)
        assert back(mul(h(k+4),q(2)),Z)==back(U(k),Y)
        # Fixed sign reference, Z after H D(-pi/2) evaluates Y.
        assert back(mul(mul(H,D(-2)),U(k)),Z)==back(U(k),Y)
        assert mul(U(k),Z)==mul(X,U(k))
        assert out(G,circ)==out(adj(F),out(U(k),plus))
        assert out(G,mix)==mix
        assert back(G,I)==I and back(J,I)==I and back(W,I)==I
        theory=out(U(k),plus)
        ideal=out(J,circ)
        rev=out(mul(h(-k),q(2)),circ)
        lost=dephase(ideal)
        target=(cs(2*k),-sn(2*k))
        assert (mean(Z,theory),mean(Y,theory))==target
        assert (mean(Z,out(G,circ)),mean(X,out(G,circ)))==target
        assert (mean(Z,ideal),-mean(X,ideal))==target
        assert mean(Z,rev)==mean(Z,lost)==mean(Z,ideal)
        assert -mean(X,rev)==sn(2*k) and mean(X,lost)==0
        assert out(J,mix)==mix
        assert average(ideal,out(J,eigen(Y,-1)))==mix
        assert mean(Z,out(J,eigen(Z)))==0
        assert mean(X,out(J,eigen(Z)))==0
        assert mean(Y,out(J,eigen(Z)))==1
        assert (mean(Z,out(J,plus)), -mean(X,out(J,plus)))==(sn(2*k),cs(2*k))
        assert mean(Z,out(mul(mul(bs,D(k)),bs),eigen(Z)))==-target[0]
        # Folded test sees no output dephasing even when called "Y".
        fake=out(mul(h(k+4),q(2)),plus)
        assert mean(Z,dephase(fake))==mean(Z,fake)==target[1]
        # Two independent challenges with the relocated plate and one herald.
        arm_h=out(J,cond(q(0)))
        assert -mean(X,out(F,arm_h))==1 and -mean(X,dephase(arm_h))==0
        if k==2:
            for qb_sign in [1,-1]:
                probe=cond(q(qb_sign))
                assert out(J,probe)[0]==half+qb_sign*Q(1,4)
                assert out(mul(h(-k),q(2)),probe)[0]==half-qb_sign*Q(1,4)
        # All QWP signs and the prepared state conjugated together are invisible.
        assert cond(conj(q(2)))==conj(circ)
        for s in (0,-2):
            r=out(h(s),ideal)
            assert out(h(s),out(conj(J),cond(conj(q(2)))))==conj(r)
            assert mean(Z,r)==mean(Z,conj(r))
        # Reversed phase AND opposite Y analyser sign pass both tests.
        assert mean(Z,out(h(2),rev))==target[1]
        # Two port swaps together (herald and signal) mimic ideal plus for this test.
        wrong=out(J,cond(q(2),0))
        assert -mean(Z,wrong)==target[0] and mean(X,wrong)==target[1]
        # Coherent residual phase of pi/2 mimics output dephasing on this probe.
        hidden=out(F,ideal)
        assert mean(Z,hidden)==mean(Z,lost) and mean(X,hidden)==mean(X,lost)
        if k==2:
            assert tr(mul(hidden,hidden))==1 and tr(mul(lost,lost))==half
            assert absval(mean(Y,hidden))==1 and mean(Y,lost)==0
        if k<=4:
            rows.append([k*45, '%.2f'%(k*11.25), '%.2f'%(45-22.5*k),
                         theory[0].show(),target[1].show(),sn(2*k).show(),'0'])
    # Invariance of trace overlap under fixed input and output frame changes.
    ov=lambda A,B:absval(tr(mul(adj(A),B))*half)
    assert ov(q(2),q(-2))==ov(U(0),U(4))==0
    assert ov(q(2),q(0))+ov(q(0),q(-2))==1
    assert ov(U(0),U(2))+ov(U(2),U(4))==2*cs(2)!=1
    # Independent process challenge for single QWP candidate: same H input,
    # different expected output at phi=90 degrees.
    assert mean(Z,out(q(0),eigen(Z)))==1
    assert mean(Z,out(U(2),eigen(Z)))==0
    return {'status':'PASS','class':'exact_model_only','hardware':'NOT_RUN',
        'columns':['phi_deg','HA_after_move_deg','QA_state_only_deg',
                   'p0','Y','Y_reversed','Y_dephased'],'rows':rows}
def absval(z):
    # Exact magnitudes only for the few values used by the tests.
    for r in (el(0),el(half),cs(2),el(1)):
        if z*z.bar()==r*r:return r
    raise AssertionError('Unregistered magnitude')
if __name__=='__main__':
    if not __debug__:raise SystemExit('No -O')
    obj=check()
    if '--json' in sys.argv:print(json.dumps(obj,indent=2))
    else:
        print('PASS | Q(zeta_16) | 8 Phasen, 5 Referenzpunkte, 3 Varianten.')
        print('PASS | Herald, Mischung, Porttausch, Vorzeichen, versteckte Phase, Dephasierung.')
        print('PASS | HB umgesetzt. QB bei +22,5 / -22,5 Grad, phi=90 Grad, p0=3/4 oder 1/4.')
        print('PASS | H-Eingang. Versteckte Viertelphase gegen Dephasierung, Y=1 oder 0.')
        print(*obj['columns'],sep=' | ')
        for row in obj['rows']:print(*row,sep=' | ')
        print('Analytische Modellrechnung. Hardware NOT_RUN. P3 HOLD.')
