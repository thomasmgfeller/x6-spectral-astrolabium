# SPDX-License-Identifier: Apache-2.0
"""Stationäre Kopplung des vollständigen X6-Feldes mit Weltlinien und Leser."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from netz import *
M=Q(3,4)
TAG=Q(1,16)
RAD=Q('1e-48')
# Der ganzzahlige Index bezieht sich auf die lexikographische Reihenfolge der Wege.
I=[0,1,2,3,5,6,7]
class Joint:
    def __init__(self,name='V25-',W=2042):
        q=self.q=Versuch(name,W)
        self.x0=q.state(pair)[0]
        assert q.kr and q.e==Q('1e-62')
        self.side=0;self.n=q.n;self.d=len(q.idx)
        self.at={k:i for i,k in enumerate(q.idx)}
        self.f=self.d+len(I)
        self.live={j:self.d+i for i,j in enumerate(I)}
        self.j=self.f+1
        self.entry=active(I,M)[0]
        self.edgepaths={e:[k for k,p in enumerate(P)if e in p]for e in E}
        assert self.edgepaths[16,18]==[6]and self.edgepaths[16,19]==[7]
        assert set(self.at)==set(range(1,self.n))|{self.n+i for i in range(4,self.n-1) if i not in (*Z,7)}|set(range(2*self.n,2*self.n+4))
    def start(self):
        nu=D[0]-sum(a*b for a,b in zip(G[0],self.entry))
        return [self.x0[i]for i in self.q.idx]+[self.entry[i]for i in I]+[nu,Q(1,2)]
    def unpack(self,v):
        x=self.x0.copy();y=[Q(0)]*13
        for i,h in self.at.items():x[i]=v[h]
        for k,h in self.live.items():y[k]=v[h]
        return x,y,v[self.f],v[self.j]
    def eq(self,v,g,eta,load):
        q=self.q;n=self.n
        x,y,nu,z=self.unpack(v)
        dx,H,T=basic(q.q,x,q.p,q.W)
        for i,L in enumerate(pair):
            dx[i]-=L*(x[i+1]-q.x[i+1]);H[i][i]-=L
        dx[self.at[10]]+=load
        dx[self.at[7]]-=load
        J=self.f+2;zero=Q(0)
        H=[r+[zero]*(J-self.d)for r in H]+[[zero]*J for _ in range(J-self.d)]
        grad=[sum(u*w for u,w in zip(row,y))-length+nu for row,length in zip(G,D)]
        for k,h in self.live.items():
            for l,m in self.live.items():H[h][m]=G[k][l]
            H[h][self.f]=H[self.f][h]=Q(1)
        # Contribution -g q_e w_b (t_b-t_a)^2 / 2.
        for (a,b),paths0 in self.edgepaths.items():
            mass=sum(y[k] for k in paths0)
            w=x[n+b];t=x[b]-x[a]
            r=g*mass
            for k in paths0:grad[k]-=g*w*t*t/2
            idx=self.at
            for m,s in ((a,1),(b,-1)):
                if m not in idx:continue
                u=idx[m]
                dx[u]+=s*r*w*t
                for l,e in ((a,1),(b,-1)):
                    if l in idx:H[u][idx[l]]-=s*e*r*w
                if n+b in idx:
                    H[u][idx[n+b]]+=s*r*t;H[idx[n+b]][u]+=s*r*t
                for k in paths0:
                    if k in self.live:
                        h=self.live[k];H[u][h]+=s*g*w*t;H[h][u]+=s*g*w*t
            if n+b in idx:
                u=idx[n+b];dx[u]-=r*t*t/2
                for k in paths0:
                    if k in self.live:
                        h=self.live[k];H[u][h]-=g*t*t/2;H[h][u]-=g*t*t/2
        # Mischregel + minimierter Zeiger. Keine Wegwahl wird vorgegeben.
        A,B=y[6:8];F=A+B;d=F*z-A
        for k,vk in ((6,z-1),(7,z)):
            h=self.live[k];grad[k]+=d*vk
            for l,vl in ((6,z-1),(7,z)):H[h][self.live[l]]+=vk*vl
            H[h][self.j]=H[self.j][h]=vk*F+d
        H[self.j][self.j]=F**2-eta
        vec=dx+[grad[i]for i in I]+[sum(y)-M,d*F-eta*(z-self.side)]
        assert all(H[i][j]==H[j][i] for i in range(J)for j in range(i))
        return vec,H,T,grad
    def approximate(self,g,eta,load):
        v=self.start()
        for k in range(12):
            f,H,*_=self.eq(v,g,eta,load)
            dv=solve([list(map(dec,row))for row in H],[[dec(t)]for t in f])
            if max(abs(Q(t[0]))for t in dv)<Q('1e-65'):return v
            v=[round(j-Q(t[0]),85)for j,t in zip(v,dv,strict=True)]
        raise ValueError('Newton')
    def certify(self,v,g,eta,load):
        q=self.q
        f,H,T,grad=self.eq(v,g,eta,load)
        x,y,nu,z=self.unpack(v)
        R=[[round(Q(h),82) for h in row] for row in inv([list(map(dec,row)) for row in H])]
        nr=op(R);er=defect(R,H)
        assert q.q.L<640 and q.e==Q('1e-62') and op(T)<500
        assert norm(v)<16 and norm(x)<16 and max(abs(x[j]-x[i])for i,j in E)<16
        assert 0<=eta<=Q(1,256) and abs(g)<=Q('1e-8') and self.side in (0,1)
        assert len(E)==33 and len(P)==13 and len(v)<=56
        # uniformer Lipschitzfaktor für die gesamte Jacobi-Matrix einschliesslich Markierung
        alpha=er+nr*(10**6*RAD+10**6*q.e)
        beta=norm(mv(R,f))+nr*op(T)*q.e
        assert alpha<1 and beta+alpha*RAD<RAD
        assert all(x[i]==self.x0[i] for i in range(len(x)) if i not in q.idx)
        gap=min(x[j]-x[i]for i,j in q.q.E)-2*RAD
        wmin=min(x[self.n+j]for j in range(self.n)if j not in Z)-RAD
        assert wmin>0 and gap>0 and max(x[self.n:self.n*2])+RAD<1
        assert all(x[self.n+i]==0 for i in Z)
        inactive=min(grad[k]for k in range(13)if k not in I)-10**6*RAD
        slack=min(y[k] for k in I)-RAD
        assert slack>0 and inactive>0 and RAD<z<1-RAD
        A,B=y[6:8];F=A+B
        assert min(A,B)>TAG+RAD and abs(F*z-A)*F<=eta+100*RAD
        assert (F-2*RAD)**2>6*eta
        # Gradienten der Pfade und additive Kosten unabhängig aufsummieren.
        flow={e:sum(y[k]for k in pp)for e,pp in self.edgepaths.items()}
        d=F*z-A
        costs={e:flow[e]-1-g*x[self.n+e[1]]*(x[e[1]]-x[e[0]])**2/2 for e in E}
        costs[16,18]+=(z-1)*d
        costs[16,19]+=z*d
        assert all(grad[k]==nu+sum(costs[e]for e in pp) for k,pp in enumerate(P))
        assert max(costs.values()) < -Q('0.2')-10**6*RAD
        # Kapazitäten, Erhaltung und alle Schnittmengen, getrennt nach Markierung.
        checkcuts(self.n,y,z)
        P0=norm(controls(x));cap=2*K*RAD
        assert abs(P0-Q('1e-7'))>cap
        def change(idx):return max(abs(x[i]-self.x0[i])for i in idx)
        n=self.n
        obs=dict(F=F,A=A,B=B,z=z,z19=1-z,m18=TAG*z,m19=TAG*(1-z),
                 anteil=A/F,P=P0,t16=x[16],w16=x[n+16],dw16=x[n+16]-self.x0[n+16],
                 dt16=x[16]-self.x0[16],dt=change(range(n)),dw=change(range(n,2*n)),
                 dr=change(range(2*n,2*n+4)),mix=d,zeiger=abs(z-self.side)if eta else None)
        assert all(abs(grad[k])<Q('1e-56') for k in I)
        assert abs(sum(y)-M)<Q('1e-60')
        return dict(x=x,wege=y,nu=nu,werte=obs,steller_ok=P0+cap<Q('1e-7'),
            grenze=dict(alpha=up(alpha),beta=up(beta),norm_R=up(nr),defekt=up(er),
                        zeitabstand=down(gap),wmin=down(wmin),reserve=down(inactive),kleinster_weg=down(slack)))
from math import floor,ceil
def up(v):return Q(ceil(v*10**74),10**74)
def down(v):return Q(floor(v*10**55),10**55)
@lru_cache(None)
def cuts(n):
    # Ideale des echten Korridors [0,10] über eine topologische Sortierung.
    V0=sorted({i for e in E for i in e})
    todo=set(V0)-{0,10}
    order=[0]
    while todo:
        v=min(j for j in todo if all(i in order for i,h in E if h==j))
        order.append(v);todo.remove(v)
    L=[{0}]
    for j in order[1:]:
        L.extend([s|{j} for s in L if all(i in s for i,k in E if k==j)])
    assert len({tuple(sorted(a))for a in L})==len(L)
    for s in L:
        for p in P:
            assert sum(i in s and j not in s for i,j in p)==1
            assert not any(i not in s and j in s for i,j in p)
    return len(L)
def checkcuts(n,y,z):
    assert cuts(n)>0
    for h in (z,Q(0),Q(1)):
        mark=[Q(0)]*13;mark[6]=TAG*h;mark[7]=TAG*(1-h)
        assert all(u>=v>=0 for u,v in zip(y,mark))and sum(mark)==TAG
        for w in (mark,y,[u-v for u,v in zip(y,mark)]):
            b=[Q(0)]*n
            for k,p in enumerate(P):
                for i,j in p:b[i]-=w[k];b[j]+=w[k]
            assert b[0]==-sum(w) and b[10]==sum(w)and all(b[j]==0 for j in range(n)if j not in(0,10))
