# SPDX-License-Identifier: Apache-2.0
"""Use actual points and strict intervals. No input from the previous simulation."""
import csv,math,sys
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import numpy as np
from numpy.polynomial.legendre import leggauss

B={2:[1,-2,1],4:[1,-9,16,-8]}
R=20000
SEED=27182818

def h(d,n,p):
    return sum(b*math.comb(n,j)*p**j*(1-p)**(n-j) for j,b in enumerate(B[d]) if j<=n)

def cloud(d,n,b,rng):
    if d==2:
        x,y=rng.random((2,b,n))
        rel=(x[:,:,None]>x[:,None,:])&(y[:,:,None]>y[:,None,:])
        return rel,x>y,(((x-y)/2)**2)[:,:,None]
    u=rng.random((b,n))**.25
    v=rng.normal(size=(b,n,3))
    v*=((u*rng.random((b,n))**(1/3))/np.linalg.norm(v,axis=2))[:,:,None]
    t=u[:,:,None]-u[:,None,:]
    dist2=sum((w[:,:,None]-w[:,None,:])**2 for w in v.transpose(2,0,1))
    rel=(t>0)&(t*t>dist2)
    return rel,v[:,:,2]>0,np.stack([u*u,v[:,:,2]**2,v[:,:,0]**2],axis=2)

def exact():
    # Fixed nested chain, arbitrary side marks. Enumerate all global thinnings.
    n=8
    side=[0,0,0,1,0,1,0,1]
    for d,p,split in product((2,4),(Q(1,5),Q(1,2),Q(1)),(0,1)):
        J=[[k for k in range(i) if not split or side[k]==side[i]] for i in range(n)]
        avg=Q(0)
        for m in product((0,1),repeat=n):
            val=0
            for i in range(n):
                j=sum(m[k] for k in J[i])
                if m[i] and j<len(B[d]): val+=(i+1)*B[d][j]
            avg+=p**sum(m)*(1-p)**(n-sum(m))*val
        assert avg==sum(p*(i+1)*h(d,len(I),p) for i,I in enumerate(J))
    print('PASS exact thinning, 12 cases with 256 subsets each')

def target(d,L,split,n=100):
    t,w=leggauss(n)
    t,w=(t+1)/2,w/2
    if d==2:
        f=t-split*t*t/2
        return np.array([L**2/2*np.dot(w,(1-t)**2*np.exp(-L*f)*(1-L*f))])
    q=t[:,None]
    F=1-split*(1-t)**2*(1+2*t)/(2*(1+t)**2)
    z=L*q**4*(1-t**2)**2*F
    k=w[:,None]*w*np.exp(-z)*(1-9*z+8*z*z-4*z**3/3)
    a=q*q*(1-q**3)/3
    c=q**4*(1-q)
    return 384/math.sqrt(math.pi)*L**1.5*np.array([(k*b).sum() for b in (a,c*t*t,(a-c)/2)])

def run(d,L,p,rng):
    z=(L if d==2 else 8*L)/p
    alpha=4*L if d==2 else 2*math.sqrt(24*L/math.pi)/math.sqrt(6)
    nn=rng.poisson(z,size=R)
    tab=np.array([h(d,i,p) for i in range(int(nn.max())+1)])
    rows=[]
    for n,reps in enumerate(np.bincount(nn)):
        while reps:
            b=min(128,reps)
            rel,side,fields=cloud(d,n,b,rng)
            same=side[:,:,None]==side[:,None,:]
            nf=rel.sum(2)
            ns=(rel&same).sum(2)
            assert np.array_equal(nf,ns+(rel&~same).sum(2))
            rows.append(np.stack([alpha*p*(tab[k][:,:,None]*fields).sum(1) for k in (nf,ns)],axis=1))
            reps-=b
    vals=np.concatenate(rows,axis=0)
    assert vals.shape[0]==R
    refs=[target(d,L,i) for i in [0,1]]
    for i in [0,1]:
        np.testing.assert_allclose(refs[i],target(d,L,i,64),atol=1e-10)
    for label,x,ref in [('full',vals[:,0],refs[0]),('split',vals[:,1],refs[1]),
                       ('split-full',vals[:,1]-vals[:,0],refs[1]-refs[0])]:
        for col,f in enumerate(('RR',) if d==2 else ('TT','ZZ','XX')):
            avg=x[:,col].mean()
            se=x[:,col].std(ddof=1)/math.sqrt(R)
            yield [d,L,p,R,label,f,ref[col],avg,se,(avg-ref[col])/se]

if __name__=='__main__':
    exact()
    rng=np.random.Generator(np.random.PCG64(SEED))
    table=[r for d,L in ((2,16),(4,4)) for p in (1.,.5) for r in run(d,L,p,rng)]
    path=Path(__file__).with_name('Streuung.csv')
    print('Clouds',4*R,'rows',len(table),'max absolute discrepancy in estimated SE',max(abs(x[-1]) for x in table))
    if '--record' in sys.argv:
        with path.open('w',newline='') as out:
            w=csv.writer(out,lineterminator='\n')
            w.writerow('dimension,scale,p,draws,mode,field,integral,mean,se,standardized'.split(','))
            w.writerows(table)
    else:
        with path.open() as f:
            rows=list(csv.reader(f))[1:]
        assert len(rows)==len(table)
        for r,x in zip(rows,table):
            assert r[:6]==list(map(str,x[:6]))
            np.testing.assert_allclose(np.array(r[6:],float),x[6:],atol=1e-9,rtol=1e-9)
        print('PASS Streuung.csv')
