# SPDX-License-Identifier: Apache-2.0
"""Virtuelle Instrumente an der alten X6-Wirkung und gesonderte Newton-Kontrolle."""
from fractions import Fraction as Q
from antwort import S
I=range(8,11)
def pulse(q,x,a):
    n=q.n
    def val(i,t=0,b=0,cut=False):
        v=x[:2*n]
        for j in range(i,11 if cut else i+1):v[j]+=t*a
        v[n+i]+=S*b*a
        return q.action(v,False)[0]
    f=[];g=[];h=[]
    for i in I:
        f.append((val(i,-1,cut=True)-val(i,1,cut=True))/(2*a))
        g.append((val(i,b=-1)-val(i,b=1))/(2*a))
        h.append((val(i,-1,1)+val(i,1,-1)-val(i,1,1)-val(i,-1,-1))/(4*a*a))
    return dict(p=[x[i]-x[i-1]for i in I],f=f,g=g,h=h)
def moments(q,t):
    # Weder w8,w9,w10 noch f,g oder d sind Eingaben von h.
    assert len(t)==q.n
    return [S*sum(c*(t[i]-t[l])for(l,j),c in q.c.items()if j==i)for i in I]
def state(q,x):
    n=q.n;t=x[:n];w=x[n:2*n]
    p=[t[i]-t[i-1]for i in I];y=[w[i]/S for i in I]
    g=[S*(19+sum(c*(t[i]-t[l])*(t[i]-t[l])for(l,j),c in q.c.items()if j==i))/2 for i in I]
    f=[sum(w[j]*c*(t[j]-t[l])for(l,j),c in q.c.items()if i<=j<=10 and l not in range(i,11))for i in I]
    h=moments(q,t)
    return dict(p=p,y=y,g=g,f=f,h=h,d=[v-u for u,v in zip(p,y,strict=True)],contrast=[w[9]-w[8]])
def newton(q,r,F,G):
    # Unabhängige Lösung der sechs Originalzeilen in t und w, ohne H oder Impulsinversion.
    n=q.n;x=q.x[:2*n];indices=[*I,n+8,n+9,n+10]
    for it in range(12):
        _,J,A=q.action(x)
        for i in I:
            J[i]+=F[i-8]-(F[i-7] if i<10 else 0)
            J[n+i]+=G[i-8]/S
        rows=[J[i]for i in indices];B=r.take(A,indices,indices)
        L=r.Rproposal(B);step=r.mv(L,rows)
        rad=Q('1e-35');error=r.norm(step)
        if error<Q('1e-48'):
            contraction=r.defect(L,B)+r.op(L)*q.L*rad
            assert contraction<Q('1e-23') and error+contraction*rad<rad
            assert min(x[j]-x[i] for i,j in q.c)>2*rad
            assert all(rad<x[n+i]<1-rad for i in I)
            return x,rad,dict(steps=it,radius=str(rad),norm=r.box(error,0,56)[1],
                 contraction=r.box(contraction,0,40)[1],solution=[str(x[i])for i in indices])
        for i,d in zip(indices,step,strict=True):x[i]=Q(round((x[i]-d)*10**65),10**65)
    raise ValueError('Kontraktion fehlt')
def rotate(q,x,u):
    v=x[:2*q.n]
    a,b=x[8]-x[11],x[8]-x[16]
    v[11]=x[8]-((1-u*u)*a-2*u*b)/(1+u*u)
    v[16]=x[8]-(2*u*a+(1-u*u)*b)/(1+u*u)
    before=state(q,x);h=moments(q,v[:q.n])
    v[q.n+8]*=before['h'][0]/h[0]
    assert min(v[j]-v[i] for i,j in q.c)>0 and 0<v[q.n+8]<1
    after=state(q,v)
    assert all(after[k]==before[k]for k in ('f','p','g'))
    assert all(after[k][0]!=before[k][0] and after[k][1:]==before[k][1:]for k in ('h','d','y'))
    assert pulse(q,v,Q(1,1024))=={k:after[k]for k in ('f','g','h','p')}
    return after
