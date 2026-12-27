# SPDX-License-Identifier: Apache-2.0
"""N67. Outward rounded intervals for the N62 start, weights times 4096."""
from math import isqrt
from collections import Counter

S = 10**15
class I:
    def __init__(self,l,h=None):
        self.l, self.h = l, (l if h is None else h)
        assert self.l <= self.h
    def __add__(a,b):
        if type(b)==int: return I(a.l+b*S,a.h+b*S)
        return I(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __neg__(a): return I(-a.h,-a.l)
    def __sub__(a,b): return a+(-b)
    def __rsub__(a,b): return -a+b
    def __mul__(a,b):
        if type(b)==int: return I(a.l*b,a.h*b) if b>=0 else I(a.h*b,a.l*b)
        t=a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h
        return I(min(t)//S,-(-max(t)//S))
    __rmul__=__mul__
    def __truediv__(a,b):
        if type(b)==int: b=I(b*S)
        assert b.l>0
        return I(a.l*S//(b.h if a.l>0 else b.l),-((-a.h*S)//(b.l if a.h>0 else b.h)))
    def root(a): return I(isqrt(a.l*S),isqrt(a.h*S)+1)
    def __repr__(a):return str((a.l/S,a.h/S))
K=I(19*144**2*S)/(3528*35**2)
T=I(35*8*S)/144
def sq(x):return x*x

class Split(Exception):pass
def need(cond,n):
    if not cond: raise Split(n)

# g is ordered oldest first. p has the four open reactions.
def follow(n,g,p,trace):
    i,j,k=g
    u,v,z=i,i+j,i+j+k
    b=8*i-8*j+k
    W=531+K*(-9*sq(k)+16*sq(k+j)-8*sq(z))
    need(p[0].l>0,n)
    if b.l>=0 and W.h<=0:return
    if b.h<=0 and (8*z*W-p[0]).l>=0:return
    need(n<9,n)
    V=2*K*b
    U=531+K*(16*sq(u)-9*sq(v)+sq(z))
    need(U.l>0,n)
    disc=sq(U)-V*p[0]/2
    if disc.h<0:return
    need(disc.l>0,n)
    den=U+disc.root()
    roots=[p[0]/4/den]
    if V.h>0:
        # Large root. Its last gap h would make the next weight nonpositive
        # already at zero next gap if h>=256 and h>=20*(j+k).
        gap_min=den.l*S//(2*V.h)-z.h
        if gap_min<max(256*S,20*(j+k).h):
            need(V.l>0,n)
            roots.append(den/(2*V))
    for R in roots:
        gap=R-z
        if gap.h<=0:continue
        gap=I(max(gap.l,0),gap.h)
        w=p[0]/(8*R)
        need(w.h<4096*S,n)
        q=[p[1]+16*(R-u)*w,p[2]-9*(R-v)*w,p[3]+gap*w,b*w]
        trace[n]+=1
        follow(n+1,[j,k,gap],q,trace)

def check(r,s):
    x,y=1+r,1+r+s
    w1=531+K*(5+46*sq(1+T)-16*sq(1+4*T))
    w2=531+K*(sq(r)-45*sq(x)-16*sq(x+2*T))
    w3=531+K*(sq(s)-9*sq(r+s)+80*sq(y)-16*sq(y+T))
    for w in (w1,w2,w3):need(0<w.l<=w.h<4096*S,3)
    child=w1-9*x*w2+16*y*w3
    t=16-9*x+y
    U=531+K*(16-9*sq(x)+sq(y))
    V=2*K*t
    def f(z):return child-8*z*(U-z*(V+32*K*z))
    need(child.l>0 and f(I(5*S)).h<0 and f(I(20*S)).l>0,4)
    trace=Counter()
    for lo,hi,sign in [(0,5*S,-1),(5*S,20*S,1)]:
        def bisect(left):
            l,h=lo,hi
            for _ in range(17):
                m=(l+h)//2
                val=sign*f(I(m))
                if (val.h if left else val.l)<0:l=m
                else:h=m
            return l if left else h
        X=I(bisect(True),bisect(False))
        h=X-y
        need(h.l>0,4)
        w=child/(8*X)
        need(0<w.l<=w.h<4096*S,4)
        p=[r*w2-9*(r+s)*w3+16*(X-1)*w,
           -(r-45*x-16*(x+2*T))*w2+s*w3-9*(X-x)*w,
           -(s-9*(r+s)+80*y-16*(y+T))*w3+h*w,
           (32*X+t)*w]
        trace[4]+=1
        follow(5,[r,s,h],p,trace)
    return trace

def certify(m):
    leaves=Counter()
    def verify(a,b,w,k):
        if 147*a+87*b>248*S//10:return
        try: check(I(a,a+w),I(b,b+w))
        except Split as e:
            if k==12:raise ArithmeticError(a,b,w,e)
            for u in [a,a+w//2]:
                for v in [b,b+w//2]:verify(u,v,w//2,k+1)
        else:leaves[k]+=1
    for j in range(15): verify(m*S//50,j*S//50,S//50,0)
    return leaves

if __name__=='__main__':
    if not __debug__: raise RuntimeError("No optimisation")
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=5) as pool:
        for i,c in enumerate(pool.map(certify,range(9))): print(i,sorted(c.items()),flush=True)
    print('PASS N67 | 147r+87s <= 24.8 | no layer 9 in triangle')
