# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q

c = (-8,16,-9,1)
base = tuple(map(Q,range(4)))
P = tuple(Q(a,8) for a in (32,-16,2,1))

def step(t,p,K):
    B = sum(a*x for a,x in zip(c,t))
    y = (19+sum(a*x*x for a,x in zip(c,t)))/(2*B)
    d = y-t[0]
    R = K*(d-4)
    w = (p[0]+R)/(8*d)
    if not (0<w<1 and y>t[3]):
        raise ValueError("inadmissible")
    r = [a*w*(y-x) for a,x in zip(c,t)]
    r[0] += R
    assert r[0]+p[0]==0 and 19+sum(a*(y-x)**2 for a,x in zip(c,t))==0
    q = [p[i]+r[i] for i in (1,2,3)]+[-sum(r)]
    assert q[-1]==B*w-R and sum(q)==sum(p)
    dot = lambda x,v: sum(a*b for a,b in zip(x,v))
    assert dot(t[1:]+(y,),q)-dot(t,p)==19*w-d*R
    return y,w

assert step(base,P,0)==(4,Q(1,8))
for j in range(4):
    for eps in (-1,1):
        t = tuple(x+Q((i==j)*eps,10000) for i,x in enumerate(base))
        # Clamping the final gap to 1 violates free variation.
        assert 19+sum(a*(t[-1]+1-x)**2 for a,x in zip(c,t))!=0
        for s in (1,2):
            z = [step(t,[a/s for a in P],K) for K in range(3)]
            assert len({w for _,w in z})==3
            assert {y for y,_ in z}=={step(t,P,0)[0]}
for s in (1,2):
    for K in range(3):
        assert step(base,[a/s for a in P],K)==(4,Q(1,8*s))
try:
    step(base,(0,*P[1:]),1)
except ValueError:
    pass
else:
    raise AssertionError
print('54 steps | 8 clamp residuals nonzero | 1 rejected load')
print('PASS N43 | times unchanged | endpoint and moment checked')
