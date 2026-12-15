# SPDX-License-Identifier: Apache-2.0
"""Trennung von frühen Messpaketen, Vorhersage und Vollrechnung."""
from fractions import Fraction as Q
from hashlib import sha256
import json
from archiv import ROOT,SHA
import frueh as e
from schnitt import environment,packet
from gleich import equal
from transfer import public,certify,forecast,delta,contrast,mid

def enc(v):
    return (json.dumps(v,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
def checksum(v):
    return sha256(enc(v)).hexdigest()
def plans():
    a,b=ROOT/'Plan.json',ROOT/'Kontrolle.json'
    assert sha256(a.read_bytes()).hexdigest()=='73582d2ae2bec880ee03ba5c3fccda9956e772a1ca639188a803747c3cb7f18a'
    assert sha256(b.read_bytes()).hexdigest()=='79a5ae618d1959ff69d2a03f5e52d55a45fed1e5d463c86d7aacb73b6940a469'
    plan,ctrl=json.loads(a.read_bytes()),json.loads(b.read_bytes())
    assert plan['source_sha256']==SHA and plan['early']==list(e.P) and plan['readout']['side_rows']==list(e.I)
    return plan,ctrl

def source_data(home,r,qs,masks,rf,plan,ctrl):
    src={};hidden={}
    raw=json.loads((home/'Zustaende.json').read_bytes())
    def add(n,kind,k,m,x,p,info,tests):
        q=qs[n];rad=Q('1e-40')
        assert min(x[n+j]-rad for j in range(n) if j not in r.Z)>0 and max(x[n:2*n])+rad<1
        assert all(x[n+j]==0 for j in r.Z)
        assert min(x[j]-x[i]for i,j in q.c)>Q('0.09')+2*rad
        assert r.norm(q.controls(x))+2*r.K*rad<Q(plan['allowed_control'])
        assert info['radius']=='1e-40'
        # Hypothesen der Nebenastinversion.
        for j in range(23,n-1):
            slope=sum(v*(x[j]-x[i]) for (i,h),v in q.c.items() if h==j)
            assert slope>19 and abs(x[n+j]*slope-e.H*(x[n-1]-x[j]))<Q('1e-48')
        f=rf.Model(q,r,masks[n-25],k,m)
        g=f.action(x,p)[1]
        assert r.norm([g[j] for j in f.U])<Q('1e-48')
        pkt=packet(n,x,r,plan['readout']['precision'])
        key=checksum(pkt);assert key not in src
        src[key]=pkt
        hidden[key]=dict(n=n,kind=kind,k=str(k),m=str(m),prep=list(map(str,p)),
                         state=list(map(str,x)),cert=info,tests=tests)
    for n,q in qs.items():
        for kind in plan['archive_sources']:
            v=raw[str(n)][kind]
            assert v['accepted']
            add(n,kind,64 if kind=='k64' else 128,4,list(map(Q,v['state'])),list(map(Q,v['prep'])),v['cert'],
                plan['transfer_W']+(plan['archive_W']if kind=='fixed' else []))
        for k0,m0 in plan['new_sources']:
            k,m=Q(k0),Q(m0)
            x,p,info,_=rf.Model(q,r,masks[n-25],k,m).solve()
            add(n,'neu',k,m,x,p,info,plan['transfer_W'])
        k,(x,p,info,_)=equal(q,r,masks[n-25],rf)
        add(n,'gleich',k,Q(ctrl['m']),x,p,info,ctrl['new_W'])
    assert len(src)==12
    return src,hidden

def limits(r,x,j=24):
    return [r.box(x.l,0,j)[0],r.box(x.h,0,j)[1]]
def maxabs(r,x,j=25):
    return r.box(x,0,j)[1]
def minabs(z):
    assert z.l*z.h>0
    return min(abs(z.l),abs(z.h))
def regular(env,pkt,box,o):
    d=e.fields(env,pkt,box)[2]
    a=450*d[4]+382*d[15]-832*d[19]
    b=-273*d[3]-784*d[4]-191*d[15]+1248*d[19]
    c=7200*d[4]-33826*d[15]+26626*d[22]
    z=-24337*d[3]-12544*d[4]+16913*d[15]+19968*d[22]
    return [minabs(x)for x in o['regular']+[d[16]-d[17],a*z-b*c]]
def rounded(r,box,pkt,env):
    result={}
    for p in (10,11,12,14,16,18,20,22,24,26):
        # Nachrundung des übergebenen Pakets einschliesslich der ersten Rundung.
        b={k:{i:r.dec(Q(u),p)for i,u in pkt[k].items()}for k in ('t','w')}
        b.update(W=pkt['W'],digits=p)
        err=Q(1,2*10**p)+Q(1,2*10**pkt['digits'])+Q('1e-40')
        w=e.fields(env,b,box,err)[1];d=w[9]-w[8]
        u=dict(delta=limits(r,d),sign=1 if d.l>0 else -1 if d.h<0 else 0)
        if p>=16:
            z=e.read(env,b,box,err)
            u.update(theta=[limits(r,t) for t in z['theta']],n=z['n'])
        result[str(p)]=u
    return result

def predict(env,inputs,r,rf,templates,masks,box):
    # Kein Zugriff auf spätere Modellwerte, Quellparameter oder Kontrolllösungen.
    out={};intern={}
    for key,pkt in sorted(inputs.items()):
        assert checksum(pkt)==key and pkt['W']==2048
        o=e.read(env,pkt,box)
        n=o['n'];q=templates[n]
        cert=certify(r,rf,q,masks[n-25],o,box)
        assert cert['eC']<Q('1e-10') and cert['eD']<Q('1e-12')
        sweep={};vals={}
        for W in range(2035,2062):
            y,c,d,status,lo,hi=forecast(cert,q,W)
            vals[W]=(y,c,d,status,lo,hi)
            sweep[str(W)]=dict(C=r.dec(c,24),delta=r.dec(d,24),status=status,
                              control=[r.box(max(lo,0),0,22)[0],r.box(hi,0,22)[1]])
        out[key]=dict(n=n,theta=[limits(r,t,25)for t in o['theta']],tag=limits(r,o['tag']),
           stiffness_by_row=[limits(r,t)for t in o['ks'].values()],pivot_min=r.box(o['pivot'])[0],
           regular_min=[r.box(v)[0]for v in regular(env,pkt,box,o)],precision=rounded(r,box,pkt,env),
           curve={j:[r.dec(v,45)for v in cert[j]]for j in ('x','V','Y')},sweep=sweep,
           bounds={j:maxabs(r,cert[j])for j in ('contraction','residual','rho','eC','eD')},
           absolute_control_error=maxabs(r,max(cert['ep'])))
        intern[key]=(o,cert,vals)
    return out,intern

def compare(home,r,rf,qs,masks,box,hidden,intern,plan):
    raw=json.loads((home/'Zustaende.json').read_bytes())
    cases=[];states={}
    for key in sorted(hidden):
        v=hidden[key];o,cert,vals=intern[key];n=v['n'];q=qs[n]
        assert n==o['n']
        k,m=Q(v['k']),Q(v['m']);p=list(map(Q,v['prep']));x=list(map(Q,v['state']))
        assert all(z.covers(t) for z,t in zip(o['state']+o['theta'],x+[k,m]+p,strict=True))
        assert all(z.covers(k)for z in o['ks'].values())
        f=rf.Model(q,r,masks[n-25],k,m)
        for W in v['tests']:
            # Getrennte Lösung mit dem alten Startvektor aus #527, ohne Schätzung als Startwert.
            z,_,info,_=f.solve(p,W)
            y,c,d,status,lo,hi=vals[W];rad=Q('1e-40')
            assert status in ('PASS','OUT')
            assert r.norm([a-b for a,b in zip(y,z,strict=True)])+rad<cert['rho']
            assert all(abs(a-b)+(rad if i in f.U else 0)<=bound
                       for i,(a,b,bound)in enumerate(zip(y,z,cert['bounds'],strict=True)))
            peak=r.norm(q.controls(z));epeak=2*r.K*rad
            assert lo<=peak-epeak and peak+epeak<=hi
            assert (peak+epeak<Q('1e-7') if status=='PASS' else peak-epeak>Q('1e-7'))
            if W in plan['archive_W']:
                assert z==list(map(Q,raw[str(n)][str(W)]['state']))
            C=contrast(n,z);D=delta(n,z)
            ed=abs(d-D)+2*rad
            ec=abs(c-C)+4*rad/(z[n+8]+z[n+9]-2*rad)
            assert ed<cert['eD'] and ec<cert['eC']
            assert ed<Q(plan['max_abs_weight_difference_error']) and ec<Q(plan['max_abs_contrast_error'])
            assert abs(d)>cert['eD'] and d*D>0
            flat=abs(D-delta(n,x))-4*rad
            assert flat>Q('1e-12')
            if v['kind']=='gleich':assert delta(n,x)==0 and d*(W-2048)>0
            cases.append(dict(key=key,W=W,n=n,k=r.dec(k,12),kind=v['kind'],status=status,
                d0=r.dec(delta(n,x),24),predicted=r.dec(d,24),actual=r.dec(D,24),
                C_predicted=r.dec(c,24),C_actual=r.dec(C,24),abs_error=maxabs(r,ed,26),
                C_abs_error=maxabs(r,ec,26),frozen_min=r.box(flat,0,25)[0],
                control=r.box(peak,epeak,23)))
            states[key+'_'+str(W)]=dict(state=list(map(str,z)),cert=info)
    assert len(cases)==28
    gap={}
    for n in (25,26):
        v=raw[str(n)]
        a,b=(list(map(Q,v[t]['state'])) for t in ('calibration','k64'))
        assert all(a[j]==b[j]for j in set(range(2*n))-set(qs[n].U+qs[n].B))
        for y in (a,b):
            assert qs[n].controls(y)[0]==qs[n].controls(y)[3]==sum(qs[n].controls(y))==0
        assert delta(n,a)>Q('2e-40') and delta(n,b)<-Q('2e-40')
        gap[str(n)]=r.box((delta(n,a)-delta(n,b))/2-Q('2e-40'),0,21)[0]
    return dict(cases=cases,minimax_lower=gap),states

def previous(qs,env,r,box):
    # Nur die 26 frühen Einträge der Zeugen aus #527. 10^(-28) umfasst den alten Würfel.
    assert r.rad==Q('1e-28')
    out={}
    for n,q in qs.items():
        pkt=packet(n,q.x,r,30)
        cases={}
        for gap in (Q(0),Q('9.5e-8')):
            eps=gap+r.rad+Q('5e-31')
            _,w,d,R,X,h,g,D=e.moments(env,pkt,box,eps)
            N=4*R[11]+R[7]+R[12]+R[13]+R[14]+R[18]+(h+d[19]*g)+(h+d[22]*g)
            assert D.l>Q('0.4508') and D.h<Q('0.451') and minabs(d[14]-d[18])>0
            assert N.h<(-Q('0.201') if not gap else -Q('0.0016'))
            assert all(w[j].h<0 for j in (8,9,10))
            cases['wide' if gap else 'original']=dict(radius=str(gap),numerator=limits(r,N),
               spacing=limits(r,D),separation=limits(r,d[14]-d[18]),
               forced=[limits(r,w[i])for i in (8,9,10)])
        out[str(n)]=dict(packet=pkt,**cases)
    return out

def run(home,r,masks,rf,box):
    plan,ctrl=plans();qs={n:r.Case(n)for n in plan['orders']}
    env=environment(qs);templates={n:public(r,q)for n,q in qs.items()}
    inputs,hidden=source_data(home,r,qs,masks,rf,plan,ctrl)
    print('PASS 12 Quelllösungen und separate frühe Messpakete',flush=True)
    pred,intern=predict(env,inputs,r,rf,templates,masks,box)
    frozen=checksum(pred)
    print('PASS 12 Rekonstruktionen und Prognosen festgehalten',frozen,flush=True)
    results,truth=compare(home,r,rf,qs,masks,box,hidden,intern,plan)
    assert frozen==checksum(pred)
    results.update(prediction_sha256=frozen,inputs_sha256=checksum(inputs))
    return dict(Vorstudie=previous(qs,env,r,box),Fruehdaten=inputs,Prognosen=pred,Vergleich=results,Quellen=hidden,Kontrollwerte=truth)
