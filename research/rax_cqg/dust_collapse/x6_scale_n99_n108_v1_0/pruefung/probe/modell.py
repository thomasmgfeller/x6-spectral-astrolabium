# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q
from math import comb

def moment(k):
    # 32 integral_0^(1/2) t^3 (t^k + (1-t)^k) dt
    def I(i):
        return Q(32, (4+i)*2**(4+i))
    return I(k) + sum((-1)**i*comb(k,i)*I(i) for i in range(k+1))

def prognose(y):
    a,b,c,d = map(Q,y)
    # Newton forward polynomial about L=1
    d1,d2,d3 = b-a,c-2*b+a,d-3*c+3*b-a
    def value(L):
        t=L-1
        return a+t*d1+Q(t*(t-1),2)*d2+Q(t*(t-1)*(t-2),6)*d3
    f0 = value(0)/moment(0)
    f1 = (d1-Q(3,2)*d2+Q(11,6)*d3)/moment(1)
    f2 = (d2/2-d3)/moment(2)
    return value(5),value(6),4-8*f0*f2/f1**2
