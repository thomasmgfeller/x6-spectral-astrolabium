# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as F
from math import factorial
from runpy import run_path
from pathlib import Path

# Hold at A14. Longest indistinguishable class given end markers through step d.
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    solve = run_path(str(Path(__file__).resolve().parents[1]/'rand/test.py'))['solve']
for i in (4, 9, 14):
    vals = [solve(i+d,0)[1]['A'+str(i)] for d in range(7)]
    radii = [(max(vals[d+1:])-min(vals[d+1:]))/2 for d in range(5)]
    assert radii == [F(737953,4096),F(737953,4096),F(8891,128),0,0]
    assert vals[4:]==[0]*3
print('N110 append-only, exact end flag after each layer | radii',*radii)

# N113: every flight in N103 is 1 or 3 time steps.
for h in (1,3):
    for m in range(1,9):
        for d in (1,3):
            assert (h+4*m)*d%4==h*d%4 and h+4*m!=h
print('N113 | 32 sampled phase aliases, fixed mixing')

# N114-117: jets are (value, first, second derivative in eta).
def times(x,y):
    u,v,w=x
    a,b,c=y
    return u*a,u*b+v*a,u*c+2*v*b+w*a
def exponential(x):
    u,v,w=x
    assert u==0
    return F(1),v,v*v+w
for b in [F(-1,2), F(0), F(1,2)]:
    L=(0,F(1),b)
    J=times(L,L)
    assert tuple(x-b*y/2 for x,y in zip(L,J))==(0,1,0)
    n=exponential(tuple(-3*x-b*y/2 for x,y in zip(L,J)))
    a=exponential(L)
    v=times(times(a,a),a)
    assert times(n,times(a,v))==(1,1,1)
    A,ap,app=a
    H=ap/A**2
    dH=app/A**3-2*ap**2/A**4
    q=-(app*A-ap**2)/ap**2
    rho,p=3*H**2,-2*dH-3*H**2
    assert H==1 and q==-b and p==2*q-1 and 6*H*dH+3*H*(rho+p)==0
    print('b',b,'a jets',*a,'n jets',*n,'volume jets',*v,'q',q,'p',p)
# Kernel E[|U|^k], U has density 2(1-|u|)^3
def moment(k):
    return F(24*factorial(k),factorial(k+4))
L=F(1,3)+moment(2)-moment(3)/3
assert moment(0)==1 and L==F(41,105)
print('PASS N113–117 | external only | sharp kernel constant',L)
