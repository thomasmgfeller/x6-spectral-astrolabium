# SPDX-License-Identifier: Apache-2.0
"""Ein skalares Feld auf der markierten Kette und auf dem zweiten Ausgang."""
from fractions import Fraction as Q
from functools import lru_cache
import json

def enc(data):
    return (json.dumps(data,indent=2,ensure_ascii=False,sort_keys=True)+'\n').encode()

def check_order(q,mask):
    n=q.n
    assert mask==[sum(1<<i for i,j in q.c if j==k) for k in range(n)]
    links={j:sorted(i for (i,k),mid in q.mid.items() if k==j and not mid)for j in range(n)}
    assert [links[i]for i in (8,9,10,n-1)]==[[7],[8],[9],list(range(23,n-1))]
    assert {i for i in links if not links[i]}=={0}
    @lru_cache(None)
    def height(i):return 0 if not i else 1+max(map(height,links[i]))
    assert height(n-1)==8
    assert not any((i,j) in q.c or (j,i) in q.c for i in [7,8,9,10] for j in [n-1])
    assert {i for i in range(n) if not any(l==i for l,k in q.c)}=={10,n-1}
    assert {i:a for (i,j),a in q.c.items() if j==10 and a}=={9:1,8:-9,7:16,14:-8,18:-8,19:-8,22:-8}
    return height(n-1)

class Model:
    def __init__(self,q,r,mask,k=128,m=4):
        self.h=check_order(q,mask)
        n=q.n
        self.q,self.n,self.r,self.s,self.k,self.m=q,n,r,q.x[n+7],Q(k),Q(m)
        self.U=q.U+q.B+list(range(2*n,2*n+4))
        self.D=len(self.U)
        assert self.D==2*n-9 and len(set(self.U))==self.D
        self.seed=q.x.copy()+[Q(0)]*4
        self.quad=[]
        for i,z in zip([8,9,10,n-1],range(2*n,2*n+4),strict=True):
            p={z:1,z-1:-1} if i in (9,10) else {z:1}
            e={z:1,i:-1,i-1:1} if i!=n-1 else {z:1,i:-Q(1,self.h),0:Q(1,self.h)}
            rho={z:1,n+i:-1/self.s} if i!=n-1 else {z:1}
            self.quad.extend([(self.k*self.m,p,0),(-self.k,e,1),(-self.k,rho,int(i!=n-1))])
    def action(self,x,prep,W=2048,der=True):
        a,b,c=prep;n=self.n
        v,g,H=self.q.action(x[:2*n],der)
        g.extend([Q(0)]*4)
        if der:
            for l in H:l.extend([Q(0)]*4)
            H.extend([[Q(0)]*len(g)for _ in range(4)])
        for k,d,o in self.quad:
            u=o+sum(y*x[i]for i,y in d.items())
            v+=k*u*u/2
            for i,y in d.items():
                g[i]+=k*y*u
                if der:
                    for j,z in d.items():H[i][j]+=k*y*z
        km=self.k*self.m
        v+=km*(a*a+c*c)/2+(W-2048)*(x[3]-Q(19,6))
        g[3]+=W-2048
        for i,u in zip([2*n,2*n+2,2*n+3],[a,b,c],strict=True):
            v-=km*u*x[i];g[i]-=km*u
        return v,g,H
    def matrix(self,H,inverse):
        A=self.r.take(H,self.U,self.U)
        if inverse:
            # p15=p22=p17+p20=0. Variiere t17 und −t20 gemeinsam.
            for i,row in zip(self.U,A,strict=True):
                row[self.U.index(17)]-=row[self.U.index(20)]
                for z,j in zip([15,22,20],[2*self.n,2*self.n+2,2*self.n+3],strict=True):
                    row[self.U.index(z)]=-self.k*self.m*int(i==j)
        return A
    def move(self,x,prep,y,inverse):
        out=x.copy();p=list(prep)
        for i,v in zip(self.U,y,strict=True):
            if inverse and i in (15,22,20):p[(15,22,20).index(i)]+=v
            else:
                out[i]+=v
                if inverse and i==17:out[20]-=v
        return out,p
    def solve(self,params=None,W=2048,seed=None):
        inverse=params is None;r=self.r
        x=self.seed.copy() if seed is None else seed.copy()
        p=[Q(0)]*3 if inverse else list(params)
        for it in range(20):
            _,g,H=self.action(x,p,W)
            A=self.matrix(H,inverse)
            R=r.Rproposal(A)
            y=r.mv(R,[g[i]for i in self.U])
            if r.norm(y)<Q('1e-56'):break
            if it==19:raise ValueError('Newton')
            x,p=self.move(x,p,[-Q(round(t*10**84),10**84)for t in y],inverse)
        if inverse:
            assert x[15]==self.seed[15] and x[22]==self.seed[22]
            assert x[17]+x[20]==self.seed[17]+self.seed[20]
            u,v,w,z=self.q.controls(x)
            assert u==z==v+w==0
        else:assert list(params)==p
        assert all(x[i]==self.seed[i] for i in range(len(x)) if i not in self.U)
        rad=Q('1e-40')
        M=r.op(R);d=r.defect(R,A)
        c=d+M*self.q.L*rad
        assert c<Q('1e-18') and r.norm(y)+c*rad<rad
        info=dict(iterations=it,dimension=self.D,preconditioner_norm_max=r.ceil(M),
            lipschitz=str(self.q.L),radius='1e-40',q_max=r.box(c,0,35)[1],
            step_max=r.box(r.norm(y),0,64)[1],raw_max=r.box(r.norm([g[i]for i in self.U]),0,65)[1])
        return x,p,info,R
