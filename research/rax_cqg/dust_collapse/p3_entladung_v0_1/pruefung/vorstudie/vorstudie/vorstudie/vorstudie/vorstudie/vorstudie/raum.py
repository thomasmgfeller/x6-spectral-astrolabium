# SPDX-License-Identifier: Apache-2.0
"""Durchgehender Einschluss und Vergleich mit der linearen Wirkung."""
from kopplung import *
def tube(t,v,g,sols):
    q=t.q; n=t.n
    f,H,T,grad=t.eq(v,g,Q(0),Q(0))
    x,y,nu,z=t.unpack(v)
    R=[[round(Q(h),82) for h in row]for row in inv([list(map(dec,row))for row in H])]
    er=defect(R,H)
    A,B=y[6:8];F=A+B;d=z*F-A
    assert max(abs(z),abs(z-1))<Q('.501')
    eta=Q(1,4096)
    for ux in (10,):
        X=Q(10)**-ux;Y=Q('.001');Z0=Q('.01');s=Q('1e-16')
        radii=[s if i in Z else X for i in q.idx]+[Y]*8+[Z0]
        # weighted row sums
        assert all(abs(x[j]-x[i])<16 for i,j in E)
        assert max(abs(w)for w in x[n:2*n])<1
        assert sum(map(abs,y))<1
        # |variation of J| times box radii
        def tri(a,b,c,u,v,w):return 2*(a*v*w+b*u*w+c*u*v)+3*u*v*w
        DX=640*X**2+33*abs(g)*max(tri(1,1,16,7*Y,X,2*X),tri(1,16,16,7*Y,2*X,2*X)/2)+10**6*q.e*X
        DY=33*abs(g)*tri(1,16,16,X,2*X,2*X)/2
        ZZ=max(z,1-z)
        DD=Y+F*Z0+2*Y*Z0
        Hyy=2*ZZ*Z0+Z0**2
        Hyz=F*Z0+2*(ZZ+Z0)*Y+DD
        Hzz=4*F*Y+4*Y**2+eta
        rhs=[DX]*t.d+[DY]*len(I)+[0,0]
        for k in (6,7):rhs[t.live[k]]+=2*Hyy*Y+Hyz*Z0
        rhs[-1]=Hzz*Z0+2*Hyz*Y
        alpha=[];beta=[]
        for a,r,h in zip(R,radii,mv(R,f)):
            a=list(map(abs,a))
            alpha.append((er*Z0+sum(b*c for b,c in zip(a,rhs)))/r)
            beta.append((abs(h)+a[-1]*eta*ZZ+sum(a)*op(T)*q.e)/r)

        assert max(alpha)<Q('.11') and max(beta)<Q('.52') and max(alpha)+max(beta)<1
        assert all(abs(u-h)+RAD<r for sol in sols for u,h,r in zip(sol,v,radii,strict=True))
        assert min(x[j]-x[i]for i,j in q.q.E)>2*X
        assert all(X<x[n+j]<1-X for j in range(n)if j not in Z)
        assert norm(controls(x))+2*K*s<Q('1e-7')
        assert min(y[k]for k in I)>Y and min(A,B)>TAG+Y
        assert min(z,1-z)>Z0 and (F-2*Y)**2>6*eta
        # Inaktive Pfade umgehen 16, haben also keinen Mischterm.
        # Höchstens 11 Links, je 7 aktive Weganteile und ein Multiplikator.
        assert min(grad[k]for k in range(13)if k not in I)>80*Y
        assert op(T)<500 and q.q.L<640 and max(radii)==Z0
        return dict(alpha=up(max(alpha)),beta=up(max(beta)),
            radii=[X,s,Y,Z0],eta_max=eta,cap=up(norm(controls(x))+2*K*s))

def linear(t,g):
    # Ohne q²-Kosten, ohne jede Marke. Gleiche Wahl für die beiden längsten Wege.
    q=t.q;n=t.n
    def swap(j):return 9-j if j in (4,5)else j
    assert {(swap(a),swap(b),c) for a,b,c in q.q.r}==set(q.q.r)
    v=t.start()
    for k,h in t.live.items():v[h]=M/2 if k in (0,2)else Q(0)
    for _ in range(12):
        f,H,T,_=t.eq(v,g,0,0)
        f=f[:t.d];H=[r[:t.d]for r in H[:t.d]]
        dv=solve([list(map(dec,row))for row in H],[[dec(w)]for w in f])
        if max(abs(Q(r[0]))for r in dv)<Q('1e-64'):break
        for i,r in enumerate(dv):v[i]=round(v[i]-Q(r[0]),85)
    else:raise ArithmeticError
    x,y,nu,z=t.unpack(v)
    assert x[4]==x[5] and x[n+4]==x[n+5] and norm(x)<16
    R=[[round(Q(h),82)for h in r]for r in inv([list(map(dec,row))for row in H])]
    alpha=defect(R,H)+op(R)*10**6*(RAD+q.e)
    beta=norm(mv(R,f))+op(R)*op(T)*q.e
    assert alpha<1 and beta+alpha*RAD<RAD and op(T)<500
    assert min(x[j]-x[i]for i,j in q.q.E)>2*RAD
    assert all(RAD<x[n+j]<1-RAD for j in range(n)if j not in Z)
    duration=[len(p)+g*sum(x[n+j]*(x[j]-x[i])**2/2 for i,j in p)for p in P]
    gap=duration[0]-max(duration[k]for k in range(13)if k not in(0,2))
    assert gap>Q('.99') and duration[0]==duration[2]
    assert max(abs(g*x[n+j]*(x[j]-x[i])**2/2)for i,j in E)+RAD<Q('1e-8')
    cap=norm(controls(x))+2*K*RAD
    assert cap<Q('1e-7')
    return dict(x=x,y=y,dauer=duration,alpha=up(alpha),beta=up(beta),cap=up(cap),F=0)

def checkidentity(t,v,g,eta,load):
    x,y,nu,z=t.unpack(v);A,B=y[6:8];F=A+B
    h=lambda p:sum(x[t.n+b]*(x[b]-x[a])**2/2 for a,b in p)
    delta=h(P[6])-h(P[7])
    assert Q('.003')<delta<Q('.004')
    assert abs((4*F**2-5*eta)*(z-Q(1,2))-g*F*delta-5*eta*(Q(1,2)-t.side))<Q('1e-56')
    assert (4*F**2-5*eta)>Q('0.1')
    return delta
