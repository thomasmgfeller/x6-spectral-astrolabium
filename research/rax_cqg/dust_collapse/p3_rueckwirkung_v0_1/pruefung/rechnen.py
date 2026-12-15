# SPDX-License-Identifier: Apache-2.0
"""Prüfplan und Vergleich. Die Berichte der Vorhersage werden zuerst festgeschrieben."""
from fractions import Fraction as Q
from paket import archive,ROOT
import sys

def run(p,h,b,sc,e,old,r,ms,rf,box):
    import lasten as l,grenze,gleichgewicht as gg,transfer
    from pathlib import Path
    assert Path(transfer.__file__).resolve().parent==b
    assert Path(l.v.__file__).resolve().parent==p
    assert l.a.S==e.S
    raw={n:r.Case(n)for n in (25,26)}
    qs={n:gg.public(q,r)for n,q in raw.items()}
    env=sc.environment(qs)
    design={};tests={};clamped={};extra={}
    for n,q in qs.items():
        for k in (128,64,105):
            key=str(n)+'_'+str(k)
            design[key]=l.curve(q,r,ms,rf,box,Q(k))
    seal=l.digest(design)
    print('PASS sechs Ausgangsrechnungen und Vorhersagen vor dem Vergleich',seal,flush=True)
    for key,pred in design.items():
        n=pred['n']
        rows=l.compare(raw[n],r,rf,ms,box,sc,env,pred)
        for W,item in rows.items():
            if W!='2048':
                change=box.Box(*item['response'])
                held=box.Box(*item['same_loads_held'])
                ratio=held/change
                assert 2<ratio.l<=ratio.h<4
                assert l.sign(change)==(1 if int(W)>2048 else -1)
                item['factor']=l.bounds(r,ratio,15)
            assert Q(item['early_error'])<Q('1.5e-21')
        tests[key]=rows
        if pred['k']!=128:continue
        q=qs[n]
        # Anderer Versuch als die Reaktion auf W. Direkte Zusatzlast am ersten Link.
        P=list(map(Q,pred['coefficients']))
        for d in (Q('-0.09'),Q('-0.002')):
            initial=list(map(Q,rows['2048']['solution']))
            x,params,cert,_=gg.solve(q,r,Q(128),Q(4),2048,P,initial,d)
            assert params==P
            model=rf.Model(q,r,ms[n-25])
            _,g,A=model.action(x,P)
            g[8]+=d;g[7]-=d
            H=model.matrix(A,False)
            R=r.Rproposal(H);beta=r.norm(r.mv(R,[g[i]for i in model.U]));rad=Q('1e-36')
            c=r.defect(R,H)+r.op(R)*q.L*rad
            assert c<Q('1e-16')and beta+c*rad<rad
            t=l.enclosed(q,x,rad,box,model.U)
            l.safe(q,t)
            assert l.delta(t,n).l>0
            L=l.at(t,n,Q(128));L[0]+=d
            val=l.v.state(q,t)
            assert all((a-b).covers(0)for a,b in zip(L[:6],val['f']+val['g'],strict=True))
            cp=l.controls(q,t)
            assert l.status(cp)==('OUT' if d<Q('-.01')else 'PASS')
            extra[key+'_'+str(d)]=dict(n=n,d=str(d),status=l.status(cp),controls=l.vec(r,cp),contrast=l.bounds(r,l.delta(t,n)),
               solution=list(map(str,x)),cert=cert,full=dict(radius=str(rad),beta=r.box(beta,0,60)[1],c=r.box(c,0,36)[1]))
    assert l.digest(design)==seal
    assert sum(row['status']=='PASS'for case in tests.values()for row in case.values())==22
    print('PASS 30 vollständige Lösungen, 22 innerhalb, 8 ausserhalb der Stellgrenze, vier Direktproben im Feldmodell',flush=True)
    for n in raw:clamped[str(n)]=grenze.test(raw[n],r,box)
    print('PASS Referenzen aus #539, stetige Rückwirkung und Ausschluss der direkten −0,09-Probe auf den geprüften Ästen',flush=True)
    return dict(Lastprognose=design,Rueckprobe=dict(sha256=seal,models=tests,direct=extra),Halterungen=clamped)
if __name__=='__main__':
    with archive() as args:
        result=run(*args)
        import lasten
        for k,v in result.items():(ROOT/(k+'.json')).write_bytes(lasten.enc(v))
