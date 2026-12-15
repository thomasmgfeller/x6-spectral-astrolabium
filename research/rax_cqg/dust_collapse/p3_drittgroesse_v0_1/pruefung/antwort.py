# SPDX-License-Identifier: Apache-2.0
"""Auslese einzig aus Impulsdaten. Keine Zustandstabellen und kein Gleichungslöser."""
from fractions import Fraction as Q
from math import isqrt
S=Q(786361718748578919257229775609,2*10**32)
K=[v*S for v in (-35,40,-24)]
C=[[],[1],[-9,1]]
R=10**48
def thin(x):
    return type(x)(Q(x.l*R//1,R),Q(-(-x.h*R//1),R))
def root(x):
    assert x.l>0
    return type(x)(Q(isqrt(x.l*R**2//1),R),Q(isqrt(x.h*R**2//1)+1,R))
def H(p,h):
    return [[h[0],0,0],[h[1]-S*p[1],h[1],0],
            [h[2]-S*p[2]+9*S*(p[1]+p[2]),h[2]-S*p[2],h[2]]]
def invert(p,h,f):
    m=H(p,h)
    y=[None]*3
    for i in (2,1,0):
        y[i]=thin((f[i]-sum(m[j][i]*y[j] for j in range(i+1,3)))/h[i])
    return y
def read(pkt,box,df=(0,0,0),dg=(0,0,0)):
    assert set(pkt)=={'p','f','g','h'}
    p,f,g,h=([box.Box(*z)for z in pkt[k]]for k in ('p','f','g','h'))
    u=[];slope=[]
    for i,c in enumerate(C):
        a=h[i]-S*sum(v*u[j] for j,v in enumerate(c))
        b=dg[i]+S*sum(v*(sum(p[j+1:i+1])*u[j]-u[j]*u[j]/2)for j,v in enumerate(c))
        assert (a*h[i]).l>0
        r=root(a*a+2*K[i]*b)*(1 if h[i].l>0 else -1)
        u.append(thin(2*b/(a+r)))
        slope.append(r)
    pp=[thin(p[i]+u[i]-(u[i-1]if i else 0))for i in range(3)]
    assert min(z.l for z in pp)>0
    y=invert(pp,slope,[a+b for a,b in zip(f,df,strict=True)])
    assert min(z.l for z in y)>0
    dw=S*(y[1]-y[0])
    return dict(u=u,p=pp,h=slope,y=y,d=[y[i]-pp[i]for i in range(3)],contrast=[dw],
                g=[g[i]+dg[i] for i in range(3)])
def plan():
    for k,v in [('F',Q(1,8)),('G',Q(1,32))]:
        for i in range(3):
            for sign in (-1,1):
                df=[Q(0)]*3;dg=df.copy()
                (df if k=='F' else dg)[i]=sign*v
                yield k+str(8+i)+('+' if sign>0 else '-'),df,dg
    for sign in (-1,1):
        yield 'FG'+('+' if sign>0 else '-'),[Q(j*sign,16)for j in (1,-1,1)],[Q(j*sign,32)for j in (-1,1,1)]
