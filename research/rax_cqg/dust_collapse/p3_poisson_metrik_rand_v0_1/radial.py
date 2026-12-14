# SPDX-License-Identifier: Apache-2.0
"""Independent continuum integration for expectations of the radial order reader."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from functools import lru_cache
import csv,sys
from pathlib import Path

MASSES=(0,.25,1,4)
SCALES=(4,8,16,32,64,128,256,512)
@lru_cache(None)
def nodes(n):
    x,w=leggauss(n)
    return (x+1)/2,w/2

class Model:
    def __init__(self,m):
        self.r=10*(1-np.sqrt(m)/8)**(2/3)
        self.h=2*m
        self.s=np.sqrt(self.h/self.r)
        self.b=self.s/(2*self.r)
    def a(self,x): return (1+self.b*x)**2
    def time(self,x): return -x*(1+self.b*x+(self.b*x)**2/3)
    def B(self,x): return self.a(x)/(1+self.s/(1+self.b*x))
    def advance(self,x):
        s,b=self.s,self.b
        if s==0:return x
        return -self.time(x)-s*x*(1+b*x/2)+s*s*x-s**3/b*np.log1p(b*x/(1+s))
    def vacuum(self,x,y):
        r0=self.r*self.a(x)
        if self.h==0: return self.r+(x-y)/2
        h=self.h
        span=(self.advance(x)-self.advance(y))/2
        # Solve in logarithmic distance from the horizon.
        gap=r0-h
        w=span/r0
        for _ in range(4):
            w-=(gap*np.expm1(w)+h*w-span)/(gap*np.exp(w)+h)
        assert np.max(np.abs(gap*np.expm1(w)+h*w-span))<5e-14
        return h+gap*np.exp(w)
    def fields(self,x,y,exterior):
        z=(x+y)/2
        if not exterior:
            return self.a(z)**2,self.time(z),self.a(z)*(self.r+(x-y)/2)
        R=self.vacuum(x,y)
        C=(1-self.h/R)*self.a(x)/(1-self.s/(1+self.b*x))*self.B(y)
        # Independent clock reconstruction via the outgoing null curve
        R0=self.r*self.a(x)
        c=np.sqrt(self.h)
        ds=(R-R0)/(np.sqrt(R)+np.sqrt(R0))
        T=self.time(x)+(R-R0)+2*c*ds+2*self.h*np.log1p(ds/(np.sqrt(R0)-c))
        return C,T,R
    def areas(self,x,y,n):
        # volumes in the causal interval to the tip, broken at the worldtube
        p=np.minimum(x,y)
        vi=np.zeros_like(x)
        ve=np.zeros_like(x)
        loss=np.zeros_like(x)
        span=np.maximum(0,x-.5)
        for z,w in zip(*nodes(n)):
            t=z*p
            a=1+self.b*t
            d=self.b*(y-t)/2
            avg=a**4+2*a**3*d+2*a*a*d*d+a*d**3+d**4/5
            vi+=w*p*.5*(y-t)*avg
            ve+=w*p*self.B(t)*(self.vacuum(x,t)-self.r*self.a(t))
            # The clipped integration is used only when x-y <= 1/2.
            u=z*span
            loss+=w*span*self.B(u)*(self.vacuum(x,u)-self.vacuum(u+.5,u))
        assert np.all(vi>=-1e-13) and np.all(ve>=-1e-13)
        return vi,ve,loss

def patches(n):
    z,w=nodes(n)
    # Two triangles. Split at the artificial cut and its projections.
    for ext in (False,True):
        for hi in (False,True):
            q=(z[:,None]+int(hi))*.5
            cuts=[q*0]
            if hi:cuts.extend([q-.5,0*q+.5])
            cuts.append(q)
            for j,(a,b) in enumerate(zip(cuts,cuts[1:])):
                p=a+(b-a)*z
                W=.5*w[:,None]*w*(b-a)
                Q=np.broadcast_to(q,p.shape)
                yield ext,not(ext and hi and j==0),*(t.ravel()for t in ((Q,p,W)if ext else (p,Q,W)))

def expectation(m,n=64,nv=10):
    g=Model(m)
    sums=np.zeros((len(SCALES),4,3))
    total=0.
    for ext,keep,x,y,W in patches(n):
        C,T,R=g.fields(x,y,ext)
        r=R-g.r
        vi,ve,loss=g.areas(x,y,nv)
        total+=np.sum(W*C)
        if not m:
            assert np.max(abs(vi+ve-x*y*.5))<1e-14
            if keep:assert np.max(abs(loss-np.maximum(0,x-.5)**2/4))<1e-14
        prod=np.array([T*T,T*r,r*r])*W*C
        for j,V in enumerate((vi+ve,ve if ext else vi,None if ext else vi,vi+ve-loss if keep else None)):
            if V is None:continue
            assert np.min(V)>=-1e-14
            for i,L in enumerate(SCALES):
                a=2*L*V
                K=np.exp(-a)*(1-2*a+.5*a*a)
                sums[i,j]+=4*L*L*np.sum(prod*K,axis=1)
    return sums,total

def grid(rows):
    errors=[]
    for m,i,j,C,T,R in rows:
        a=Model(m).fields(.1*i,.1*j,i>j)
        errors.append(np.max(abs(np.array(a)-[C,T,R])))
    assert max(errors)<1e-12
    print("PASS · two independent field implementations, max discrepancy",max(errors))

def main():
    if len(sys.argv)>1:grid(np.loadtxt(sys.argv[1],delimiter=','))
    with open('Mittelwerte_2D.csv','w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('M L cut TT TR RR det_of_mean mass count_ratio max_change'.split())
        for m in MASSES:
            g=Model(m)
            lo,u=expectation(m,80,9)
            t,s=expectation(m,128,13)
            err=np.max(abs(lo-t),axis=2)
            print('M',m,'max_change',err.max(),'count ratio',s)
            assert abs(s-u)<2e-12
            for i,L in enumerate(SCALES):
                if m==0:
                    E=np.exp(-L)
                    tt=-1-2/L+E*(2*L**2+2*L+3+2/L)
                    rr=1-2/L+E*(1+2/L)
                    assert np.max(abs(t[i,0]-[tt,0,rr]))<5e-8
                for j,(tt,tr,rr) in enumerate(t[i]):
                    mass=g.r*(1-rr)/2
                    out.writerow([m,L,j,*['%.12g'%x for x in [tt,tr,rr,tt*rr-tr*tr,mass,s,err[i,j]]]])
                if L in (8,32,128,512):print(L,'G',t[i,0].round(6),'m',np.round(g.r*(1-t[i,:,2])/2,6))
            assert err.max()<5e-7
if __name__=='__main__':main()
