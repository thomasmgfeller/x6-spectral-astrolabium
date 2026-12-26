# SPDX-License-Identifier: Apache-2.0
"""Closed intervals with integer endpoints in units of 2**-2048."""
from math import isqrt
from itertools import combinations
from collections import defaultdict
S=1<<2048

class I:
    def __init__(self,a,b=None):
        if b is None: a=b=a*S
        self.l,self.h=a,b
        assert a<=b
    def __neg__(self): return I(-self.h,-self.l)
    def __add__(self,x):
        x=box(x)
        return I(self.l+x.l,self.h+x.h)
    __radd__=__add__
    def __sub__(self,x): return self+-x
    def __rsub__(self,x): return -self+x
    def __mul__(self,x):
        if isinstance(x,int):
            return I(self.l*x,self.h*x) if x>=0 else (-self)*(-x)
        v=(self.l*x.l,self.l*x.h,self.h*x.l,self.h*x.h)
        return I(min(v)>>2048,-((-max(v))>>2048))
    __rmul__=__mul__
    def __truediv__(self,x):
        if isinstance(x,int):
            assert x>0
            return I(self.l//x,-((-self.h)//x))
        if x.h<0: return (-self)/(-x)
        assert x.l>0
        return self*I(S*S//x.h,-((-S*S)//x.l))
    def sqrt(self):
        assert self.l>0
        return I(isqrt(self.l*S),isqrt(self.h*S)+1)
    def zero(self):
        assert self.l<=0<=self.h and (self.h-self.l)*10**30<S
    def pair(self): return self.l,self.h
    def norm(self): return max(abs(self.l),abs(self.h))

def box(x): return x if isinstance(x,I) else I(x)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def seed(j,i=-1,e=0):
    t=[I(h)+(I(1 if e>0 else -1)/10**abs(e) if i==h else 0) for h in range(4)]
    p=[I(h)/8+I(v)/10000 for h,v in zip((32,-16,2,1),[(0,)*4,(1,-1,0,0),(0,0,1,0)][j])]
    return t,p

def advance(t,p,k):
    c=(-8,16,-9,1)
    a=[x-t[0] for x in t]
    B=dot(c,a)
    C=(19+dot(c,[v*v for v in a]))/2
    if k:
        if B.h<=0: return 'B'
        assert B.l>0
        A=C+k//8
        disc=A*A-k*B*p[0]/2
        if disc.h<=0: return 'disc'
        d=(A-disc.sqrt())/(2*B)
    else:
        d=C/B
    gap=d-a[3]
    if gap.h<=0: return 'order'
    assert gap.l>0
    w=p[0]/(8*d)
    if w.h<=0 or w.l>=S: return 'weight'
    assert w.l>0 and w.h<S
    y=t[0]+d
    r=[m*w*(y-x) for m,x in zip(c,t)]
    u=t[1:]+[y]
    q=[p[i]+r[i] for i in (1,2,3)]+[B*w]
    (19+dot(c,[(y-x)*(y-x) for x in t])-2*k*(w-I(1)/8)).zero()
    (p[0]+r[0]).zero()
    (sum(q)-sum(p)).zero()
    (dot(u,q)-dot(t,p)-19*w+2*k*w*(w-I(1)/8)).zero()
    return u,q,w

def run(j,i,e,k):
    T,P=seed(j,i,e)
    p=P
    W=[]
    err=max((T[h+1]-T[h]-1).norm() for h in range(3))
    dev=0
    stop='limit'
    for n in range(128):
        out=advance(T[-4:],p,k)
        if isinstance(out,str):
            stop=out
            break
        u,p,w=out
        W.append(w)
        T.append(u[3])
        # Independent old-site sum by lag. All later columns have zero coefficient here.
        c=(0,1,-9,16,-8)
        residual=P[n] if n<4 else -W[n-4]*sum(c[h]*(T[n]-T[n-h]) for h in range(1,5))
        for r in range(max(n+1,4),n+5):
            residual+=c[r-n]*W[r-4]*(T[r]-T[n])
        residual.zero()
        err=max(err,(T[-1]-T[-2]-1).norm())
        dev=max(dev,(w-I(1)/8).norm())
    return len(W),stop,err,dev

def bound(x): return (x*10**9+S-1)//S
for k in (0,2048):
    for h in (0,2,4,6):
        logs=defaultdict(list)
        for j in range(3):
            for i,e in ([(-1,0)] if not h else [(i,e) for i in range(4) for e in (-h,h)]):
                n,stop,err,dev=run(j,i,e,k)
                logs[stop].append((n,err,dev))
                print(k,j,i,e,n,stop,bound(err),bound(dev))
                if k==0 and j==0 and h: assert stop=='order' and 1<=n<=8
        for cause,rows in sorted(logs.items()):
            n,x,y=zip(*rows)
            print('summary',k,h,cause,len(rows),min(n),max(n),sum(n),bound(max(x)),bound(max(y)))

def interleave(labels):
    states={}
    for chosen in combinations(range(8),4):
        z=dict(zip(labels,(seed(1,0,4),seed(2,3,-4))))
        index=[0,0]
        for r in range(8):
            i=int(r not in chosen)
            name=labels[i]
            u,q,_=advance(*z[name],2048)
            z[name]=(u,q)
            index[i]+=1
            data=[x.pair() for label in labels for row in z[label] for x in row]
            assert states.setdefault(tuple(index),data)==data
    assert len(states)==24
    return states
assert interleave((1,2))==interleave((81,-9))
print('PASS N45 | 2 x 70 interleavings | 24 nonempty prefixes | prescribed chains')
