# SPDX-License-Identifier: Apache-2.0
"""Vollständige stationäre Lösungen im Tauschversuch, inklusive Fehlversuchen."""
from fractions import Fraction as Q
from uhren import read,active,short
from vorstudie import original
from auslese import dig,upper,ten,stability,pulse
from hashlib import sha256
from collections import Counter
import json

def cases():
    for n in (25,26):
        for t9 in (Q(9),Q(37,4),Q(19,2)):
            for m in (36,37,38):
                for s in (-2,0,2):
                    yield (n,t9,Q(m+s,10000),Q(m-s,10000))

def state(r,q,z,t9,a,b):
    n=q.n
    x=q.x.copy()
    x[n+8]=a;x[n+9]=b;x[9]=t9
    rows=q.U
    U=[i for i in rows if i not in r.Z]+[8,10,n-1,n+10]
    assert len(set(U))==len(rows)==len(U)
    d=10**84
    for k in range(12):
        _,g,H=q.action(x)
        A=r.take(H,rows,U)
        R=r.Rproposal(A)
        u=r.mv(R,[g[h]for h in rows])
        if r.norm(u)<ten(55):break
        for i,e in zip(U,u,strict=True):
            x[i]=Q(round((x[i]-e)*d),d)
    rad=ten(40)
    q0=r.defect(R,A)
    bound=q0+r.op(R)*q.L*rad
    assert bound<ten(18) and r.norm(u)+bound*rad<rad
    assert all(x[i]==q.x[i]for i in r.Z)
    assert q.controls(x)==[Q(0),-ten(14),ten(14),Q(0)]
    assert min(x[j]-x[i]for i,j in q.c)>Q(9,100)+2*rad
    reject=[i for i in range(n)if i not in r.Z and x[n+i]+rad<0]
    assert all(rad<x[n+i]<1-rad for i in range(n) if i not in r.Z and i not in reject)
    assert all(i in q.F for i in reject), (z,reject)
    v=dict(case=z,N=n,t9=str(t9),w8=str(a),w9=str(b),negative=reject,
           negative_intervals={str(i):r.box(x[n+i],rad,16)for i in reject},
           state=[str(y)for y in x],radius=str(rad),coordinates=U,
           contraction_upper=upper(bound,30),residual_upper=upper(r.norm(u),60),
           initial_J=[r.box(g[i],(r.op(H)+q.L*rad)*rad,18)for i in (0,1,2)])
    return v,x

def study(r):
    originals=[]; valid=[];payload={}
    rho=Q(786361718748578919257229775609,2*10**32)*2**20
    graphs={i:r.Case(i)for i in [25,26]}
    for idx,(n,t9,a,b) in enumerate(cases()):
        q=graphs[n]
        row,x=state(r,q,idx,t9,a,b)
        originals.append(row)
        if row['negative']:continue
        p,vals=pulse(r,q,x,Q(1,1024))
        # Messpaket ohne Ziele, Anfangsreaktionen oder Archiv-Nummern.
        packet=dict(times=[str(i)for i in x[:n]],samples=[[str(e) for e in y] for y in vals])
        key=sha256(json.dumps(packet,sort_keys=True).encode()).hexdigest()
        payload[key]=packet
        row['sample']=key
    # Die Reihenfolge folgt den Messdaten. Die Funktion read erhält ausschliesslich Zeiten, c
    # und im stabilisierten Versuch zusätzlich das Verhältnis der zwei Eichgewichte.
    estimates={}
    for key,pkt in sorted(payload.items()):
        t=list(map(Q,pkt['times']))
        n=len(t)
        c=graphs[n].c
        pure=read(t,c)
        cal=read(t,c,anchor=rho)
        act=active([list(map(Q,y))for y in pkt['samples']])
        # Regularität der beiden Leser im ganzen Existenzwürfel und bei Zeitfehlern.
        *_,c0=stability(r,t,c)
        *_,c1=stability(r,t,c,anchor=rho)
        assert c0(ten(40)) and c1(ten(40))
        t8=[Q(round(x*10**8),10**8)for x in t]
        cal8=read(t8,c,anchor=rho)
        assert read([Q(13,5)*s-3 for s in t],c)==pure
        estimates[key]=(pure,cal,act,cal8,short(t),c0(ten(21)),c1(ten(8)))
    # Erst hier mit den Vorgaben vergleichen.
    parts=Counter()
    for row in originals:
        if row['negative']:continue
        a,b=Q(row['w8']),Q(row['w9'])
        expected=(a-b)/(a+b)
        pure,cal,act,cal8,ratio,b0,b1=estimates[row['sample']]
        assert max(abs(pure-expected),abs(cal-expected))<ten(45)
        assert act==expected
        assert b0 and b1
        assert abs(cal8-expected)<Q(b1['error_max'])+ten(40)
        assert max(Q(b0['error_max']),Q(b1['error_max']))<Q(1,50)-ten(30)
        def classify(u):return -1 if u < -Q(1,40) else 1 if u>Q(1,40) else 0
        assert classify(expected)==classify(cal8)==classify(pure)==classify(act)==((a>b)-(a<b))
        parts['w8>w9' if a>b else 'w8<w9' if a<b else 'w8=w9']+=1
        valid.append(dict(case=row['case'],sample=row['sample'],N=row['N'],t9=row['t9'],
              w8=str(a),w9=str(b),expected=str(expected),pure=dig(pure,22),calibrated=dig(cal,22),
              pulse=str(act),rounded8=dig(cal8),raw_ratio=dig(ratio),
              error_rounded8=upper(abs(cal8-expected)),pure_1e21=b0,calibrated_1e8=b1))
    m=max(Q(a['error_rounded8']) for a in valid)
    assert len(valid)==len(payload) and len(set(i['sample']for i in valid))==len(valid)
    summary=dict(total=len(originals),positive_states=len(valid),
                 rejects=[(v['case'],v['negative']) for v in originals if v['negative']],
                 directions=dict(parts),max_rounding_error_8=upper(m),
                 max_pure_error_1e21=upper(max(Q(a['pure_1e21']['error_max'])for a in valid)),
                 max_cal_error_1e8=upper(max(Q(a['calibrated_1e8']['error_max'])for a in valid)))
    # Die folgende Auswertung verwendet die Zielreaktionen erst nach allen Messungen.
    for row in valid:
        state0=originals[row['case']]
        x=list(map(Q,state0['state']))
        q=graphs[row['N']]
        n=q.n
        _,grad,H=q.action(x)
        dg=(r.op(H)+q.L*ten(40))*ten(40)
        p8,p9=grad[n+8:n+10]
        assert p8-p9-2*dg>Q(197,2)
        row['work_swap']=r.box(p8-p9,2*dg,12)
        assert p8*x[n+8]+p9*x[n+9]+(x[n+8]+x[n+9])*dg<Q(-43,100)
        row['work_scale']=r.box(p8*x[n+8]+p9*x[n+9],(x[n+8]+x[n+9])*dg,12)
    for n in (25,26):
        example=[s for s in valid if s['N']==n and s['t9'] in ('37/4','19/2') and s['w8']==s['w9']=='37/10000']
        assert len(example)==2
        assert Q(example[0]['work_swap'][1])<485<525<Q(example[1]['work_swap'][0])
    assert len(valid)==47 and len(originals)==54
    return {'Stationaer':originals,'Messdaten':payload,'Tausch':dict(summary=summary,rows=valid)}

if __name__=='__main__':
    with original() as (r,_):
        print(study(r)['Tausch']['summary'])
