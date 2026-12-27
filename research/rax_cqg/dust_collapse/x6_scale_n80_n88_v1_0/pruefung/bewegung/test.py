# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q
from itertools import combinations

v=Q(3,5)
assert 1+4*Q(4,17)==Q(33,17)<2
assert 4/(4+Q(33,17)**2)>Q(1,2)>v*v
# Index (side, layer), spatial origin for the stem
points=[(0,j) for j in range(-4,1)] + [(a,j) for a in (-1,1) for j in range(1,5)]
t=[Q(-5,4),0,1,2,3]+[4,5,6,7]*2
past=[set() for p in points]
for i,j in combinations(range(13),2):
    a,s=points[i]
    b,u=points[j]
    if a*b==-1:
        ratio=Q(max(s,u),min(s,u))
        assert (ratio-1)/(ratio+1)<=v
    else:
        assert t[i]<t[j]
        past[j].add(i)
assert sum(map(len,past))==62
k=Q(1062,137*4096)
r=0
for j in range(4,13):
    C={i:(1,-9,16,-8)[sum(i in past[l] for l in past[j])]
       for i in past[j] if sum(i in past[l] for l in past[j])<4}
    w=k*(Q(137,2)+sum(c*(t[j]-t[i])**2 for i,c in C.items()))
    assert w==(33 if j==4 else Q(99,2))*k and 0<w<1
    r+=sum(w*c*(t[j]-t[i])*((i==4)-(j==4)) for i,c in C.items())
assert r==0
print('PASS N83 | 13 sites | 62 comparable pairs | 16 spacelike | R_F = 0 | external trajectories')
