# SPDX-License-Identifier: Apache-2.0
"""N67. Rational root brackets and bounds on the two ratio blocks."""
from fractions import Fraction as F

def poly(x):
    return 2*x**5-15*x**4+8*x*x+16*x+8

def bracket(lo,hi):
    assert poly(lo)*poly(hi)<0
    for _ in range(55):
        m=(lo+hi)/2
        if poly(lo)*poly(m)<0:hi=m
        else:lo=m
    assert poly(lo)*poly(hi)<0
    return lo,hi

for q in map(F,range(1,8)):
    b,c=1/q,1/q**2
    r=q+1+b+c
    assert (-q*q+9*(q+1)**2-16*(q+1+b)**2+8*r*r)*q**4==poly(q)
    p1=8*r
    p2=p1-16*(q+1+b)
    p3=p2+9*(q+1)
    p4=p3-q
    assert p4==1-8*b+8*c
    assert p1+p2+p3+p4==q+2-16*b+32*c
for left in (1,7):
    l,h=bracket(F(left),F(left+1))
    assert l+2-16/l+32/h**2>0
    slope=(2-16/l+16/h**2,2-16/h+16/l**2)
    assert slope[0]*slope[1]>0
    # determinant = -16 (q+1+b+c) b^3 / slope
    bound=16*(l+1+1/h+1/h**2)/h**3/max(map(abs,slope))
    assert bound>2
    print('q bracket',l,h,'approx',format(float(l),'.9f'),
          'slope sign',int(slope[0]>0)*2-1,'|det| >',int(bound*100)/100)
print('PASS N67 | two expanding ratios | free boundary only')
