# SPDX-License-Identifier: Apache-2.0
"""Stetiger Transfer bei eingefrorenen Randdaten. Nur rationale Schranken."""
from fractions import Fraction as Q

def tube(f,x,p,R):
    # Lambda=(W−2048)/14. Mittelpunkt x+lambda*v, unabhängige Präparationsfehler.
    q,r,U=f.q,f.r,f.U
    v=[-14*row[U.index(3)] for row in R]
    W0=2048; d=14
    rho=Q('1e-9'); eta=Q('1e-12')
    def at(l):
        y,_=f.move(x,p,[l*t for t in v],False)
        _,g,H=f.action(y,p,W0+d*l)
        return r.mv(R,[g[i]for i in U]),f.matrix(H,False),y
    base,A,_=at(0)
    plus,B,hi=at(1)
    minus,_,lo=at(-1)
    # H ist affin. Jede Zeile des Defekts auf dem Schlauch wird separat begrenzt.
    C=r.mm(R,[[b-a for a,b in zip(i,j,strict=True)]for i,j in zip(A,B,strict=True)])
    inv=r.mm(R,A)
    idx=[U.index(j)for j in [2*f.n,2*f.n+2,2*f.n+3]]
    z=[];L=[];e=[]
    for i in range(len(U)):
        defect=sum(abs(int(i==j)-a)for j,a in enumerate(inv[i]))
        L.append(defect+sum(map(abs,C[i]))+sum(map(abs,R[i]))*q.L*rho)
        change=eta*f.k*f.m*sum(abs(R[i][j]) for j in idx)
        z.append(change+abs(base[i])+abs(plus[i]-minus[i])/2+abs((plus[i]+minus[i])/2-base[i]))
        e.append(z[i]+L[i]*rho)
    assert max(L)<Q(1,20) and max(z)+max(L)*rho<rho
    # Jede Lösung im Schlauch liegt nach einem Fixpunktschritt in |x_i−center_i| ≤ e_i.
    err=[Q(0)]*len(x)
    for j,t in zip(U,e,strict=True):err[j]=t
    dp=[r.K*(err[j]+sum(err[h]for h in r.Z)/5)for j in r.Z]
    bound=Q('1e-7')
    def high(h):
        return max(abs(a)+b for a,b in zip(q.controls(h),dp,strict=True))
    def ends(h):
        return [u+(w-u)*Q(h,d)for u,w in zip(x,hi,strict=True)]
    safe=max(high(ends(-13)),high(ends(13)))
    out=min(abs(q.controls(y)[-1])-dp[-1] for y in (lo,hi))
    assert safe<bound<out
    tmin=min(y[j]-y[i]-err[i]-err[j]for y in (lo,hi) for i,j in q.c)
    assert tmin>Q(9,100) and min(y[7]-y[19]-err[7]-err[19] for y in (lo,hi))>Q(8,5)
    weights=[f.n+i for i in range(f.n) if i not in r.Z]
    wmin=min(y[j]-err[j] for y in (lo,hi)for j in weights)
    assert wmin>0 and max(y[j]+err[j] for y in (lo,hi)for j in weights)<1
    assert all(y[f.n+i]==err[f.n+i]==0 for y in (lo,hi) for i in r.Z)
    assert all(y[f.n+9]-err[f.n+9]>y[f.n+8]+err[f.n+8]for y in (lo,hi))
    vs=[Q(0)]*len(x)
    for i,u in zip(U,v,strict=True):vs[i]=u/d
    def up(a):return r.box(a,0,24)[1]
    return dict(domain=[2034,2062],accepted=[2035,2061],preparation_error=str(eta),radius=str(rho),
        contraction=up(max(L)),step=up(max(z)),error=up(max(e)),p_abs_max_safe=up(safe),
        p22_abs_min_out=r.box(out,0,23)[0],time_min=r.box(tmin)[0],weight_min=r.box(wmin)[0],
        tangent=list(map(str,vs)),error_by_coordinate=[up(u)for u in err],p_error=[up(u)for u in dp],
        p_center=[r.dec(y,26)for y in q.controls(x)],
        p_slope=[r.dec((a-b)/d,26)for a,b in zip(q.controls(hi),q.controls(x),strict=True)])
