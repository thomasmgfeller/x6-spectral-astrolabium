# SPDX-License-Identifier: Apache-2.0
"""Held out test defined by commit 194586ab67d6c36c29fb58918924807b721d58ac."""
from decimal import Decimal as D, localcontext
from pathlib import Path
import runpy

matrices=runpy.run_path(str(Path(__file__).resolve().parents[1]/"n57/test.py"))["matrices"]
cases={'ref':[0]*9,'A':[7,-5,2,-3,9,1,-8,4,-6],'B':[-11,6,3,8,-7,-2,12,-4,5]}
C=(1,-9,16,-8)
ref=D('85.658828888435')
norm=lambda v:max(map(abs,v))

def incoming(children,t):
    k=len(t)
    pairs=list(zip(C,t[::-1]))
    if k<4:
        pairs.extend((C[k],u) for u in children)
        for n in [1,1,2,2,2,2]:
            pairs.extend(zip(C[n+k:],map(D,[56,48,32])))
    return pairs

def strand(z,H):
    m=sum(z)/5
    start=incoming(z,[])
    d=sum(c*t for c,t in start)/sum(c for c,t in start)-m
    t=[m+d,m+2*d,m+3*d]
    assert max(z)<t[0]<t[1]<t[2]
    def coeff(k):
        q=incoming(z,t[:k])
        return (H*sum(c for c,u in q)/4096,-2*H*sum(c*u for c,u in q)/4096,
                (531+H*sum(c*u*u for c,u in q))/4096)
    def w(k,x):
        a,b,c=coeff(k)
        return (a*x+b)*x+c
    weights=[w(k,v) for k,v in enumerate(t)]
    assert all(0<x<1 for x in weights)
    A=sum(c*y for c,y in zip(C,weights))
    L=sum(c*y*v for c,y,v in zip(C,weights,t))
    a,b,c=coeff(3)
    def contributions(u):
        y=(a*u+b)*u+c
        assert u>t[2] and 0<y<1
        return [L-A*x-8*y*(u-x) for x in z]
    # Mean closure at the first simple zero near the early synchronous solution
    lo,hi=m+5*d,m+6*d
    assert sum(contributions(lo))>0>sum(contributions(hi))
    for _ in range(160):
        mid=(lo+hi)/2
        if sum(contributions(mid))>0:lo=mid
        else:hi=mid
    return t,contributions,(lo+hi)/2

def tree(z,t,H):
    # Reconstruct the gradient of the oldest open clock at every node.
    def w(history,u):
        return (531+H*sum(c*(u-v)**2 for c,v in incoming(z,history)))/4096
    def extend(h):
        i=len(h)-4
        v=h[i]
        p=-w(h[:i],v)*sum(c*(v-r) for c,r in incoming(z,h[:i]))
        p+=sum(c*w(h[:j],h[j])*(h[j]-v) for j,c in enumerate(C[:3],i+1))
        b=w(h,v)
        a=-2*H*sum(c*r for c,r in incoming(z,h))/4096
        disc=b*b+a*p/2
        assert min(abs(a),abs(disc))>D('1e-20')
        if disc<0:return []
        out=[]
        for u in sorted(v+(-b+s*disc.sqrt())/(2*a) for s in [-1,1]):
            y=w(h,u)
            assert abs(p-8*y*(u-v))<D('1e-40')
            assert min(abs(y),abs(1-y),abs(u-h[-1]))>D('1e-20')
            if 0<y<1 and u>h[-1]:out.append(h+[u])
        return out
    five=extend(t)
    assert len(five)==2 and 88<five[0][-1]<89
    assert not extend(five[1])
    paths=five
    for count in [1,2,0]:
        paths=[k for h in paths for k in extend(h)]
        assert len(paths)==count
    return five[0][-1]

def trial(groups,q,pattern):
    H=D(19)/3528
    kids=[64+D(v)/100000 for v in cases[pattern]]
    z=[[kids[i] for i in g] for g in groups]
    s=[strand(k,H) for k in z]
    def residual(us):
        R=[D(0)]*9
        for g,(_,con,_),u in zip(groups,s,us):
            for i,v in zip(g,con(u)):R[i]+=v
        return R
    loc=norm(residual([r for _,_,r in s]))
    if pattern=='ref':assert loc<D('1e-30')
    else:assert loc>D('1e-6')
    a=[D(0)]*9
    for n in range(31):
        us=[ref+sum(c*x for c,x in zip(row,a)) for row in q]
        R=residual(us)
        if norm(R)<D('1e-30'):break
        a=[x+y/D('.558') for x,y in zip(a,R)]
    else:raise ArithmeticError("30 updates exceeded")
    movement=norm([u-ref for u in us])
    assert movement<D('.05')
    wrong=norm(residual([us[0]+D('.01')]+us[1:]))
    assert wrong>D('1e-4')
    five=[tree(k,t+[u],H) for k,(t,_,_),u in zip(z,s,us)]
    return n,[loc,norm(R),movement,wrong,min(us),max(us),min(five),max(five)]

def run(prec):
    with localcontext() as ctx:
        ctx.prec=prec
        for i,(g,Q,det) in enumerate(matrices(),1):
            q=[[D(v.numerator)/v.denominator for v in row] for row in Q]
            for name in cases:
                n,v=trial(g,q,name)
                yield (i,name,len(g),n),v

print('class pattern groups updates local residual shift control u4min u4max early5min early5max')
for (k,x),(l,y) in zip(run(72),run(104),strict=True):
    assert k==l and norm([a-b for a,b in zip(x,y)])<D('1e-55')
    print(*k,*['0' if abs(a)<D('1e-40') else f'{a:.12g}' for a in x])
assert k[:2]==(9,'B')
print('PASS N60 | collective 18/18 | paths per strand 2 1 2 0 | 72 and 104 digits')
