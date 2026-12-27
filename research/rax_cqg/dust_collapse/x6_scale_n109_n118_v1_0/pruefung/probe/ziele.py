# SPDX-License-Identifier: Apache-2.0
"""N118. Integrate piecewise in conformal time. The prediction code is not used."""
from fractions import Fraction as Q
from itertools import product

def multiply(a,b):
    result = [Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            result[i+j] += x*y
    return result

def half(l,r,c,s,C,power,amplitude):
    assert l*r>=0 and r-l==s  # no interior sign change on these halves
    radius = [-l,1] if r==c else [r,-1]
    volume = multiply(multiply(radius,radius),radius)
    f = [1,1,C/2]
    if power==3:
        f.append(Q(amplitude,6)*(1 if r>0 else -1))
    else:
        assert power==4
        f.extend([0,amplitude/(48*s)])
    poly = multiply(f,volume)
    return sum(a*(r**j-l**j)/j for j,a in enumerate(poly,1))

def trial(s,delta,C,power,amplitude,errors):
    # a(T)=1+vT+bT^2+... and dT/deta=a(T).
    # Match the first two nonconstant coefficients of a(T(eta))^4 to f.
    v = Q(1,4)
    b = (C/2 - 6*v*v)/4 - v*v/2
    q = -2*b/v**2
    data = []
    for c,e in zip((-s,Q(0),s),errors):
        total = half(c-s,c,c,s,C,power,amplitude) + half(c,c+s,c,s,C,power,amplitude)
        data.append(2*total/s**4 + e)
    return tuple(data),q

def cases():
    for s,delta in product((Q(1,8),Q(1,16),Q(1,32)),(Q(0),Q(1,65536))):
        for C,power,sign in product((Q(3,4),Q(31,32),Q(1),Q(33,32),Q(5,4)),(3,4),(-1,1)):
            for errors in product((-delta,delta) if delta else (Q(0),),repeat=3):
                yield s,delta,C,power,sign,errors

def outside():
    for sign in (-1,1):
        yield Q(1,8),Q(0),Q(1),3,4*sign,(Q(0),)*3
