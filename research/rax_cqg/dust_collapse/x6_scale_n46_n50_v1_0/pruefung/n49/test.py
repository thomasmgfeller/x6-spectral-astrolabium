# SPDX-License-Identifier: Apache-2.0
"""Two hypothetical channels. Exact rational invariants, numerical vector cross-check."""
from fractions import Fraction as Q
from math import sqrt

def dot(x,y):
    return sum(a.conjugate()*b for a,b in zip(x,y))

def close(x,y):
    assert abs(x-y)<1e-13,(x,y)

def run(q,g,phase,mix):
    # marker vectors (1,0) and (g,sqrt(1-g²)). Decohered case via orthogonal flag.
    a,b=sqrt(q),phase*sqrt(1-q)
    U=[[1,0],[0,1]] if not mix else [[1/sqrt(2),s/sqrt(2)] for s in [1,-1]]
    p=[]
    cross=0
    for port,(u,v) in enumerate(U):
        x=(u*a,0)
        y=(v*b*g,v*b*sqrt(1-g*g))
        z=tuple(i+j for i,j in zip(x,y))
        A,B,C=dot(x,x),dot(y,y),dot(x,y)
        D=dot(z,z)
        close(D,A+B+2*C.real)
        cross+=C
        p.append(D.real)
        if mix:
            close(A,q/2)
            close(B,(1-q)/2)
            close(C,(-1)**port*phase*g*sqrt(q*(1-q))/2)
            det=q*(1-q)*(1-g*g)/4
            assert det>=0
            close(A*B-abs(C)**2,det)
            close(D,0.5+(-1)**port*phase.real*g*sqrt(q*(1-q)))
            assert (abs(C)<1e-13)==(g==0 or q in (0,1))
        else:
            close(C,0)
            close(D,[q,1-q][port])
        assert -1e-13<=D.real<=1+1e-13
    close(cross,0)
    close(sum(p),1)
    return p[0]

count=0
for q in [Q(1,7),Q(1,2),Q(0),Q(1)]:
    for g in [Q(0),Q(3,5),Q(1)]:
        for mix in [False,True]:
            vals=[run(q,g,phase,mix) for phase in [1,1j,-1,-1j]]
            count+=len(vals)
            if mix:
                close((max(vals)-min(vals))**2,4*g*g*q*(1-q))
                close(sum(vals)/4,0.5) # uniform phase mixing
                close(max(vals)-min(vals),2*g*sqrt(q*(1-q)))
            else:
                close(max(vals)-min(vals),0)
            print('q',q,'overlap',g,'mix',mix,'port0',*(f'{x:.9f}' for x in vals))
assert count==96
print('PASS N49 | 96 settings | auxiliary analyzer only | P3 HOLD')
