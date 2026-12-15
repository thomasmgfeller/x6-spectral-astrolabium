# SPDX-License-Identifier: Apache-2.0
"""Transfer mit beweglichen Stellerzeiten wie in #533, veränderter Sollzeit an 3."""
from fractions import Fraction as Q
from basis import ROOT
import json

def elastic(q,r,delta,t9,start,test=False):
    x=start.copy(); x[9]=t9
    x[3]+=delta
    u=q.U
    for it in range(14):
        _,g,H=q.action(x)
        # I_neu - I_alt = K*delta*(t3-19/6) - K*delta^2/2.
        g[3]+=r.K*delta
        A=r.take(H,u,u)
        R=r.Rproposal(A)
        p=r.mv(R,[g[i]for i in u])
        if r.norm(p)<Q(1,10**55):break
        if it==13:raise ValueError('Newton')
        for i,v in zip(u,p,strict=True):x[i]=Q(round((x[i]-v)*10**84),10**84)
    rad=Q(1,10**40)
    bound=r.defect(R,A)+r.op(R)*q.L*rad
    assert bound<Q(1,10**18) and r.norm(p)+bound*rad<rad
    assert min(x[j]-x[i]for i,j in q.c)>Q(9,100)+2*rad
    if test:
        assert x[q.n+6]+rad<0
        return dict(w6=r.box(x[q.n+6],rad,15),contraction=r.box(bound,0,30)[1],residual=r.box(r.norm(p),0,60)[1],
                    n=q.n,delta=str(delta),T=str(t9),base=14)
    assert all(rad<x[q.n+j]<1-rad for j in range(q.n) if j not in r.Z)
    assert all(x[q.n+j]==0 for j in r.Z)
    assert x[q.n+8]==x[q.n+9]==Q(37,10000)
    assert x[9]==t9 and all(x[i]==start[i]for i in range(2*q.n) if i!=9 and i not in u)
    assert max(map(abs,q.controls(x)))+2*r.K*rad<Q(1,10**6)
    return x,bound,r.norm(p)

def changed(home,r,qs):
    raw=json.loads((home/'Stationaer.json').read_text())
    grid=json.loads((ROOT/'Transfer.json').read_text())
    out=[]
    for n,q in qs.items():
        idx=grid['start_cases'][str(n)]
        seed=raw[idx-1]
        assert seed['N']==n and not seed['negative']
        if n==25:
            bad=elastic(q,r,-Q(3,500),Q(9),list(map(Q,seed["state"])),test=True)
        for shift in grid['shifts_tau3']:
            for T in grid['t9']:
                idx=grid["start_cases"][str(n)]+int((Q(T)-Q(37,4))*36)
                assert raw[idx-1]['N']==n and not raw[idx-1]['negative']
                start=list(map(Q,raw[idx-1]["state"]))
                assert start[9]==Q(T)
                x,bound,resid=elastic(q,r,Q(shift),Q(T),start)
                out.append(dict(case=len(out),N=n,t9=T,negative=[],state=list(map(str,x)),
                           radius='1e-40',delta=shift,initial=idx,coordinates=q.U,
                           contraction_upper=r.box(bound,0,30)[1],residual_upper=r.box(resid,0,60)[1],
                           control_abs_upper=r.box(max(map(abs,q.controls(x)))+2*r.K*Q('1e-40'),0,23)[1]))
    assert len(out)==30
    return out,bad
