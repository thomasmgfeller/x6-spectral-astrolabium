# SPDX-License-Identifier: Apache-2.0
"""Reduzierte Feldgleichungen. Keine Eingabe von Ausgangsmessungen oder sechs Lastwerten."""
from fractions import Fraction as Q
import frueh as e
I=(8,9,10)
S=e.S
def near(v,n=70):return Q(round(v*10**n),10**n)
def public(q,r):
    # Nur Modellkoeffizienten, Sollzeiten, feste Anfangsdaten und Indexmengen übernehmen.
    o=object.__new__(r.Case)
    for key in ('n','c','mid','L','U','B','F','tau'):setattr(o,key,getattr(q,key))
    n=q.n
    x=[Q(0)]*(2*n)
    x[:3]=[Q(0),Q(1),2+Q(32,e.K)];x[n:n+4]=[Q(1,8)]*4
    x[n+7]=S;x[-1]=e.H
    o.x=x
    return o
def seed(q):
    n=q.n
    x=q.x.copy()
    assert all(x[i]==0 for i in q.U+q.B)
    # Grobe Newton-Startwerte. Gleiche normierte Gewichte und Linkzeiten auf der Kette.
    for i,v in zip(e.Z,q.tau,strict=True):x[i]=v
    x[3]=Q(19,6);x[7]=Q(7)
    for i in I:x[i]=Q(i);x[n+i]=S
    x[n-1]=Q(10)
    for i,v in zip(q.F,['3.87']*3+['4.73','4.93','4.81','6.34','4','5.02','5','5.227']+['6.45']*(n-24),strict=True):
        x[i]=Q(v);x[n+i]=Q(1,100)
    x[21]+=Q(1,5000) if n==26 else 0
    return x+[Q(0)]*3
def forces(x,n,k,m,prep,linear=False):
    one=int(not linear)
    u=[x[i]-x[i-1]-one for i in I];v=[x[n+i]/S-one for i in I]
    E=(x[n-1]-x[0])/8-one
    d=2*m-2;z=m-2
    if prep is None:
        A,C,T=x[2*n:]
        B=(m*(A+C)-u[1]-v[1])/d
    else:
        a,b,c=[one*p for p in prep]
        P=m*a-u[0]-v[0];R=-u[1]-v[1];L=m*b-u[2]-v[2]
        D=d*d*z-m*m*(d+z)
        A=((d*z-m*m)*P+m*z*R+m*m*L)/D
        B=(m*z*P+d*z*R+m*d*L)/D
        C=(m*m*P+m*d*R+(d*d-m*m)*L)/D
        T=(m*c-E)/z
    Qs=[A,B,C]
    f=[k*(a-b)for a,b in zip(Qs,u,strict=True)]
    g=[k*(a-b)for a,b in zip(Qs,v,strict=True)]
    t=k*(T-E)/8
    params=[2*A-B-(f[0]+g[0])/(k*m),C-B-(f[2]+g[2])/(k*m),T-(2*T-E)/m]
    if prep is not None:assert params==[one*p for p in prep]
    return f,g,t,Qs+[T],params
def add(x,n,k,m,prep,linear=False):
    f,g,t,_,_=forces(x,n,k,m,prep,linear)
    y=[Q(0)]*(2*n)
    for i,a,b in zip(I,f,g,strict=True):
        y[i]+=a;y[i-1]-=a;y[n+i]+=b/S
    y[n-1]+=t;y[0]-=t
    return y

def newton(r,idx,start,equations,move,L):
    x=start.copy()
    for it in range(32):
        v,A=equations(x)
        R=r.Rproposal(A);step=r.mv(R,v)
        if r.norm(step)<Q('1e-51'):break
        x=move(x,[-near(u)for u in step])
    else:raise ValueError('Kein Newton-Einschluss')
    rad=Q('1e-38')
    beta=r.norm(step);c=r.defect(R,A)+r.op(R)*L*rad
    assert beta+c*rad<rad and c<Q('1e-17')
    return x,dict(dim=len(idx),steps=it,radius=str(rad),L=str(L),c=r.box(c,0,37)[1],
                  beta=r.box(beta,0,59)[1],residual=r.box(r.norm(v),0,55)[1]),R
def solve(q,r,k,m,W,prep=None,initial=None,direct=Q(0)):
    n=q.n;idx=q.U+q.B;inverse=prep is None
    seq=seed(q)if initial is None else initial[:2*n]+[Q(0)]*3
    assert k>0 and m>1 and not (inverse and (W!=2048 or initial is not None or direct))
    def move(x,values):
        y=x.copy()
        for i,d in zip(idx,values,strict=True):
            if inverse and i in (15,22,20):y[2*n+(15,22,20).index(i)]+=d
            else:
                y[i]+=d
                if inverse and i==17:y[20]-=d
        return y
    cols=[]
    for j in idx:
        d=move([Q(0)]*len(seq),[Q(i==j)for i in idx])
        col=add(d,n,k,m,prep,True)
        cols.append([col[i]for i in idx])
    C=r.tp(cols)
    def equations(x):
        _,J,A=q.action(x[:2*n])
        L=add(x,n,k,m,prep)
        J[3]+=W-2048;J[7]-=direct;J[8]+=direct
        mat=[[A[i][j]+C[a][b]-(A[i][20]if inverse and j==17 else 0)
                 if not(inverse and j in (15,22,20)) else C[a][b] for b,j in enumerate(idx)]for a,i in enumerate(idx)]
        return [J[i]+L[i]for i in idx],mat
    x,cert,M=newton(r,idx,seq,equations,move,q.L*2)
    f,g,t,qs,params=forces(x,n,k,m,prep)
    if inverse:
        u,v,w,z=q.controls(x)
        assert u==z==v+w==0
    return x[:2*n]+qs,params,cert,M
