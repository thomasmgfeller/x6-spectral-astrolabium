# SPDX-License-Identifier: Apache-2.0
"""Vorhersage vor dem Vergleich. Referenzanker nur im getrennten Versuch aus #539."""
from fractions import Fraction as Q
import json
from hashlib import sha256
import gleichgewicht as gg
import frueh as e
import antwort as a
import versuch as v
import transfer as tr
S=e.S
WLIST=[2036,2042,2048,2054,2060]
def enc(obj):return (json.dumps(obj,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
def digest(z):return sha256(enc(z)).hexdigest()
def bounds(r,z,j=22):return [r.box(z.l,0,j)[0],r.box(z.h,0,j)[1]]
def vec(r,z,j=22):return [bounds(r,u,j)for u in z]
def diff(x,y):return [a-b for a,b in zip(x,y,strict=True)]
def mid(z):return (z.l+z.h)/2
def at(x,n,k):
    u=[x[i]-x[i-1]-1 for i in gg.I]
    f=[k*(x[2*n+i-8]-u[i-8])for i in gg.I]
    g=[k*(x[2*n+i-8]-(x[n+i]/S-1))for i in gg.I]
    return f+g+[k*(x[2*n+3]-((x[n-1]-x[0])/8-1))/8]
def delta(x,n):return x[n+9]-x[n+8]
def controls(q,x):
    z=[x[i]-u for i,u in zip(e.Z,q.tau,strict=True)]
    return [e.K*(w-sum(z)/5)for w in z]
def sign(z):
    if z.l>0:return 1
    if z.h<0:return -1
    return 0
def status(values):
    if max(u.upper()for u in values)<Q('1e-7'):return 'PASS'
    if any(u.l>Q('1e-7')or u.h<Q('-1e-7')for u in values):return 'OUT'
    raise ValueError('Stellgrenze unentschieden')
def safe(q,t):
    n=q.n
    assert min((t[j]-t[i]).l for i,j in q.c)>0
    assert all(t[n+i].l>0 and t[n+i].h<1 for i in range(n)if i not in e.Z)
def curve(q,r,ms,rf,box,k):
    n=q.n;m=Q(4)
    x,params,cert,_=gg.solve(q,r,k,m,2048)
    safe(q,list(map(box.Box,x)))
    assert max(map(abs,q.controls(x)))<Q('1e-12')
    P=[gg.near(t,30)for t in params]
    obs=dict(n=n,state=list(map(box.Box,x)),theta=list(map(box.Box,[k,m]+P)))
    z=tr.certify(r,rf,q,ms[n-25],obs,box)
    # Schur-Bedingungen für die lineare Variation im Ausgangszustand.
    # u enthält auch die Zeit am Nebenast und die vier Feldwerte.
    model=rf.Model(q,r,ms[n-25],k,m)
    _,_,H=model.action(x,P)
    U=[i for i in model.U if i not in (8,9,10,n+8,n+9,n+10)]
    Z=[i for i in model.U if i not in U]
    checks=[]
    for indices in (U,Z,model.U):
        mat=r.take(H,indices,indices);R=r.Rproposal(mat)
        # Gültig im ganzen zertifizierten Radius bei W=2048.
        test=r.defect(R,mat)+r.op(R)*q.L*z['rho']
        assert test<1
        checks.append(r.box(test,0,15)[1])
    # Garantierter Bereich für die Stellgrenze und das Vorzeichen von Δ.
    width=12 if k==128 else 6
    t=Q(width,13)
    def c(v):
        return [e.K*(v[j]-sum(v[l]for l in e.Z)/5)for j in e.Z]
    pmax=max(abs(p)+t*abs(l)+t*t*abs(y)+er for p,l,y,er in zip(q.controls(z['x']),c(z['V']),c(z['Y']),z['ep'],strict=True))
    assert pmax<Q('1e-7')
    D=box.around(delta(z['x'],n),t*abs(delta(z['V'],n))+t*t*abs(delta(z['Y'],n))+z['eD'])
    assert sign(D)==(1 if k==128 or (n==25 and k==105)else -1)
    setup=dict(n=n,k=int(k),m=4,coefficients=list(map(str,P)),calibration=cert,initial_solution=list(map(str,x)),
               schur_defects=checks,tube=dict(radius=str(z['rho']),contraction=r.box(z['contraction'],0,15)[1],
               residual=r.box(z['residual'],0,26)[1],validated_halfwidth=width,control=r.box(pmax,0,18)[1],
               contrast=bounds(r,D),coefficients={j:list(map(str,z[j]))for j in ('x','V','Y','bounds')}))
    rows={}
    for W in WLIST:
        u,_,_,label,lo,hi=tr.forecast(z,q,W)
        t=[box.around(p,er)for p,er in zip(u,z['bounds'],strict=True)]
        assert status(controls(q,t))==label
        loads=at(t,n,k);diffs=diff(loads,at([box.around(p,er)for p,er in zip(z['x'],z['bounds'],strict=True)],n,k))
        assert max(p.h-p.l for p in loads)<Q('1e-12')
        if W!=2048:
            assert [sign(p)*(1 if W>2048 else -1) for p in diffs[:6]]==[1,-1,1,1,-1,1]
        rows[str(W)]=dict(values=vec(r,loads),changes=vec(r,diffs),status=label,contrast=bounds(r,delta(t,n)),
                          upper=r.box(hi,0,20)[1],lower=r.box(lo,0,20)[0])
    setup['forecast']=rows
    return setup

def enclosed(q,x,radius,box,idx):
    return [box.around(z,radius if i in idx else 0)for i,z in enumerate(x)]
def contains(V,L):
    assert all(Q(b[0])<=t.l<=t.h<=Q(b[1])for b,t in zip(V,L,strict=True))
def compare(q,r,rf,ms,box,sc,env,case):
    n=q.n;k=Q(case['k']);m=Q(case['m']);P=list(map(Q,case['coefficients']))
    model=rf.Model(q,r,ms[n-25],k,m)
    out={};baseline=None
    for W in [2048,2036,2042,2054,2060]:
        pred=case['forecast'][str(W)]
        # Separat mit allen vier Feldvariablen und dem Originalstart aus #536.
        x,_,cert,_=model.solve(P,W)
        t=enclosed(q,x,Q(cert['radius']),box,model.U)
        safe(q,t)
        assert status(controls(q,t))==pred['status']
        val=v.state(q,t)
        side=e.H*sum(c*(t[j]-t[i])for (i,j),c in q.c.items()if j==n-1)
        L=val['f']+val['g']+[side]
        contains(pred['values'],L);contains(pred['values'],at(t,n,k));contains([pred['contrast']],[delta(t,n)])
        if W==2048:
            baseline=(x,t,L,val)
        x0,t0,L0,val0=baseline
        dL=diff(L,L0);contains(pred['changes'],dL)
        # Messung nur aus dem frühen Ausschnitt. N, k, m und die Randdaten werden nicht übergeben.
        pkt=sc.packet(n,x,r,30,W)
        read=e.read(env,pkt,box)
        assert read['n']==n and all(o.covers(a)for o,a in zip(read['theta'],[k,m]+P,strict=True))
        early=v.state(q,read['state'])
        assert all((a-b).covers(0)for a,b in zip(early['f']+early['g'],L[:6],strict=True))
        err=max((a-b).upper()for a,b in zip(early['f']+early['g'],L[:6],strict=True))
        # Erhaltung und Austausch um das erste Kettenglied.
        net=sum(c*t[n+j]*(t[j]-t[i])*(int(i in (7,8,9,10))-int(j in (7,8,9,10)))for(i,j),c in q.c.items())-e.K*(t[7]-7)
        assert net.covers(0) and net.upper()<Q('1e-30')
        # Kontrast aus Verschiebung der Linkzeiten und Laständerungen.
        dp=diff(val['p'],val0['p'])
        dW=S*(dp[1]-dp[0]+(dL[1]-dL[4]-dL[0]+dL[3])/k)
        change=delta(t,n)-delta(t0,n)
        assert (dW-change).covers(0)
        # Dieselben sechs realisierten Laständerungen noch einmal an der gehaltenen Vorgeschichte.
        base={key:vec(r,val0[key],31)for key in ('f','g','h','p')}
        fixed=a.read(base,box,dL[:3],dL[3:6])
        held=fixed['contrast'][0]-delta(t0,n)
        out[str(W)]=dict(W=W,n=n,certificate=cert,solution=list(map(str,x)),status=pred['status'],values=vec(r,L,27),
              changes=vec(r,dL,27),contrast=bounds(r,delta(t,n),27),response=bounds(r,change,26),
              same_loads_held=bounds(r,held,26),difference=bounds(r,change-held,26),controls=vec(r,controls(q,t),25),
              h=vec(r,val['h']),current=bounds(r,net,32),early_packet=pkt,early_error=r.box(err,0,27)[1],
              early_loads=vec(r,early['f']+early['g'],25),link_part=bounds(r,S*(dp[1]-dp[0]),26))
    return out
