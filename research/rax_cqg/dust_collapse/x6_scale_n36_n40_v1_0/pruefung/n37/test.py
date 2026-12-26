# SPDX-License-Identifier: Apache-2.0
"""Exact open chain map. Boundary arrays run from oldest to youngest."""
from fractions import Fraction as Q
C=(-8,16,-9,1)
seed=tuple(map(Q,range(4)))+tuple(Q(k,8) for k in (32,-16,2,1))

def advance(z, differential=False):
    t,p=z[:4],z[4:]
    B=sum(a*x for a,x in zip(C,t))
    if not B: raise ValueError("singular")
    y=(19+sum(a*x*x for a,x in zip(C,t)))/(2*B)
    if y<=t[-1]: raise ValueError("order")
    d=tuple(y-x for x in t)
    w=p[0]/(8*d[0])
    if not 0<w<1: raise ValueError("weight")
    r=tuple(a*w*b for a,b in zip(C,d))
    assert 19+sum(a*b*b for a,b in zip(C,d))==0 and p[0]+r[0]==0
    u=t[1:]+(y,)
    q=tuple(p[i]+r[i] for i in (1,2,3))+(-sum(r),)
    assert sum(q)==sum(p)
    def moment(x,v): return sum(a*b for a,b in zip(x,v))
    assert moment(u,q)-moment(t,p)==19*w
    if differential:
        def tangent(v):
            dt,dp=v[:4],v[4:]
            dy=-sum(a*b*c for a,b,c in zip(C,d,dt))/B
            dw=(dp[0]/8-w*(dy-dt[0]))/d[0]
            dr=tuple(a*(b*dw+w*(dy-c)) for a,b,c in zip(C,d,dt))
            assert dp[0]+dr[0]==0
            return dt[1:]+(dy,)+tuple(dp[i]+dr[i] for i in (1,2,3))+(-sum(dr),)
        def omega(v,h): return moment(v[:4],h[4:])-moment(h[:4],v[4:])
        E=[tuple(Q(i==j) for j in range(8)) for i in range(8)]
        M=list(map(tangent,E))
        assert all(omega(v,h)==omega(M[i],M[j]) for i,v in enumerate(E) for j,h in enumerate(E))
    return u+q,w

if __name__=='__main__':
    def shift(i,x): return tuple(a+(x if i==j else 0) for j,a in enumerate(seed))
    for z in [seed,*(shift(4,Q(i,8)) for i in (-1,1)),*(shift(3,Q(i,100)) for i in (-1,1))]:
        out,w=advance(z,True)
        print('t3',z[3],'p0',z[4],'y',out[3],'w',w,'p_new',out[-1])
        assert out[-1]!=0
        mov=lambda a: tuple(x+13 for x in a[:4])+a[4:]
        assert advance(mov(z),True)==(mov(out),w)
    for z in (shift(4,-4), (Q(0),)*4+seed[4:], shift(3,2)):
        try: advance(z)
        except ValueError as e: print('rejected',e)
        else: raise AssertionError(z)
    print('PASS N37 | 10 Jacobians | open variations only')
