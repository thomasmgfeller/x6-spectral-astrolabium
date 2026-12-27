# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q
z=w=Q(0)
a=[Q(1),Q(0),Q(0)]
b=[Q(0)]*3
bins={}
collision=None
for j in range(257):
    assert z.denominator==5**j
    assert abs(z)<=1
    key=int((z+1)*128)
    if key in bins and collision is None:
        collision=(bins[key],j,key)
    bins[key]=j
    # local intensity with bounded C2 interpolation
    for h in (Q(0),Q(1,3),Q(1,2),Q(1)):
        t=(j+h)/256
        f=1+(z*z)*h**3*(1-h)**3
        assert 1<=f<=Q(65,64)
        for c in (0,1,2):
            scale=1+t+c*t*t/2
            n=f/scale**4
            assert n>0 and n*scale**4==f
            if j==0 and h==0:
                # a and n Taylor jets at 0, via truncated convolution
                mul=lambda x,y:[sum(x[k]*y[i-k] for k in range(i+1)) for i in range(3)]
                A=[1,1,Q(c,2)]
                A2=mul(A,A)
                assert mul(mul(A2,A2),[1,-4,10-2*c])==[1,0,0]
                assert 1-2*A[2]==1-c
    u,v=a.pop(0),b.pop(0)
    a.append((3*v-4*w)/5)
    b.append((3*u-4*z)/5)
    z,w=(3*z+4*u)/5,(3*w+4*v)/5
assert collision
print('257 exact denominator readings | first bin collision',*collision)
print('3084 density samples incl repeated endpoints | q(0) = +1,0,-1')
print('PASS N125-127 | ideal index only | external intensities and reference geometries')
