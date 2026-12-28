# SPDX-License-Identifier: Apache-2.0
"""Bounds on the two-tip Hessian. Exact rational endpoint arithmetic."""
from fractions import Fraction as Q

x, t = Q(1,64), Q(1,4)
V = Q(37,2)-12*x-x*x
def W(y):
    return Q(201,2)+x*x+(64-2*x)*y+8*y*y
def H(y):
    return Q(137,2)+2*((t-y)**2-9*(t-x)**2+16*t*t)
def K(y,v):
    return Q(137,2)+(v-t)**2+2*(-9*(v-y)**2+16*(v-x)**2-8*v*v)
def bracket(f,a,b):
    a,b=Q(a),Q(b)
    sign=1 if f(a)>0 else -1
    assert sign*f(a)>0>sign*f(b)
    for _ in range(90):
        m=(a+b)/2
        if sign*f(m)>0:
            a=m
        else:
            b=m
    return a,b

def show(label,a,b):
    assert a<=b and b-a<Q(1,10**16)
    scale=10**9
    print(label,'[',a*scale//1,',',-((-b)*scale//1),'] / 10^9')
    assert a>0 or b<0
    return a>0

lo,hi=bracket(lambda y:45+x*V-9*y*W(y),x,t)
show('y',lo,hi)
A=-8-V-2*x*x
L=A+9*W(lo)-162*hi*hi
U=A+9*W(hi)-162*lo*lo
assert show('77 beide',L,U)
L-=16*H(lo)
U-=16*H(hi)
assert not show('78 gleich',L-64,U-64)
assert not show('78 gegen',L,U)
for label,a,b in [('kurz',t,1),('lang',8,9)]:
    edge=[bracket(lambda v:v*K(y,v)-H(y)/2,a,b) for y in [lo,hi]]
    l=min(p[0] for p in edge)
    r=max(p[1] for p in edge)
    show(label,l,r)
    # At balance 8K = 4H/v
    low=L+4*H(hi)/r
    high=U+4*H(lo)/l
    assert show('79 gleich',low-64-256*r*r,high-64-256*l*l)==(a==t)
    assert show('79 gegen',low,high)==(a==t)
