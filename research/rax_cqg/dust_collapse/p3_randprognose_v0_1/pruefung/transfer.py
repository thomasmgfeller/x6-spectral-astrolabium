# SPDX-License-Identifier: Apache-2.0
"""Vorwärtsrechnung ausschliesslich mit dem rekonstruierten Zustand und den bekannten Gleichungen."""
from fractions import Fraction as Q
from frueh import K,Z,H,S

def mid(x):
    return Q(round((x.l+x.h)*10**48/2),10**48)
def narrow(v):
    return Q(round(v*10**60),10**60)
def sub(x,y):
    return [a-b for a,b in zip(x,y,strict=True)]
def minus(A,B):
    return [sub(x,y) for x,y in zip(A,B,strict=True)]
def scale(x,d):
    return [d*u for u in x]
def lin(x,y,z,t):
    return [a+t*(b+t*c) for a,b,c in zip(x,y,z,strict=True)]
def scatter(U,x,w):
    a=x.copy()
    for i,v in zip(U,w,strict=True):a[i]=v
    return a
def contrast(n,x):
    return (x[n+8]-x[n+9])/(x[n+8]+x[n+9])
def delta(n,x):
    return x[n+9]-x[n+8]

def public(r,q):
    # Keine späten Startwerte aus der Referenz in der Vorwärtsrechnung.
    base=object.__new__(r.Case)
    for a in ('n','U','B','c','mid','L','tau','F'):
        setattr(base,a,getattr(q,a))
    n=q.n
    base.x=[Q(0)]*(2*n)
    base.x[:3]=[Q(0),Q(1),2+Q(32,K)]
    base.x[n:n+4]=[Q(1,8)]*4
    base.x[n+7]=S;base.x[-1]=H
    return base

def curve(r,rf,q,mask,obs):
    n=obs['n'];assert n==q.n
    theta=obs['theta']
    k,m,*p=map(mid,theta)
    model=rf.Model(q,r,mask,k,m)
    U=model.U
    x=[mid(y) if i in U else model.seed[i]for i,y in enumerate(obs['state'])]
    assert all(o.covers(x[i])for i,o in enumerate(obs['state']) if i not in U)
    def at(y,W):
        _,g,J=model.action(y,p,W)
        return [g[i] for i in U],model.matrix(J,False)
    G,A=at(x,2048)
    M=r.Rproposal(A)
    v=[narrow(-13*row[U.index(3)]) for row in M]
    zero=[Q(0)]*len(x)
    V=scatter(U,zero,v)
    pa=at(lin(x,V,zero,1),2048)[0];mi=at(lin(x,V,zero,-1),2048)[0]
    quad=[(a+b)/2-c for a,b,c in zip(pa,mi,G,strict=True)]
    u=[narrow(-t)for t in r.mv(M,quad)]
    Y=scatter(U,zero,u)
    return x,V,Y,M,at,model,theta

def certify(r,rf,q,mask,obs,box):
    x,V,Y,M,at,f,theta=curve(r,rf,q,mask,obs)
    n=f.n;U=f.U
    # Das vorkonditionierte Residuum ist ein Polynom höchstens vierten Grades.
    G,A=at(x,2048)
    def sample(l):
        g,J=at(lin(x,V,Y,l),2048+13*l)
        return r.mv(M,g),J
    c0=r.mv(M,G)
    cp,Ap=sample(Q(1));cm,Am=sample(Q(-1))
    hp,_=sample(Q(1,2));hm,_=sample(Q(-1,2))
    residual=[]
    for z,p,m,h,b in zip(c0,cp,cm,hp,hm,strict=True):
        e=(p+m)/2-z;o=(p-m)/2
        e2=(h+b)/2-z;o2=h-b
        c3=4*(o-o2)/3;c4=4*(e-4*e2)/3
        residual.append(abs(z)+abs(o-c3)+abs(e-c4)+abs(c3)+abs(c4))
    R0=r.mm(M,A);Rp=r.mm(M,minus(Ap,A));Rm=r.mm(M,minus(Am,A))
    # κ, κm und die drei Randlasten treten affin ein.
    def parts(k,m):
        h=rf.Model(q,r,mask,k,m)
        _,g,J=h.action(x,[Q(0)]*3,2048)
        return [g[i]for i in U],h.matrix(J,False)
    old=parts(0,0);one=parts(1,0);both=parts(1,1)
    uncertainties=[(theta[0]-f.k).upper(),(theta[0]*theta[1]-f.k*f.m).upper()]
    loads=[(theta[0]*theta[1]*a-f.k*f.m*mid(a)).upper() for a in theta[2:]]
    h_extra=[0]*len(U)
    for eps,(g1,J1),(g0,J0) in zip(uncertainties,(one,both),(old,one),strict=True):
        B=r.mm(M,minus(J1,J0))
        for vec in (r.mv(M,sub(g1,g0)),r.mv(B,[V[j] for j in U]),r.mv(B,[Y[j] for j in U])):
            for i,t in enumerate(vec):residual[i]+=eps*abs(t)
        for i,row in enumerate(B):h_extra[i]+=eps*sum(map(abs,row))
    rho=Q('1e-11')
    bounds=[];err=[Q(0)]*len(x)
    for i,j in enumerate(U):
        residual[i]+=sum(e*abs(M[i][U.index(l)])for e,l in zip(loads,[2*n,2*n+2,2*n+3],strict=True))
        const=sum(abs(int(i==l)-a)for l,a in enumerate(R0[i]))
        # Für reelle a,b gilt (|a+b|+|a−b|)/2 = max(|a|,|b|).
        line=sum(max(abs(a),abs(b))for a,b in zip(Rp[i],Rm[i],strict=True))
        d=const+line+h_extra[i]+sum(map(abs,M[i]))*q.L*rho
        bounds.append(d);err[j]=residual[i]+rho*d
    contraction=max(bounds)
    assert contraction<1 and max(residual)+rho*contraction<rho,(float(contraction),float(max(residual)))
    assert all((z-a).upper()<rho for z,a in zip(obs['state'],x,strict=True))
    span=[abs(v)+abs(u)+e for v,u,e in zip(V,Y,err,strict=True)]
    assert min(x[j]-x[i]-span[j]-span[i]for i,j in q.c)>Q(9,100)
    assert min(x[n+j]-span[n+j] for j in range(n)if j not in Z)>0
    assert max(x[n+j]+span[n+j] for j in range(n))<1
    assert all(x[n+j]==span[n+j]==0 for j in Z)
    eD=err[n+8]+err[n+9]
    minsum=x[n+8]+x[n+9]-span[n+8]-span[n+9]
    eC=2*eD/minsum
    # Die Steller innerhalb der Röhre einzeln enger begrenzen.
    ep=[K*(err[j]+sum(err[l]for l in Z)/5)for j in Z]
    return dict(x=x,V=V,Y=Y,rho=rho,bounds=err,ep=ep,contraction=contraction,
                residual=max(residual),eC=eC,eD=eD)

def forecast(curve,q,W):
    n=q.n
    y=lin(curve['x'],curve['V'],curve['Y'],Q(W-2048,13))
    c=contrast(n,y);d=delta(n,y)
    ps=q.controls(y)
    lower=max(abs(t)-e for t,e in zip(ps,curve['ep'],strict=True))
    upper=max(abs(t)+e for t,e in zip(ps,curve['ep'],strict=True))
    status='PASS' if upper<Q('1e-7')else 'OUT' if lower>Q('1e-7')else 'OPEN'
    return y,c,d,status,lower,upper
