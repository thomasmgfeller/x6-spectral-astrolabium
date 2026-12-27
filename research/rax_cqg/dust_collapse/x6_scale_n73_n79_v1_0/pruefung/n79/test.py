# SPDX-License-Identifier: Apache-2.0
"""Rational enclosures of conformal time and direct incidence test."""
from fractions import Fraction as F
from math import factorial

def bounds(c,om):
    assert 0 <= c <= 1 and 0 < om <= 1
    # x(chi) through degree 13. All Taylor multipliers are in [0,1].
    x = c + sum((1-om)**i*(c**(2*i+2)/factorial(2*i+2)
             + (1-om/2)*c**(2*i+3)/factorial(2*i+3)) for i in range(6))
    return x,x+F(15,14)*c**14/factorial(14)

def conf(j,om):
    lo,hi=0,10**7
    while hi-lo>1:
        m=(lo+hi)//2
        if bounds(F(m,10**7),om)[0] < F(j,8):
            lo=m
        else:
            hi=m
    assert bounds(F(lo,10**7),om)[1] < F(j,8) < bounds(F(hi,10**7),om)[0]
    return lo,hi

Z=F(1062,137)
for om in (F(1), F(64,125)):
    intervals=[conf(j,om) for j in range(1,5)]
    print('Omega',om,'chi x 10^7',intervals)
    assert intervals[0][0]>1010000
    assert intervals[3][0]>3*intervals[0][1]
    # Check the past of every site up to the third layer.
    times=[F(-5,4),0,1,2,3]
    pos=[0]*5
    past=[set(range(i)) for i in range(5)]
    for j in range(1,4):
        for side in (-1,1):
            pre=set(range(5))
            for i in range(5,len(times)):
                a=times[i]-4
                if a==j-1:
                    continue
                threshold=abs(side-pos[i])*1010000
                if intervals[j-1][0]-intervals[a][1]>threshold:
                    pre.add(i)
                else:
                    assert intervals[j-1][1]-intervals[a][0]<threshold
            assert all(past[i]<=pre for i in pre)
            d=sum((1,-9,16,-8)[n]*(3+j-times[i])**2 for i in pre
                  if (n:=sum(i in past[l] for l in pre))<4)
            w=(531+Z*d)/4096
            assert d==(-103 if om==1 and j==3 else -19)
            assert (0<w<1)==(d==-19)
            times.append(j+3)
            pos.append(side)
            past.append(pre)
        print('layer',j,'D',d,'w',w)
    assert sum(map(len,past))==46+2*(om==1)
print('PASS N79 | 8 enclosures | 2 dust backgrounds | clocks fixed')

from itertools import product

def audit(bits):
    # Evaluate the specified relation without closing it. Reject missing transitivity.
    times=[F(-5,4),0,1,2,3]+[3+j for j in range(1,5) for _ in range(2)]
    past=[set(range(i)) for i in range(5)]
    for j in range(1,5):
        for side in range(2):
            pre=set(range(5))
            for i in range(1,j):
                pre.add(5+2*(i-1)+side)
                if bits[(i,j,side)]:
                    pre.add(5+2*(i-1)+1-side)
            if any(not past[l]<=pre for l in pre):
                return 'intransitive'
            past.append(pre)
    R=F(0)
    for j in range(4,13):
        c={i:(1,-9,16,-8)[n] for i in past[j]
           if (n:=len({a for a in past[j] if i in past[a]}))<4}
        D=sum(c[i]*(times[j]-times[i])**2 for i in c)
        w=(531+Z*D)/4096
        if not 0<w<1:
            return 'weight'
        if j==4:
            R=-sum(c[i]*w*(times[j]-times[i]) for i in c)
        else:
            R+=c.get(4,0)*w*(times[j]-3)
    if R:
        return 'load'
    return 'free'

from collections import Counter
pairs=[(i,j,s) for j in range(2,5) for i in range(1,j) for s in (0,1)]
counts=Counter()
for mask in product((0,1),repeat=12):
    state=audit(dict(zip(pairs,mask)))
    assert (state=='free')== (not any(mask)),(mask,state)
    counts[state]+=1
print(dict(counts))
print('PASS N79 | 4096 directed masks | free only without cross-relations')

# Endpoints of the analytic inequalities for a common affine scale.
m=F(1,4)
assert F(4,17)<m and F(4,5)**2<1/(1+m)
assert 13-10*m>0 and 3-13*m+5*m*m==F(1,16)
for j in range(1,257):
    h=F(j,1024)
    assert (1+4*h/5)*(1-2*h/3)-1==2*h*(1-4*h)/15>=0
    assert 3*h/(1+5*h/2)>2*h*(1-h/3)
print('PASS N79 | affine scale | endpoints and 256 rational controls')
