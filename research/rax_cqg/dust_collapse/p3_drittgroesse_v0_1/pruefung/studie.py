# SPDX-License-Identifier: Apache-2.0
"""Exakte Prüfungen und nach aussen gerundete Einschliessungen."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
import json
import antwort as a,versuch as v

def enc(x):return (json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
def digest(x):return sha256(enc(x)).hexdigest()
def load(base,name):return json.loads((base/(name+'.json')).read_bytes())
def bnd(r,z,k=24):return [r.box(z.l,0,k)[0],r.box(z.h,0,k)[1]]
def rng(r,z,k=24):return [bnd(r,x,k)for x in z]
def pack(r,z,k=24):return {i:rng(r,ls,k)for i,ls in z.items()}
def strict(z):
    assert not z.covers(0)
    return min(abs(z.l),abs(z.h))
def det(x):
    u,v,w=x
    return sum(u[i]*(v[(i+1)%3]*w[(i+2)%3]-v[(i+2)%3]*w[(i+1)%3])for i in range(3))
def check(pred,observed):
    err=0
    for k,vs in pred.items():
        for z,t in zip(vs,observed[k],strict=True):
            if k=='u' and z.l==z.h==0:assert t.covers(0)
            else:assert z.l<=t.l<=t.h<=z.h,(k,z.l,t.l,t.h,z.h)
            err=max(err,(z-t).upper())
    assert err<Q('1e-19')
    return err
def rows(r,z):
    return r.tp([z[k]for k in ('f','g','h','d')])
def design(q):
    # Direkte Kontrolle der Dreiecksgestalt am Originalgraphen.
    assert q.x[q.n+7]==a.S
    assert not any(i in v.I and j not in v.I for i,j in q.c)
    for i in v.I:
        assert a.K[i-8]==a.S*sum(c for(j,k),c in q.c.items()if k==i)
        assert [q.c[j,i] for j in range(8,i)]==a.C[i-8]
        for l in [(11,16),(12,13),(14,18)][i-8]:
            assert q.c[l,i]==-8 and all(q.c[l,k]==0 for k in range(i+1,11))
def rank(r,z,t):
    d=det([z[k]for k in ('f','g','h')])
    old=det([z[k]for k in ('f','g','d')])
    pivots=[64*a.S*a.S*(t[l]-t[j])for j,l in [(11,16),(12,13),(14,18)]]
    jac=z['h'][0]*z['h'][1]*z['h'][2]
    for val in pivots:jac*=val
    assert min(map(strict,z['h']))>Q('0.01')
    strict(jac);strict(d)
    return dict(det=bnd(r,d),old=bnd(r,old),pivots=rng(r,pivots),jacobian=bnd(r,jac))
def linear(r,refs):
    fit={};stack=[]
    for n,z in refs.items():
        cols=[z[k]for k in ('f','g','h')]
        D=det(cols)
        beta=[a.thin(det(cols[:j]+[z['d']]+cols[j+1:])/D) for j in range(3)]
        fit[n]=rng(r,beta)
        stack.extend(rows(r,z))
        if n=='25':first=beta
    transfer=[row[-1]-r.dot(row[:3],first)for row in stack[3:]]
    assert transfer[2].h<Q('-.156')
    best=0
    for ids in combinations(range(6),4):
        block=[stack[i]for i in ids];M=[row[:3]for row in block]
        b=[(-1)**j*det(M[:j]+M[j+1:])for j in range(4)]
        den=sum(x.upper()for x in b)
        if not den:continue
        num=r.dot(b,[row[3]for row in block])
        if num.covers(0):continue
        bound=strict(num)/den
        if bound>best:
            best=bound;dual=dict(rows=list(ids),minors=rng(r,b),numerator=bnd(r,num),
                              denominator_upper=r.box(den,0,24)[1],lower=r.box(bound,0,20)[0])
    assert best>Q('.001')
    return dict(coefficients=fit,transfer=rng(r,transfer),dual=dual)
def run(home,prev,sc,e,old,r,ms,rf,box):
    import vergleich
    assert a.S==e.S
    qs={n:r.Case(n)for n in (25,26)}
    for q in qs.values():design(q)
    data,hidden,new=vergleich.source(prev,old,qs,sc,r,rf,ms)
    assert data==load(home,'Eingaben') and new==load(home,'Quellen')
    original={v['key']:v for v in load(home,'Kontrolle')['checks']}
    assert set(data)==set(original)
    # Phase 1. Nur die virtuellen Messgeräte haben Zugriff auf den Zustand.
    measurements={};refkeys={};feeds={}
    for key,(n,x,label,rad,force,status) in sorted(hidden.items()):
        assert (label,n,status)==tuple(original[key][k]for k in ('kind','n','control'))
        q=qs[n];z=v.pulse(q,x,Q(1,1024))
        assert z['h']==v.moments(q,x[:n])
        if label=='Referenz':
            assert z==v.pulse(q,x,Q(1,2048))
            refkeys[str(n)]=key;feeds[str(n)]=z
        measurements[key]={k:[r.box(u,Q('1e-23'),26)for u in values]for k,values in z.items()}
    # Phase 2. Auslese und Lastvorhersagen ohne die Zielzustände.
    guesses={k:a.read(pkt,box)for k,pkt in measurements.items()}
    changed={n:{tag:a.read(measurements[key],box,df,dg)for tag,df,dg in a.plan()}for n,key in refkeys.items()}
    forecasts=dict(base={k:pack(r,z)for k,z in guesses.items()},
                   loads={n:{tag:pack(r,z)for tag,z in vs.items()}for n,vs in changed.items()})
    seal=digest(forecasts)
    print('PASS 52 Auslesen, 28 Lastvorhersagen, SHA-256',seal,flush=True)
    # Phase 3. Vergleich mit Zustandsdaten und separater Neulösung.
    checks={};refs={};controls={};rotations={};diag={};switch={}
    for key,pkt in measurements.items():
        n,x,label,rad,force,status=hidden[key];q=qs[n]
        assert x[n+7]==a.S
        t=[box.around(u,rad)for u in x[:2*n]]
        z=v.state(q,t);z['u']=[box.Box(0)]*3
        check({k:[box.Box(*u)for u in vs]for k,vs in pkt.items()},z)
        error=check(guesses[key],z)
        assert all(guesses[key]['u'][i].covers(0) for i in range(3))
        pure=v.state(q,x)
        assert r.mv(r.tp(a.H(pure['p'],pure['h'])),pure['y'])==pure['f']
        checks[key]=dict(n=n,kind=label,control=status,error=r.box(error,0,28)[1],
              target=rng(r,z['d']),contrast=bnd(r,z['contrast'][0]),**rank(r,z,t))
        if label!='Referenz':continue
        ns=str(n);refs[ns]=z
        diag[ns]=rng(r,[j/h-y for j,h,y in zip(z['f'],z['h'],z['y'],strict=True)])
        switch[ns]=bnd(r,guesses[key]['contrast'][0]*guesses[key]['h'][0]/a.S)
        rotations[ns]=[]
        for u in [Q(-1,1024),Q(1,1024)]:
            alt=v.rotate(q,x,u)
            rotations[ns].append(dict(u=str(u),h8=r.dec(alt['h'][0],24),d8=r.dec(alt['d'][0],24),
                       change=r.dec(alt['contrast'][0]-pure['contrast'][0],24)))
    assert len(checks)==52 and sum(u['control']=='OUT'for u in checks.values())==12
    assert set(refs)=={'25','26'}
    law=linear(r,{n:refs[n]for n in ('25','26')})
    for ns,key in sorted(refkeys.items()):
        n=int(ns);q=qs[n];z=feeds[ns];controls[ns]={}
        for tag,df,dg in a.plan():
            ans=changed[ns][tag]
            F=[x+y for x,y in zip(z['f'],df,strict=True)]
            G=[x+y for x,y in zip(z['g'],dg,strict=True)]
            xx,rad,info=v.newton(q,r,F,G)
            t=[box.around(x,rad if j in (*v.I,n+8,n+9,n+10)else 0)for j,x in enumerate(xx)]
            obs=v.state(q,t);obs['u']=[t[i]-q.x[i]for i in v.I]
            assert all(obs[k][i].covers(b[i])for k,b in [('f',F),('g',G)]for i in range(3))
            error=check(ans,obs)
            assert strict(ans['contrast'][0])>Q('0.00001')
            assert (ans['contrast'][0].h<0)==(tag=='F8-')
            if not any(dg):
                # Nur h und p der Ausgangslage, ohne Eingangskraft und Zielgewicht.
                delta=a.invert(guesses[key]['p'],guesses[key]['h'],df)
                assert all(d.l-rad<=xx[n+j]-q.x[n+j]<=d.h+rad for j,d in zip(v.I,[a.S*x for x in delta],strict=True))
            controls[ns][tag]=dict(df=list(map(str,df)),dg=list(map(str,dg)),cert=info,
                           contrast=bnd(r,obs['contrast'][0],35),error=r.box(error,0,28)[1])
    assert seal==digest(forecasts)
    return dict(Impulse=measurements,Prognosen=forecasts,Pruefung=dict(keys=refkeys,checks=checks,
          switches=switch,diagonal_error=diag,linear=law,rotations=rotations,loads=controls,
          forecast_sha256=seal,pulse_sha256=digest(measurements)))

if __name__=='__main__':
    from ursprung import archive,ROOT
    with archive() as args:
        for name,obj in run(*args).items():(ROOT/(name+'.json')).write_bytes(enc(obj))
