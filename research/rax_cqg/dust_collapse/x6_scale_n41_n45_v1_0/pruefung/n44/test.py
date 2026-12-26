# SPDX-License-Identifier: Apache-2.0
"""Independent characteristic polynomial check from the boundary Jacobian."""
from fractions import Fraction as Q

C=(-8,16,-9,1)
D=(4,3,2,1)
b=Q(1,8)
E=[tuple(Q(i==j) for j in range(8)) for i in range(8)]

def tangent(v,k):
    t,p=v[:4],v[4:]
    Y=-sum(a*d*x for a,d,x in zip(C,D,t))
    dw=(p[0]-8*b*(Y-t[0]))/(32-8*b*k)
    y=Y-k*dw
    r=[a*(d*dw+b*(y-x)) for a,d,x in zip(C,D,t)]
    assert p[0]+r[0]==0
    q=tuple(p[i]+r[i] for i in (1,2,3))+(-sum(r),)
    assert sum(q)==sum(p)
    return t[1:]+(y,)+q

def omega(v,u):
    return sum(v[i]*u[i+4]-v[i+4]*u[i] for i in range(4))

def det(m):
    a=[list(row) for row in m]
    d=1
    for j in range(8):
        i=next((i for i in range(j,8) if a[i][j]),None)
        if i is None: return 0
        if j!=i:
            a[j],a[i]=a[i],a[j]
            d=-d
        d*=a[j][j]
        for h in range(j+1,8):
            r=a[h][j]/a[j][j]
            a[h]=[u-r*v for u,v in zip(a[h],a[j])]
    return d

def H(x,g):
    return g*(64*x**3-46*x+1)-(256*x**3+192*x**2-1276*x+1189)

for g in (0,-256,-128,-64,8,64,128,256,512,1024):
    k=g/b
    M=[tangent(v,k) for v in E]
    assert all(omega(x,y)==omega(a,h) for x,a in zip(E,M) for y,h in zip(E,M))
    assert M[4][3]==-k/(32-8*g)
    for z in map(Q,range(1,10)):
        x=(z+1/z)/2
        assert det([[z*a-v for a,v in zip(e,col)] for e,col in zip(E,M)]) == (z-1)**2*z**3*H(x,g)/(8*g-32)
    a,l,m,n=64*g-256,-192,1276-46*g,g-1189
    disc=l*l*m*m-4*a*m**3-4*l**3*n-27*a*a*n*n+18*a*l*m*n
    if g in (8,64): assert disc<0
    # Counts simple sign crossings only. None of these grids hits a root.
    V=[H(Q(j,100),g) for j in range(-100,101)]
    assert all(V)
    cells=[i-100 for i in range(200) if V[i]*V[i+1]<0]
    print('kb',g,'disc sign',1 if disc>0 else -1,'cells /100',cells)
    if g==256:
        assert len(cells)==3
        for d in (4,g):
            w=4/Q(8*d)
            r=[a*w*(d-i) for i,a in enumerate(C)]
            assert 4+r[0]==0 and 0<w<1 and d>3
            assert 19+sum(a*(d-i)**2 for i,a in enumerate(C))==2*k*(w-b)
            assert sum((i-d)*x for i,x in enumerate(r))==19*w-2*k*w*(w-b)
            print('d',d,'w',w,'moment',19*w-2*k*w*(w-b))
for x,sign in zip([Q(-1),Q(-1,2),Q(1,2),Q(1)],[-1,1,-1,1]):
    slope=H(x,1)-H(x,0)
    assert sign*slope>0 and sign*H(x,Q(1843,16))>=0
    print('H',x,slope,H(x,0))
print('PASS N44 | 10 Jacobians | 90 determinants | changed law')
