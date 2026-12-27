# SPDX-License-Identifier: Apache-2.0
"""N112. Uniform N103 interior, fixed inputs at the boundaries, X6 only."""
from fractions import Fraction as Q
assert __debug__

nodes = [(a,j) for a in (0,1) for j in range(-4,5)]
def prior(x,y):
    return y[1]-x[1]>=(1 if x[0]==y[0] else 3)
cols={}
for y in nodes:
    if y[1]<0:
        continue
    cols[y]={}
    for x in nodes:
        if prior(x,y):
            m=sum(prior(x,u) and prior(u,y) for u in nodes)
            if m<4:
                cols[y][x]=(1,-9,16,-8)[m]
def G(t):
    return sum((Q(137,2)+sum(c*(t[y]-t[x])**2 for x,c in col.items()))**2
               for y,col in cols.items()) / 4
t = {v:Q(v[1],16) for v in nodes}
assert 4*G(t)==10*Q(17782,256)**2

def mixed(k,s,h):
    def sample(a,b):
        return G({v:t[v]+a*h*(v==(0,0))+b*h*(v[1]==k)*(s if v[0] else 1)
                  for v in nodes})
    return sum(i*j*sample(i,j) for i in (-1,1) for j in (-1,1))/(4*h*h)
def row(s):
    h=Q(1,128)
    return [128*(4*mixed(k,s,h/2)-mixed(k,s,h))/3 for k in range(-4,5)]
for s in [1,-1]:
    a=row(s)
    assert a==a[::-1]
    print('s',s,'128 H',*a[4:])
    def P(y):
        return a[4]+a[5]*y+a[6]*(y*y-2)+a[7]*(y**3-3*y)+a[8]*(y**4-4*y*y+2)
    if s==1:
        assert a[4:]==[310600,-8261,80682,-154481,-73240]
        assert P(-4)<0<P(-3) and P(2)==0
        print('P(-4), P(-3)',P(-4),P(-3))
    else:
        assert a[4:]==[318216,-14105,82980,-136431,219720]
        assert P(-2)>0>P(-1) and P(0)>0
        p=[591696,395188,-795900,-136431,219720]
        for y in range(5):
            assert P(y)==sum(v*y**j for j,v in enumerate(p))
        from math import comb
        z=Q(3,2)
        # (1+u)^4 P(zu/(1+u)) and P(z+u)
        first=[sum(p[i]*z**i*comb(4-i,k-i) for i in range(k+1)) for k in range(5)]
        rest=[sum(p[i]*z**(i-k)*comb(i,k) for i in range(k,5)) for k in range(5)]
        assert min(first+rest)>0
        print('P(-2), P(-1), P(0)',P(-2),P(-1),P(0))
        print('positive coefficients on transformed domains',*first,'|',*rest)
    x=[]
    for i in range(64):
        x.append((128*(i==0)-sum(a[d]*x[i-d] for d in range(1,min(8,i)+1)))/a[0])
    print('unit pulse, first, floor peak over 64',x[0],int(max(map(abs,x))))
print('PASS N112 | X6 uniform N103 interior only | both sectors growing')
