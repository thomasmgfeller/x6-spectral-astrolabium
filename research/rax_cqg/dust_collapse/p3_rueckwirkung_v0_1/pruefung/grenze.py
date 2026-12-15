# SPDX-License-Identifier: Apache-2.0
"""Rückwirkung bei Beibehaltung der sechs Ausgangslasten aus #539."""
from fractions import Fraction as Q
import gleichgewicht as gg
from lasten import bounds,vec,delta,sign,enclosed,controls,status,safe,diff,e,S,v
def test(q,r,box):
    n=q.n
    U=q.U+q.B
    x=q.x;_,J,A=q.action(x)
    p=v.state(q,x)
    assert all(-sum(J[i:11])==p['f'][i-8]and -S*J[n+i]==p['g'][i-8]for i in gg.I)
    assert r.norm([J[i]for i in q.U])<Q('1e-60')
    def eq(z,d):
        _,g,H=q.action(z)
        for j in q.B:g[j]-=J[j]
        g[8]+=d;g[7]-=d
        return [g[i]for i in U],r.take(H,U,U)
    def move(x,u):
        y=x.copy()
        for i,vv in zip(U,u,strict=True):y[i]+=vv
        return y
    # Ein zusammenhängender lokaler Ast für |d| ≤ 7·10^(-8).
    rad=Q('1e-14')
    span=Q('7e-8')
    b,B=eq(x,0);R=r.Rproposal(B)
    vf=[gg.near(-span*(row[U.index(8)]-row[U.index(7)]))for row in R]
    V=move([Q(0)]*len(x),vf)
    xp=move(x,vf);xm=move(x,[-a for a in vf])
    gp,Hp=eq(xp,span);gm,Hm=eq(xm,-span)
    c0=r.mv(R,b);cp=r.mv(R,gp);cm=r.mv(R,gm)
    residual=[abs(t)+abs((p1-m1)/2)+abs((p1+m1)/2-t)for t,p1,m1 in zip(c0,cp,cm,strict=True)]
    assert all(u+v0==2*w for a,h,l in zip(Hp,Hm,B)for u,v0,w in zip(a,h,l))
    jac=r.mm(R,[diff(c,a0)for c,a0 in zip(Hp,B,strict=True)])
    slopes=[sum(abs(int(i==j)-w)+abs(t)for j,(w,t) in enumerate(zip(row,c,strict=True)))+sum(map(abs,R[i]))*q.L*rad
            for i,(row,c) in enumerate(zip(r.mm(R,B),jac,strict=True))]
    error=[p1+k*rad for p1,k in zip(residual,slopes,strict=True)]
    assert max(error)<rad and max(slopes)<1,(float(max(residual)),float(max(slopes)),float(max(error)))
    E=[Q(0)]*len(x)
    for i,a in zip(U,error,strict=True):E[i]=a
    allx=[box.around(a,abs(b)+s)for a,b,s in zip(x,V,E,strict=True)]
    safe(q,allx)
    assert delta(allx,n).l>Q('0.0007')
    def at(lo,hi):
        return [box.around(a,s)+box.Box(lo/span,hi/span)*b for a,b,s in zip(x,V,E,strict=True)]
    small=Q('6.9e-8')
    # Für die Steller den gemeinsamen Parameter vor der Intervallbildung sammeln.
    cv=[e.K*(V[j]-sum(V[l]for l in e.Z)/5)for j in e.Z]
    ce=[e.K*(E[j]+sum(E[l]for l in e.Z)/5)for j in e.Z]
    def region(lo,hi):
        return [box.around(a,c)+box.Box(lo/span,hi/span)*b for a,b,c in zip(q.controls(x),cv,ce,strict=True)]
    ok=region(-small,small);ng=region(-span,-span)
    assert status(ok)=='PASS' and status(ng)=='OUT'
    obs={}
    for d in [Q('-0.09'),-span,-small,Q(0)]:
        y,cert,_=gg.newton(r,U,x,lambda u:eq(u,d),move,q.L)
        t=enclosed(q,y,Q(cert['radius']),box,U)
        val=v.state(q,t)
        for i in range(3):
            assert val['g'][i].covers(p['g'][i])and val['f'][i].covers(p['f'][i]+(d if i==0 else 0))
        # Erforderlicher Anker ist konstant. Nur die zusätzliche Linklast wirkt auch auf 7 zurück.
        net=sum(c*t[n+j]*(t[j]-t[i])*(int(i in (7,8,9,10))-int(j in (7,8,9,10)))for(i,j),c in q.c.items())-e.K*(t[7]-7)
        assert net.covers(-p['f'][0])
        ctrl=controls(q,t)
        negative=[i for i in range(n)if t[n+i].h<0]
        assert min((t[j]-t[i]).l for i,j in q.c)>0
        if abs(d)<=span:
            cell=at(d,d)
            assert all(max(abs(t[i].h-cell[i].l),abs(t[i].l-cell[i].h))<rad for i in U)
            safe(q,t)
            assert status(ctrl)==('OUT'if d==-span else 'PASS')
        else:
            assert negative==[6,11,12,13] and status(ctrl)=='OUT'
            assert sign(delta(t,n))==(-1 if n==25 else 1)
        obs[str(d)]=dict(load=str(d),solution=list(map(str,y)),certificate=cert,
              frozen=r.dec(delta(x,n)-S*d/p['h'][0],25),contrast=bounds(r,delta(t,n)),negative=negative,
              controls=vec(r,ctrl),status=status(ctrl),net=bounds(r,net))
    return dict(n=n,anchor=r.dec(p['f'][0],25),side=r.dec(-J[n-1],25),loads=[r.dec(z,25)for z in p['f']+p['g']],
              slope=r.dec(delta(V,n)/span,25),tube=dict(radius=str(rad),span=str(span),contraction=r.box(max(slopes),0,18)[1],
              max_error=r.box(max(error),0,33)[1],contrast=bounds(r,delta(allx,n)),
              allowed_max=r.box(max(s.upper()for s in ok),0,23)[1],edge=vec(r,ng)),cases=obs)
