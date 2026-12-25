# SPDX-License-Identifier: Apache-2.0
"""Seven-site variational control. Fractions only, root enclosure by bisection."""
from fractions import Fraction as Q
from itertools import combinations
if not __debug__:
    raise SystemExit('Please run without -O')
P=(1,2,3)
u=Q(1,8)
def kernel(ps):
    edges={(0,p) for p in P}|{(p,4) for p in ps}|{(4,5),(5,6)}|{(p,6) for p in P}
    while True:
        d=edges|{(i,j) for i,k in edges for l,j in edges if l==k}
        if edges==d: break
        edges=d
    assert all(i<j for i,j in edges)
    return {(i,j):(1,-9,16,-8,0,0)[sum((i,h) in edges and (h,j) in edges for h in range(7))]
            for i,j in sorted(edges)}

def fields(c,x):
    t=(0,1,1,1,1+x,2,3)
    F=[Q(19)]*7
    for (i,j),v in c.items():
        F[j]+=v*(t[j]-t[i])**2
    return F

def study(ps):
    c=kernel(ps)
    k=len(ps)
    G=7-sum(c.values())
    b=(0,-9,16,-8)[k]
    for x in (Q(0),Q(1,2),Q(1)):
        assert fields(c,x)[4]==19+k*x*x+b*(1+x)**2
    if k==2:
        assert b>0
        return None
    assert k+b<0 and b<0
    l,h=Q(0),Q(1)
    for _ in range(110):
        x=(l+h)/2
        if fields(c,x)[4]>0: l=x
        else: h=x
    assert fields(c,l)[4]>=0>=fields(c,h)[4] and 0<l<h<1
    fl,fh=fields(c,l),fields(c,h)
    # F6 increases, F5 decreases on [0,1].
    assert fl[5]>fh[5] and fl[6]<fh[6]
    for m in [Q(i,100) for i in range(1,26)]:
        # J4 = u(1-x) - 9m(2-x) - w4*(b+(k+b)x).
        ends=[]
        for x in (l,h):
            w=(u*(1-x)-9*m*(2-x))/(b+(k+b)*x)
            assert 0<w<1
            t=[0,1,1,1,1+x,2,3]
            weights=[u,u,u,u,w,u,m]
            assert sum(((i==4)-(j==4))*v*(t[j]-t[i])*weights[j] for (i,j),v in c.items())==0
            ends.append(w)
        # Linear fractional with nonzero denominator, hence monotone or constant.
        assert max(ends)-min(ends)<Q(1,10**29)
    return G,l,h,(fh[5],fl[5]),(fl[6],fh[6])

def diff(a,b):
    return a[0]-b[1],a[1]-b[0]

def show(a,b):
    s=10**12
    return f'[{a*s//1},{-((-b*s)//1)}] * 1e-12'

data={}
for k in (1,2,3):
    sols=[study(p) for p in combinations(P,k)]
    assert len(set(sols))==1
    if sols[0] is None:
        print('k=2 | no solution F4=0 |',len(sols),'subsets')
        continue
    data[k]=sols[0]
    g,l,h,f5,f6=sols[0]
    print('k',k,'| subsets',len(sols),'G',g,'x',show(l,h),'F5',show(*f5),'F6',show(*f6))
A,B=data[3],data[1]
dG=A[0]-B[0]
assert dG==1 and A[1]>B[2]
d5=diff(A[3],B[3])
d6=diff(A[4],B[4])
assert d5[1]<0<d6[0]
# Fixed fields, independent check that the change of order couples to matter.
f,g=fields(kernel(P),Q(1,2)),fields(kernel([1]),Q(1,2))
assert f[4]-g[4]==Q(11,4)
print('fixed x=1/2 | change in matter derivative for w4',-(f[4]-g[4])/2)
for gamma in (1,2):
    low=(2*gamma*dG-u*d5[1])/d6[1]
    high=(2*gamma*dG-u*d5[0])/d6[0]
    assert Q(1,100)<low<high<Q(1,4)
    choices=[]
    for i in range(1,26):
        m=Q(i,100)
        lo=gamma*dG-(u*d5[1]+m*d6[1])/2
        hi=gamma*dG-(u*d5[0]+m*d6[0])/2
        assert (lo>0 and m<low) or (hi<0 and m>high)
        choices.append(1 if lo>0 else 3)
    assert choices[0]==1 and choices[-1]==3 and gamma*dG>0
    print('g',gamma,'| threshold',show(low,high),'| k=1 then k=3',choices.count(1),choices.count(3))
print('PASS N5 | boundary-dependent selection only')
