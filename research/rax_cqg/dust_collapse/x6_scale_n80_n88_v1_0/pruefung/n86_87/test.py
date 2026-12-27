# SPDX-License-Identifier: Apache-2.0
"""Scaled reactions in units k. All brackets have rational endpoints."""
from fractions import Fraction as Q
from math import factorial
from itertools import product
C = (1, -9, 16, -8)
k = Q(1062,137*4096)
h = Q(1,100)

def B(u):
    return Q(99,2)+u*(7306+u*(-3561+402*u))

def f(m,u):
    return 99-18*u-m*B(u)

def graph(m,u):
    times=[Q(-5,4),0,1,2,3+u]+list(range(4,8))*m
    past=[set(range(i)) for i in range(5)]
    for j in range(m):
        for s in range(4):
            past.append(set(range(5))|set(range(5+4*j,5+4*j+s)))
    R=[0]*len(times)
    moment=0
    for j in range(4,len(times)):
        c={i:C[n] for i in past[j] if (n:=sum(i in past[a] for a in past[j]))<4}
        D=sum(a*(times[j]-times[i])**2 for i,a in c.items())
        w=Q(137,2)+D
        assert 0<k*w<1
        moment+=w*D
        for i,a in c.items():
            b=a*w*(times[j]-times[i])
            R[i]+=b
            R[j]-=b
    assert sum(R)==0 and sum(x*y for x,y in zip(R,times))==-moment
    assert R[4]==f(m,u)

for m in range(1,17):
    for r in (-h,0*h,h/3,h):
        graph(m,r)
assert B(-h)<0 and B(h)>99 and 7306-7122*h>0 and 2412*h-7122<0
assert 7306-7122>0 and f(0,Q(1))>0
print('64 graphs / balance, moment, cubic | 1..16 arms | 4 arguments each')
def root(m):
    lo,hi=-h,h
    assert f(m,lo)>0>f(m,hi)
    for _ in range(65):
        mid=(lo+hi)/2
        if f(m,mid)>0: lo=mid
        else: hi=mid
    assert f(m,lo)>=0>=f(m,hi) and hi-lo<Q(1,10**20)
    return lo,hi

U={m:root(m) for m in range(1,23)}
assert f(2,0)==0
for m in range(1,5):
    print(m, 'u x 10^12 between', U[m][0]*10**12//1,1+U[m][1]*10**12//1)
def bound(a,b):
    assert 0 < a < b
    return (a*10**10//1,1+b*10**10//1)
def avg(weights):
    assert sum(weights.values())==1 and sum(m*p for m,p in weights.items())==2
    return bound(*(sum(U[m][i]*p for m,p in weights.items()) for i in [0,1]))
print('E u x 10^10, 1 or 3',avg({1:Q(1,2),3:Q(1,2)}))
print('E u x 10^10, 1,2,3',avg({1:Q(1,4),2:Q(1,2),3:Q(1,4)}))
# M = 1 + Poisson(1). Series for exp(1), remainder <= geometric bound.
a=sum(Q(1,factorial(n)) for n in range(22))
b=a+Q(23,22*factorial(22))
s=[sum(U[n+1][i]/factorial(n) for n in range(22)) for i in [0,1]]
print('E u x 10^10, shifted Poisson',bound((s[0]-h*(b-a))/b,(s[1]+h*(b-a))/a))
# Equal means and equal one-window variances, different coupling of two cells.
for pairs in [[(1,1),(3,3)],list(product([1,3],repeat=2)),[(1,3),(3,1)]]:
    p=Q(1,len(pairs))
    assert all(sum(p*x[i] for x in pairs)==2 for i in range(2))
    print('Var of total arm count (two roots)',sum(p*(x+y-4)**2 for x,y in pairs))
print('PASS N86/87 | static boundary response | no cosmic acceleration inferred')
