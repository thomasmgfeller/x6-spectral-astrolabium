# SPDX-License-Identifier: Apache-2.0
"""N101–103. Two passive oscillators on the N93 contact graph, d=3."""
from fractions import Fraction as F
from itertools import product

assert __debug__
zero = (F(0), F(0))
C, S = F(3, 5), F(4, 5)
assert C*C + S*S == 1

def energy(x):
    return x[0]**2 + x[1]**2

def rot(x, quarters):
    q,p = x
    for _ in range(quarters % 4):
        q,p = p,-q
    return q,p

def det(a,b):
    return a[0]*b[1] - a[1]*b[0]

def scatter(a,b,r,c,s):
    # O times diag(1,r), including p.
    x = tuple(c*u-s*r*v for u,v in zip(a,b))
    y = tuple(s*u+c*r*v for u,v in zip(a,b))
    assert det(x,y) == r*det(a,b)
    assert energy(x)+energy(y) == energy(a)+energy(b)
    for i in (0,1):
        assert (c*x[i]+s*y[i],r*(-s*x[i]+c*y[i])) == (a[i],b[i])
    return x,y

def edge(x,quarters):
    y = rot(x,quarters)
    # For odd multiples of pi/2 the endpoint derivatives are -Q/sin, -q/sin.
    sn = (1 if quarters % 4 == 1 else -1)
    assert quarters % 2 == 1
    assert (-y[0]/sn,-x[0]/sn) == (-x[1],y[1])
    assert x[0]**2+y[0]**2 == energy(x) == energy(y)
    return y

def trial(h,bit,mirror,turn=(C,S)):
    pending = {(0,0,0):(F(bit),F(0)), (0,1,0):(F(0),F(1))}
    trace = {}
    for n in range(15):
        for side in (0,1):
            a = pending.pop((n,side,0))
            b = pending.pop((n,side,1),zero)
            c,s = turn if (side,n)==(1,3) else (C,S)
            x,y = scatter(a,b,mirror if side else 1,c,s)
            if side == 1 and n == 3:
                assert (x[0],x[1]) == rot((-s*S*bit*mirror,c*C**3),3*h)
                assert -det(x,y) == mirror*bit*S*C**3
            trace[n,side] = x
            pending[n+1,side,0] = edge(x,h)
            pending[n+3,1-side,1] = edge(y,3*h)
        assert sum(map(energy,pending.values())) == 2
    assert len(pending)==8 and min(i for i,_,_ in pending)==15
    inside = sum(energy(x) for (_,_,j),x in pending.items() if j==0)
    return trace,inside,2-inside

def first_change(a,b,side):
    return next(n for n in range(15) if a[n,side]!=b[n,side])

runs = {args:trial(*args) for args in product((1,3),(-1,1),(-1,1))}
for h,s in product((1,3),(-1,1)):
    a = runs[h,s,1][0]
    assert first_change(a,runs[h,-s,1][0],1) == 3
    other = runs[h,s,-1][0]
    assert first_change(a,other,0) == 6
    assert a[6,0][0]-other[6,0][0] == 2*C*S**2*s
    assert a[3,1][1] == -s*S**2*(2-h)
print("8 systems, 240 scatterings, 480 outgoing legs, 120 cuts | first B: 3 | return A: 6")
print("h=1, bit=+1, normal B | B3", *runs[1,1,1][0][3,1],
      "| delta q A6",2*C*S**2)
print("cut 14 | two local + six travelling", *runs[1,1,1][1:])

# Rebuild N93 contact intervals independently, using paths along the two chains.
nodes = [(n,j) for n in range(15) for j in range(2)]
def before(i,j):
    return j[0]-i[0] >= (1 if i[1]==j[1] else 3)
def column(j):
    data = {}
    for i in nodes:
        if before(i,j):
            m = sum(before(i,l) and before(l,j) for l in nodes)
            if m<4:
                data[i] = ((1,-9,16,-8)[m],F(j[0]-i[0],16))
    D = sum(c*dt**2 for c,dt in data.values())
    g = {i:-c*dt for i,(c,dt) in data.items()}
    g[j] = -sum(g.values())
    return F(137,2)+D,g

U,g = column((3,1))
V,last = column((14,0))
assert (U,V)==(F(17654,256),F(17782,256))
assert last[14,0] == F(66,16)
assert g[0,0] == -F(3,16) and g[3,1] == F(34,16)
print("U B3",U,"| R/k A14",-V*last[14,0])
z = F(1062,137)
w0 = U*z/4096
for bit in (-1,1):
    # Input determinant fixes the derivative for EVERY rotation angle.
    derivative = bit*S*C**3
    dw = -derivative/2048
    assert dw == -bit*F(27,320000) and 0 < w0+dw < 1
    assert -(19+z*(U-F(137,2)))/2 + 2048*(w0+dw-F(1,8))+derivative == 0
    delta = {i:-dw*v for i,v in g.items()}
    assert sum(delta.values()) == 0 and len(delta)==5
    print("bit",bit,"| dS_add/dw",derivative,"| dw",dw,
          "| dR A0",delta[0,0],"| dR B3",delta[3,1])
# One exceptional event on a directed graph makes all later quadratures
# affine in cos(alpha), sin(alpha). Five angles certify quadratic identities.
samples = [(F(1),F(0)),(F(-1),F(0)),(F(0),F(1)),(F(0),F(-1)),(C,S)]
assert len(set(samples)) == 5 and all(c*c+s*s==1 for c,s in samples)
for h,bit in product((1,3),(-1,1)):
    for turn in samples:
        trial(h,bit,1,turn)
print("B3 angle | 5 rational points x 4 preparations | degree <= 2 | 300 cut checks")
print("PASS N101-103 | supplementary device action | X6 supports still needed")
