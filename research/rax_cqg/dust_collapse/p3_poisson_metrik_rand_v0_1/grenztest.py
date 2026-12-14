# SPDX-License-Identifier: Apache-2.0
"""Compare the four analytic limits with finite-L quadrature. No parameter fit."""
import csv,sys
import numpy as np
import radial as ref
from pathlib import Path

def patches(n):
    # Gauss-Legendre with cubic grading on both coordinates of each patch.
    z,w=ref.nodes(n)
    w=3*w*z**2
    z=z**3
    for ext in (False,True):
        for hi in (False,True):
            q=(z[:,None]+int(hi))*.5
            cuts=[q*0]
            if hi: cuts.extend([q-.5,0*q+.5])
            cuts.append(q)
            for j,(a,b) in enumerate(zip(cuts,cuts[1:])):
                p=a+(b-a)*z
                W=.5*w[:,None]*w*(b-a)
                Q=np.broadcast_to(q,p.shape)
                yield ext,not(ext and hi and j==0),*(t.ravel() for t in ((Q,p,W) if ext else (p,Q,W)))

def predictions(m):
    model=ref.Model(m)
    s,r=model.s,model.r
    full=np.array([-1,s,1-s*s])
    split=np.array([-1.5,1.5*s,(1-3*s*s)/2])
    inside=full/2-np.array([1,1-s,(1-s)**2])/4
    def matrix(v):return np.r_[v,r*(1-v[2])/2]
    out=np.array([matrix(v) for v in (full,split,inside,full)])
    assert abs(out[1,3]-(r/4+1.5*m)) < 1e-12
    assert abs(out[0,3]-m)<1e-12
    return out

def check():
    ref.SCALES=(512,2048,8192,32768)
    ref.patches=patches
    rows=[]
    for m in ref.MASSES:
        target=predictions(m)
        lo,_=ref.expectation(m,88,10)
        hi,_=ref.expectation(m,132,15)
        r=ref.Model(m).r
        def mass(x):return np.concatenate((x,r/2*(1-x[:,:,2:3])),axis=2)
        err=np.abs(mass(lo)-mass(hi))
        print('M',m,'max quadrature change',err.max(),'max deviation by scale',
              np.max(abs(mass(hi)-target),axis=(1,2)),flush=True)
        for i,L in enumerate(ref.SCALES):
            for j in range(4):
                rows.append([m,L,j,*mass(hi)[i,j],*target[j],err[i,j].max()])
    return np.array(rows)

if __name__=='__main__':
    data=check()
    p=Path(__file__).with_name('Grenztest.csv')
    if '--record' in sys.argv:
        np.savetxt(p,data,delimiter=',',fmt='%.13g',comments='',
            header='M,L,cut,TT,TR,RR,mass,lim_TT,lim_TR,lim_RR,lim_mass,max_order_change')
    else:
        np.testing.assert_allclose(data,np.loadtxt(p,delimiter=',',skiprows=1),atol=1e-6,rtol=1e-6)
        print('PASS Grenztest.csv')
