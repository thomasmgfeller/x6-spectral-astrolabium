# SPDX-License-Identifier: Apache-2.0
"""Closed transfer for an unmodelled nearest-neighbour increment."""
from fractions import Fraction as F

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def val(a,s):
    return sum(c*s**i for i,c in enumerate(a))

def norm(a):
    return sum(map(abs,a))

for mode,row in zip('+-',[(310600,-8261,80682,-154481,-73240),
                           (318216,-14105,82980,-136431,219720)]):
    d=row[::-1]+row[1:]
    # Geometric series to order 6 for inverse normalized plant.
    g=[0]+[F(-v,d[0]) for v in d[1:]]
    b=[F(128,d[0])]+[0]*6
    for _ in range(6):
        b=[b[0]]+mul(g,b)[1:7]
    c=mul(d,b)
    assert c[:7]==[128]+[0]*6
    margin=32/norm(b)
    print(mode,'B',*b)
    print('margin',margin,'floor times 10^6',int(margin*10**6))
    print('peak bounded-input gain x,u (floor times 10^6)',int(norm(b)*10**6),int(norm(c[7:])/128*10**6))
    if mode=='+':
        assert val(b,-1)==-norm(b) and 38 < margin < 39
        common=margin
    else:
        assert 9354 < margin < 9355 and margin>common
    # Compare physical row with mismatched predictor against transfer identity.
    diff=[0,0,0,-1,2,-1,0,0,0]
    for k in (0,38,common,39):
        h=mul(b,[v*k for v in diff])
        h[0]+=128
        if mode=='+':
            assert (val(h,-1)>0)-(val(h,-1)<0)==(k<common)-(k>common)
            assert val(h,0)==128
            if k==common:
                assert val([j*v for j,v in enumerate(h)][1:],-1)!=0
        a=[x+k*y for x,y in zip(d,diff)]
        x=[0]*14
        u=[0]*6
        p=[F((j*13+5)%11-5,8) for j in range(64)]
        for j,f in enumerate(p):
            y=x[-14:-6]
            for v in u[-6:]:
                y.append((128*v-sum(w*t for w,t in zip(d[1:],reversed(y))))/F(d[0]))
            u.append(sum(w*t for w,t in zip(d[1:],reversed(y)))/F(128))
            x.append((128*(u[-1]+f)-sum(w*t for w,t in zip(a[1:],reversed(x))))/F(a[0]))
            assert sum(w*t for w,t in zip(h,reversed(x)))==128*sum(w*t for w,t in zip(b,reversed(p[:j+1])))
print('PASS N124 | 512 exact comparisons | sharp common positive threshold')
