# SPDX-License-Identifier: Apache-2.0
"""Zwei unabhängig einstellbare Federstärken. Zertifikat um den Zustand ohne Feder."""
from pathlib import Path
import sys,json
from functools import lru_cache
from fractions import Fraction as Q
from math import floor,ceil
ROOT=Path(__file__).resolve().parent
V=ROOT/'vorstudie'
sys.path.insert(0,str(V))
from federn import Model,ref,op,norm,controls,basic,K,Z,dec,inv,defect
from messung import refs,make,after,L,kette,project
from versuch import fmt,raw
D=10**84
RAD=Q('1e-54')
L0=2**56
WEIGHTS=L.WEIGHTS
@lru_cache(None)
def inputs():
    ps={k:v[0]['params']for k,v in ref().items()}
    for f in (V/'vorstudie/zusatz.json',V/'vorstudie/vorstudie/gegenprobe/contrast.json'):
        ps.update({k:i['p']for k,i in json.loads(f.read_text()).items()})
    d={k:(n,X,kap,r,kr,list(map(Q,ps[k])))for k,n,X,kap,r,kr in refs()}
    assert len(d)==63 and all(v[2]==v[-1][0]for v in d.values())
    return d
def sparse(A):
    return [[(j,floor(a*D))for j,a in enumerate(row)if a]for row in A]
class Versuch:
    def __init__(self,k,W):
        n,X,kap,r,kr,p=inputs()[k]
        self.k=k;self.n=n;self.W=W;self.r=r;self.kr=kr;self.kap=kap;self.p=p
        x=self.x=list(map(Q,X[{2042:1,2054:2}[W]]))
        self.ref=X[3]
        q=Model(n);q.idx=[1,2]+q.idx;self.q=q
        assert x[1]==1 and x[2]==2+Q(32,K)
        if kr:g,A,U=basic(q,x,p,W)
        else:
            g,A,U=q.eq(x,p,W)
            U=[row[2:]for row in U]if k.startswith('C')else None
        assert not any(any(v for v in row) for row in (U or [])[:2])
        self.e=Q('1e-62')if U is not None else Q(0)
        self.u=op(U)if U else Q(0)
        self.M=op(A[:2])
        self.G=[floor(v*D)for v in g]
        self.A=sparse(A)
        self.idx=q.idx
        self.links=[(a,j,n+j,int(c*D))for a,j,c in q.r]
        assert all((c*D).denominator==1 for a,j,c in q.r)
        size=len(A)
        A[:2]=[[Q(i==j)for j in range(size)]for i in range(2)]
        R=[[Q(round(Q(v)*D),D)for v in row] for row in inv([list(map(dec,row))for row in A])]
        self.R=sparse(R)
        self.err=defect(R,A)
        self.rt=op([row[:2]for row in R]);self.rb=op([row[2:]for row in R])
        assert self.err<Q('1e-65') and self.rt<4000000 and self.rb<60000
        assert size<50 and q.L<640 and self.M<300 and self.u<500
        # Lineare Antwort auf die beiden Nachgiebigkeiten, normiert auf 2^56.
        self.sens={j:[R[self.idx.index(n+j)][i]*g[i]/L0 for i in range(2)]for j in WEIGHTS}
    def correction(self,d,pair):
        # Exaktes quadratisches Restpolynom auf den skalierten Ganzzahlen.
        v=[0]*len(self.x)
        for j,y in zip(self.idx,d,strict=True):v[j]=y
        h=[0]*len(v)
        for a,j,m,c in self.links:
            u=v[j]-v[a]
            z=2*c*u*v[m]
            h[a]+=z;h[j]-=z;h[m]-=c*u*u
        y=[w+sum(c*d[i]for i,c in row)//D+h[j]//(2*D*D)
           for row,w,j in zip(self.A,self.G,self.idx,strict=True)]
        for i in range(2):y[i]=d[i]-y[i]//pair[i]
        return [sum(c*y[i]for i,c in row)//D for row in self.R]
    def state(self,pair):
        assert len(pair)==2 and all(type(z)is int and z>0 for z in pair)
        d=[0]*len(self.idx)
        for _ in range(24):
            u=self.correction(d,pair)
            if norm(u)<10**25:break
            d=[v-w for v,w in zip(d,u)]
        else:raise ArithmeticError('Iterationsgrenze')
        rho=Q(norm(d),D)+RAD
        assert rho<Q('1e-5')
        # Die ersten zwei Zeilen sind durch -Λ dividiert. Sie enthalten keine
        # unbekannten Materialparameter. Gitterfehler je Restzeile < 10/D.
        alpha=self.err+self.rt*(self.M+self.q.L*rho)/min(pair)+self.rb*(self.q.L*rho+10**6*self.e)
        beta=Q(norm(u)+1,D)+(self.rt+self.rb)*Q(10,D)+self.rb*(self.u+10**6*rho)*self.e
        assert alpha<1 and beta+alpha*RAD<RAD,(self.k,pair,float(alpha),float(beta))
        x=self.x.copy()
        for j,v in zip(self.idx,d):x[j]+=Q(v,D)
        assert all(x[j]-x[i]>2*RAD for i,j in self.q.E)
        assert all(RAD<x[self.n+j]<1-RAD for j in range(self.n)if j not in Z)
        return x,alpha,beta
    def packet(self,x,pair,d=46,delta=0):
        def rnd(v,e,r):
            s=fmt(v,e)
            assert abs(Q(s)-v)+r<Q(1,2*10**e),(self.k,self.W,pair,d,delta)
            return s
        a=dict(zeiten={str(j):rnd(x[j],d,RAD)for j in (1,2)+L.TIMES},
               W=self.W,fehler='5e-'+str(d+1),feder=list(pair))
        if delta:a.update(differenz=rnd(x[17]-x[20],delta,2*RAD),differenzfehler='5e-'+str(delta+1))
        return a
