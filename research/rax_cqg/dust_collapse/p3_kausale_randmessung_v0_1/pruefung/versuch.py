# SPDX-License-Identifier: Apache-2.0
"""Prüfung der Vorhersagen, F kommt ausschliesslich in der Zielkontrolle vor."""
import json
from fractions import Fraction as Q
from collections import defaultdict
from hashlib import sha256
from basis import ROOT,basis
from box import Box,around
from daten import raster,cases,generate
from leser import look,moments,law,work,increment

def enc(v):return (json.dumps(v,indent=2,ensure_ascii=False,sort_keys=True)+'\n').encode()
def marked(q,mask):
    n=q.n
    assert mask==[sum(1<<i for i,j in q.c if j==k) for k in range(n)]
    assert all((i,j)in q.mid for i,j in q.c)
    past=sorted([i for i,j in q.c if j==7]+[7])
    c={(i,j):v for (i,j),v in q.c.items() if j in past and v}
    assert all(i in past for i,j in c)
    rows=[11,12,13,14,18,7]
    standard=[(-8,0,0),(16,-8,0),(16,-8,0),(-9,16,-8),(-9,16,-8),(1,-9,16)]
    for i,x in zip(rows,standard,strict=True):
        assert tuple(q.c.get((i,j),0)for j in [8,9,10])==x
        assert all(q.c.get((j,i),0)==0 and (j in [8,9,10] or q.c.get((i,j),0)==0)
                   for j in range(n) if j not in past)
    for (i,j),v in q.c.items():
        if j in (8,9) or (i in rows and j not in past):
            assert v==[1,-9,16,-8,0][min(4,len(q.mid[i,j]))]
    links={j:sorted(i for i,k in q.c if k==j and not q.mid[i,k])for j in past}
    assert all(sum(1 for i,j in q.c if j==k and not q.mid[i,j])==1 and not q.mid[k-1,k]for k in [8,9,10])
    return links,c

def collect(links,j,depth):
    """Auf jedem Link wird die Menge der bisherigen Wege weitergereicht."""
    if depth==0:return []
    return [(j,k) for k in links[j]]+[(j,)+p for k in links[j] for p in collect(links,k,depth-1)]

def traffic(links):
    moves=[]
    for h in range(1,21):
        paths=collect(links,7,h)
        mid=defaultdict(set)
        for p in paths:mid[p[-1]].update(p[1:-1])
        layers=[sorted(i for i in mid if len(mid[i])==k) for k in range(3)]
        moves.append(dict(depth=h,count=len(paths),layers=layers,origins=len(mid)))
        if set(mid)==set(links)-{7} and len(paths)==len(collect(links,7,h+1)):break
    assert moves[4]['layers']==layers==[[14,18,19,22],[12,13],[11,16,17,20]]
    assert all(v['layers']!=layers for v in moves[:4])
    return moves,paths

def dec(q,n=12):return fmt(round(Q(q)*10**n),n)
def fmt(i,n):
    return ('-' if i<0 else '')+str(abs(i)//10**n)+'.'+str(abs(i)%10**n).zfill(n)
def up(q,n=18):return fmt(-(-Q(q)*10**n//1),n)
def down(q,n=18):return fmt(Q(q)*10**n//1,n)

def read(t,w,c,layers):
    mu=moments(t,layers)
    h=look(t,w,c)
    length,B=law(mu,h['x'])
    return dict(**h,L=length,B=B,t9=h['y']+t[7],R=work((length,B),h['y']-h['x']))

def packet(t,w,stop):
    if stop==8:return {**t,8:w['t8']},{k:w[k]for k in (7,11,12,13,14)}
    return dict(t),{k:w[k]for k in (7,11,12,13,14,18)}

def predict(t,w,stop,c,layers):
    T,W=packet(t,w,stop)
    assert 9 not in T and 10 not in T and all(i not in W for i in (8,9,10))
    assert (8 in T)==(stop==8)
    return read(T,W,c,layers)

def signal(t,w,c,layers,stop,e,rad):
    # Zusätzliche Rundung nach aussen. Zeit- und Gewichtsfehler
    # sind unabhängige absolute Abweichungen in Modelleinheiten.
    def widen(z):
        m=Q(round(z*10**20),10**20)
        return around(m,e+rad+abs(z-m))
    T,W=packet(t,w,stop)
    return read({i:widen(x) for i,x in T.items()},{i:widen(x)for i,x in W.items()},c,layers)

def run(home,qs,extra,r,masks,transfer):
    vs,excluded=cases(home,qs,extra,transfer)
    layers_by={};graphs=[]
    for n in qs:
        links,c=marked(qs[n],masks[n-25])
        moves,paths=traffic(links)
        graphs.append((links,c))
        layers_by[n]=moves[-1]['layers']
    assert graphs[0]==graphs[1]
    sources,cp=graphs[0]
    packets={}; mapping={}; readers={}; lengths={}
    for key,q,x,rad in vs:
        n=q.n
        t={i:x[i] for i in sources}
        w={i:x[n+i]for i in (7,11,12,13,14,18)}
        # Nachrechnen der Wegzeiten über alle Hasse-Wege, auch bei Mehrfachankunft.
        for p in paths:
            assert t[7]-t[p[-1]]==sum(t[i]-t[j]for i,j in zip(p,p[1:]))
        assert set(t)=={p[-1]for p in paths}|{7}
        raw=dict(times={str(i):str(v)for i,v in t.items()},weights={str(i):str(v)for i,v in w.items()},
                 next_clock=str(x[8]),radius=str(rad))
        h=sha256(enc(raw)).hexdigest()
        packets[h]=raw;mapping[key]=h
    assert len(packets)==len(vs)
    layers=layers_by[25]
    assert layers_by[26]==layers
    errors=defaultdict(list)
    eight={}
    for h,raw in sorted(packets.items()):
        t={int(i):Q(v)for i,v in raw['times'].items()}
        w={int(i):Q(v)for i,v in raw['weights'].items()}
        w['t8']=Q(raw['next_clock'])
        rad=Q(raw['radius'])
        eight[h]=[t[k]for k in [7,14,18,19,22,12,13]]+[w['t8']]

        for stop in [7,8]:
            y=predict(t,w,stop,cp,layers)
            assert y['L']>0 and y['y']>y['x']>0
            readers[h,stop]=y
            for d in raster()['radii_exponents']:
                e=Q(1,10**d)
                try:
                    z=signal(t,w,cp,layers,stop,e,rad)
                    if min(z[k].l for k in ('x','w8','w9','L'))<=0 or z['y'].l<=z['x'].h:
                        raise ZeroDivisionError
                    if stop==7 and (z['w10'].l<=0 or z['t10'].l<=z['t9'].h):
                        raise ZeroDivisionError
                    errors[stop,d].append((h,z))
                except ZeroDivisionError:errors[stop,d].append((h,None))
    # Erst nach den Messungen werden Referenzwerte der vollständigen Wirkung ausgewertet.
    rows=[]; targets={}; grouped=defaultdict(list)
    for key,q,x,rad in vs:
        n=q.n; h=mapping[key];t=x[:n]
        shift=transfer[int(key[1:])-1]['delta'] if key[0]=='C' else '0'
        a,b,g=x[n+8:n+11]
        _,grad,H=q.action(x)
        R=grad[n+8]-grad[n+9]
        err=2*rad*(r.op(H)+q.L*rad)
        assert err<Q(1,10**19)
        assert all(abs(grad[i])<=err for i in [7,11,12,13,14,18])
        targets[h]=(R,err)
        sol=dict(w8=a,w9=b,w10=g,contrast=(a-b)/(a+b),x=t[8]-t[7],y=t[9]-t[7],t9=t[9],t10=t[10],R=R)
        for stop in (7,8):
            y=readers[h,stop]
            assert all(abs(sol[k]-y[k])<Q(1,10**44) for k in sol if k in y)
            for j in [11,12,13,14,18]:
                assert abs(t[j]-t[7])>Q(1,10)
            assert min(abs(t[12]-t[13]),abs(t[14]-t[18]))>Q(1,10)
        # Geometrische Messung nach Ankunft bei 9 ohne Gewichte und ohne Sollreaktionen.
        mu=moments(t,layers)
        L,B=law(mu,t[8]-t[7])
        z=t[9]-t[8]
        assert work((L,B),z)==R and mu[1]>0
        assert (2*sum(t[7]-t[i]for i in layers[0])>sum(t[7]-t[i]for i in layers[1]))
        # Umschlossene Reaktion an 9 bei reinem Zeitfehler von 10^-6.
        u=[around(v,Q(1,10**6)+rad)for v in t]
        S,D=law(moments(u,layers),u[8]-u[7])
        E=(work((S,D),u[9]-u[8])-R).upper()+err
        assert E<Q(1,100)
        slope=40*(L+z)
        assert slope>100 and S.l>0 and (40*(S+u[9]-u[8])).l>147
        assert abs(grad[n+8]-grad[n+9]-work((L,B),z))==0
        row=dict(label=key,N=n,delta=shift,packet=h,w8=dec(a),w9=dec(b),t8=dec(t[8]),t9=dec(t[9]),t10=dec(t[10]),
            L=dec(L),B=dec(B),R=dec(R),R7=dec(readers[h,7]['R']),R8=dec(readers[h,8]['R']),
            R_bound=[down(R-err),up(R+err)],noise9=up(E),slope=dec(slope),Jmin=dec(slope/5000))
        rows.append(row)
        if key[0]!='R':
            assert t[9]in (Q(9),Q(37,4),Q(19,2),Q(73,8),Q(75,8),Q(77,8))
            grouped[key[0],n,a,b,shift].append((key,t[9],z,L,R,err))
    stability=[]
    for (stop,d),rr in sorted(errors.items()):
        assert len(rr)==len(vs)
        out=[]
        for h,z in rr:
            if z is None:continue
            R,err=targets[h]
            assert z['R'].covers(R)
            out.append((z['R']-R).upper()+err)
        stability.append(dict(stop=stop,exp=d,valid=len(out),passed=sum(e<Q(1,100)for e in out),
                              worst=up(max(out))if out else None))
    assert all(s['passed']==len(vs) for s in stability if (s['stop']==7 and s['exp']>=14) or
               (s['stop']==8 and s['exp']>=10))
    changes=[]
    def coef(g):
        t7,a,b,c,d,e,f,t8=g
        return 9*t7-16*(a+b+c+d)+8*(e+f)-t8
    def beta(g):
        t7,a,b,c,d,e,f,t8=g
        return 48*t7-16*(a+b+c+d)+8*(e+f)
    frozen=beta(eight[mapping['R25']])
    for (block,n,a,b,shift),values in grouped.items():
        # Zeitänderung mit eingefrorener Vergangenheit der ersten Lösung.
        # Unabhängige Abweichung nach erneuter Lösung aller inneren Gleichungen.
        for i,(key,t,z,L,R,err) in enumerate(values):
            for k,u,_,_,V,e in values[i+1:]:
                dt=u-t
                pred=increment(L,z,dt)
                assert dt>0 and pred==work((L,0),z+dt)-work((L,0),z)
                diff=abs(pred-(V-R))
                clocks=eight[mapping[key]]
                # T und T+h sind vorgegebene Randzeiten, keine ausgegebenen t9-Schätzungen.
                assert pred==dt*(40*t+20*dt+coef(clocks))
                assert dt in [Q(1,4),Q(1,2)]
                root_error=diff+err+e+90*dt*Q(1,10**40)
                assert root_error<Q(81,10**7) and root_error+90*dt*Q(1,5000)<Q(1,100)
                const=pred+dt*(frozen-beta(clocks))
                # Kontrollmodell ohne Fallinformation über die früheren Schichten.
                no_shell=pred-dt*beta(clocks)
                changes.append(dict(delta=shift,first=key,last=k,N=n,step=str(dt),predicted=dec(pred),
                     observed=dec(V-R),abs_error=up(diff),root_bound=up(root_error),
                     fixed_beta_error=up(abs(const-(V-R))),omit_beta_error=up(abs(no_shell-(V-R))),
                     clocks12=[round(x*10**12)for x in clocks],T8=int(t*8),H4=int(dt*4),
                     actual_interval=[down(V-R-e-err),up(V-R+e+err)]))
    assert len(changes)==88 and len(rows)==97
    assert len([j for j in changes if Q(j['delta'])!=0])==24
    assert all((Q(j['fixed_beta_error'])<Q(1,100))==(Q(j['delta'])==0) for j in changes)
    assert all(Q(j['omit_beta_error'])>17 for j in changes)
    assert all(Q(j['fixed_beta_error'])>Q(6,100)for j in changes if Q(j['delta'])!=0)
    for n in (25,26):
        # Die beiden Extremwerte widerlegen auch einen frei gewählten konstanten Beitrag.
        ends=[u for u in changes if u['N']==n and u['step']=='1/2' and abs(Q(u['delta']))==Q(3,500)]
        assert len(ends)==2
        null=[]
        for j in ends:
            t7,*_,t8=eight[mapping[j['first']]]
            base=(40*Q(j['T8'],8)+10-39*t7-t8)/2
            l,r0=map(Q,j['actual_interval'])
            null.append(around((l+r0)/2-base,(r0-l)/2+Q('1e-36')))
        assert null[0].l-null[1].h>Q(53,100)
    return {'Messpakete':packets,'Ergebnis':dict(rows=rows,excluded=excluded,protocol=moves,
            changes=changes,stability=stability)}
