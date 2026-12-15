# SPDX-License-Identifier: Apache-2.0
"""Komplementbilanz, getrennter Vergleich mit vollständigen Lösungen und Gegenproben."""
from fractions import Fraction as Q
from hashlib import sha256
import json
import messer as m
from eingang import ROOT

def enc(x):return (json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
def digest(x):return sha256(enc(x)).hexdigest()
def load(home,k):return json.loads((home/(k+'.json')).read_bytes())
def bounds(r,z,d=23):return [r.box(z.l,0,d)[0],r.box(z.h,0,d)[1]]
def limits(r,L,d=23):return [bounds(r,z,d)for z in L]
def narrowed(r,z):return r.box(z,0,24)[1]

def setup(s,qs):
    assert (s.P,s.K,s.S,s.H,s.Z)==(m.P,m.K,m.S,m.H,m.Z)
    env=s.environment(qs)
    sides={}
    for n,C in env.pop('couplings').items():
        side={(i,j):c for(i,j),c in C.items()if j not in (*m.P,8,9,10)}
        assert all(i not in (8,9,10) for i,j in side)
        L,G=(-9,16)if n==25 else (16,-8)
        for i,triple in {0:(0,0,0),1:(0,0,0),2:(-8,0,0),3:(0,-8,0),4:(0,1,L),
                         14:(0,0,0),15:(16,-8,0),18:(0,0,0),19:(1,-9,G),22:(Q(20225,256),-9,G)}.items():
            assert tuple(side.get((i,j),0)for j in (21,23,n-1))==triple
        assert side[4,n-1] and all(side[i,n-1]==1 for i in range(23,n-1))
        sides[n]=side
    return dict(**env,sides=sides)

def source(home,old,qs,s,r,rf,ms):
    data={};hidden={};new={}
    def put(n,x,W,label,rad,force,status='PASS'):
        pkt=s.packet(n,x,r,30,W)
        key=digest(pkt)
        assert key not in data
        data[key]=pkt
        hidden[key]=(n,x,label,Q(rad),force,status)
        return key
    for n,q in qs.items():
        key=put(n,q.x,2048,'Referenz','1e-28',None)
        assert data[key]==load(home,'Vorstudie')[str(n)]['packet']
    allsrc=load(home,'Quellen')
    for v in allsrc.values():
        put(v['n'],list(map(Q,v['state'])),2048,'Nullquelle','1e-40',Q(0))
    allctrl=load(home,'Kontrollwerte')
    for z in load(home,'Vergleich')['cases']:
        v=allctrl[z['key']+'_'+str(z['W'])]
        put(z['n'],list(map(Q,v['state'])),z['W'],'Nulltransfer','1e-40',Q(0),z['status'])
    for n,q in qs.items():
        fixed=load(old,'Zustaende')[str(n)]['fixed']
        prep=list(map(Q,fixed['prep']))
        # Zusatzterm −bℓ − k(ℓ−7)²/2. b und k werden vor der Lösung festgelegt.
        for b,k in [(Q(i,16),Q(0)) for i in (-4,-1,1,4)]+[(Q(0),Q(m.K,2))]:
            class Source(rf.Model):
                def action(self,x,params,W=2048,der=True):
                    V,G,A=super().action(x,params,W,der)
                    ell=x[7]-x[0];load=b+k*(ell-7)
                    G[7]-=load;G[0]+=load
                    if der:
                        A[7][7]-=k;A[0][0]-=k;A[7][0]+=k;A[0][7]+=k
                    return V-b*ell-k*(ell-7)**2/2,G,A
            model=Source(q,r,ms[n-25])
            x,_,info,_=model.solve(prep)
            assert r.norm(q.controls(x))<Q('9e-8')
            assert min(x[j]-x[i]for i,j in q.c)>Q('0.09')
            assert min(x[n+j]for j in range(n)if j not in m.Z)>Q('1e-12')
            assert max(x[n:2*n])<Q('0.9999')
            assert info['radius']=='1e-40'
            V,G,A=model.action(x,prep)
            dz=[Q(0)]*len(x);dz[7]=1
            for j in [0,7]:
                l=x.copy();h=x.copy();l[j]-=1;h[j]+=1
                a,u,_=model.action(l,prep,der=False)
                c,v,_=model.action(h,prep,der=False)
                assert (c-a)/2==G[j] and [(v0-u0)/2 for v0,u0 in zip(v,u,strict=True)]==A[j]
            key=put(n,x,2048,'Hilfsuhr' if k else 'Last','1e-40',b+k*(x[7]-x[0]-7))
            new[key]=dict(n=n,linear=str(b),slope=str(k),prep=fixed['prep'],state=list(map(str,x)),cert=info)
    assert len(data)==52 and len(new)==10
    return data,hidden,new

def infer(env,data,box,r):
    report={};out={}
    for key,pkt in sorted(data.items()):
        assert digest(pkt)==key and pkt['digits']==30
        # Ein gemeinsamer Radius für alle 52 anonymisierten Fälle.
        o=m.read(env,pkt,box,Q('1e-28')+Q('5e-31'))
        assert o and o['delta'].h-o['delta'].l<Q('2e-20')
        report[key]=dict(order=o['n'],current=bounds(r,o['delta']),terms=limits(r,o['parts']),
             det=bounds(r,o['det']),age=bounds(r,o['age']),wrong_age=bounds(r,o['excluded_age']),
             moments=limits(r,o['code']),times=limits(r,o['times']))
        out[key]=o
    return out,report

def independent(r,box,q,x,W,rad):
    # Gemeinsame Verschiebung von 7,8,9,10 einschliesslich des alten Stellers.
    n=q.n
    V,J,_=q.action(x[:2*n],False)
    J[3]+=W-2048
    def at(h):
        y=x[:2*n]
        for i in (7,8,9,10):y[i]+=h
        return q.action(y,False)[0]+(W-2048)*(y[3]-Q(19,6))
    raw=sum(J[7:11])
    for h in (Q(1,1000),Q(1,1024)):
        assert (at(h)-at(-h))/(2*h)==raw
    t=[box.around(v,rad)for v in x[:n]]
    w=[box.around(v,rad)for v in x[n:2*n]]
    B={7,8,9,10}
    flow=sum(c*w[j]*(t[j]-t[i])*(int(i in B)-int(j in B)) for(i,j),c in q.c.items()if (i in B)!=(j in B))
    assert not any(i in B and j not in B for i,j in q.c)
    delta=flow-m.K*(t[7]-7)
    assert delta.covers(raw)
    return delta,raw,J

def theory(env,box,r,pkt,o):
    # Hier wird erst nach der Bilanzrechnung die Hauptkette rekonstruiert.
    eps=Q('1e-28')+Q('5e-31')
    t,w,d,J,p,_=m.prepare(env,pkt,box,eps)
    R={i:p.get(i,0)-J[i]for i in m.P}
    def fit(i,j):
        v=m.div(R[i]-R[j],d[i]-d[j])
        return R[i]-d[i]*v,v
    u,v=fit(12,13);h,g=fit(14,18)
    D=d[16]+d[17]+d[20]-3*d[11]
    num=4*R[11]+R[7]+R[12]+R[13]+R[14]+R[18]+2*h+(d[19]+d[22])*g
    assert D.l>0 and num.h<Q('-.201')
    w[8]=m.div(num+o['delta'],8*D)
    w[9]=2*w[8]-v/8;w[10]=(23*w[8]-2*v-g)/8
    X={8:-R[11]/8-d[11]*w[8]}
    X[9]=2*X[8]-u/8;X[10]=(23*X[8]-2*u-h)/8
    for i in (8,9,10):
        assert w[i].l>0
        t[i]=t[7]+m.div(X[i],w[i])
    assert (w[9]-w[8]).l>0
    # Schichtspalten aus #537. Die Topologie wird von der Messung separat geprüft.
    cols={8:{7:1,11:-8,16:-8,17:-8,20:-8,12:16,13:16,14:-9,18:-9,19:-9,22:-9},
          9:{8:1,7:-9,12:-8,13:-8,14:16,18:16,19:16,22:16},
          10:{9:1,8:-9,7:16,14:-8,18:-8,19:-8,22:-8}}
    chain=[8,9,10]
    req=[]
    for i in chain:
        f=sum(c*w[j]*(t[j]-t[l])for j in range(i,11)for l,c in cols[j].items()if l not in range(i,11))
        g0=m.S*(19+sum(c*(t[i]-t[l])*(t[i]-t[l])for l,c in cols[i].items()))/2
        z=w[i]/m.S-(t[i]-t[i-1])
        assert ((f-g0)*z).h<0
        req.append((f,g0,z))
    (f,b,c),(u,v,k),(a,y,z)=req
    minors=[u*y-v*a,a*b-y*f,f*v-b*u]
    trip=minors[0]*c+minors[1]*k+minors[2]*z
    assert trip.h<Q('-.12')
    noise=-trip.h/sum(t0.upper()for t0 in minors)
    ell=t[7]-t[0];delta=o['delta']
    assert ell.h<7 and delta.l>Q('.201')
    return dict(length=bounds(r,ell),neutral=bounds(r,m.K*(ell-7)/2),
        preload=bounds(r,ell-2*delta/m.K),B=bounds(r,num),D=bounds(r,D),
        w=limits(r,[w[i]for i in chain]),t=limits(r,[t[i]for i in chain]),
        gap=bounds(r,w[9]-w[8]),rows=[limits(r,s)for s in req],
        kappa=limits(r,[m.div(a1-a2,a3)for a1,a2,a3 in req]),
        triple=bounds(r,trip),minimum_error=r.box(noise,0,16)[0]),t,w,cols

def compare(qs,r,box,s,data,hidden,out,env):
    rows=[];study={}
    for key,o in out.items():
        n,x,label,rad,force,status=hidden[key]
        assert n==o['n']
        q=qs[n]
        local,raw,J=independent(r,box,q,x,data[key]['W'],rad)
        d=o['delta']
        assert d.covers(raw) and d.covers(local.l) and d.covers(local.h)
        assert all(a.covers(x[i]) for i,a in zip((21,23,n-1),o['times'],strict=True))
        assert (r.norm(q.controls(x))<Q('1e-7'))==(status=='PASS')
        if force is not None:
            assert d.covers(force) and local.covers(force)
            if label=='Hilfsuhr':assert force>0
        else:
            assert r.norm([J[i]for i in q.U])<Q('1e-62')
            v,t,w,cols=theory(env,box,r,data[key],o)
            for i in (8,9,10):
                assert t[i].covers(x[i]) and w[i].covers(x[n+i])
                assert cols[i]=={l:y for(l,j),y in q.c.items()if j==i and y}
            v['precision']={}
            for p in (10,11,12,13,14,16,20,24,30):
                a=m.read(env,s.packet(n,x,r,p),box,rad+Q(1,2*10**p))
                v['precision'][str(p)]=bounds(r,a['delta']) if a else None
                if a:assert a['delta'].covers(raw) and a['n']==n
            v['current']=bounds(r,d);v['terms']=limits(r,o['parts'])
            v['key']=key
            study[str(n)]=v
        rows.append(dict(key=key,n=n,kind=label,control=status,W=data[key]['W'],
                    read=bounds(r,d),cut=bounds(r,local,27),given=None if force is None else r.dec(force,24),
                    max_error=narrowed(r,(d-local).upper())))
    x,y=study['25'],study['26']
    assert Q(x['length'][0])>Q(y['length'][1])
    assert Q(y['current'][0])-Q(x['current'][1])>Q('.0007034')
    assert sum(r0['control']=='OUT'for r0 in rows)==12
    return dict(original=study,checks=rows)

def run(home,s,e,old,r,ms,rf,box):
    qs={n:r.Case(n)for n in (25,26)}
    env=setup(s,qs)
    data,hidden,new=source(home,old,qs,s,r,rf,ms)
    out,report=infer(env,data,box,r)
    h=digest(report)
    print('PASS 52 Strombestimmungen aus frühen Daten',h,flush=True)
    check=compare(qs,r,box,s,data,hidden,out,env)
    assert h==digest(report)
    check.update(input_sha256=digest(data),current_sha256=h)
    return dict(Eingaben=data,Strom=report,Kontrolle=check,Quellen=new)
