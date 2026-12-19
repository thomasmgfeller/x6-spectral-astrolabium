# SPDX-License-Identifier: Apache-2.0
"""Exakte Vergleichsrechnung zu den X6-Archivordnungen. Keine Installation."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import csv, io, json, sys, math, struct

if not __debug__:
    raise RuntimeError('Ohne -O ausführen')
EPS=Q(1,10**11)
K=2**22
H=EPS*Q(1901,10**6)/K
RADIUS=Q(1,10**58)
BETA=(1,-9,16,-8)

def csvbytes(rows):
    buf=io.StringIO()
    csv.writer(buf,lineterminator='\n').writerows(rows)
    return buf.getvalue().encode('utf-8')

def asjson(obj):
    return (json.dumps(obj,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode('utf-8')

def signature(n,edges):
    past={i:set() for i in range(n)}
    for i,j in edges:
        past[j].add(i)
    idx=sorted(range(n),key=lambda i:(len(past[i]),i))
    pos={i:k for k,i in enumerate(idx)}
    assert all(pos[i]<pos[j] for i,j in edges)
    future={i:set() for i in idx}
    for i,j in edges:
        future[i].add(j)
    sizes={(i,j):len(future[i]&past[j]) for i,j in edges}
    hist=Counter(sizes.values())
    links={e for e,k in sizes.items() if k==0}
    out={}
    out[f'N{n}_Index.csv']=csvbytes([['topological_index','archive_id'],*enumerate(idx)])
    reconstructed={}
    for name,rel in [('C',edges),('L',links)]:
        rows=[[int((a,b) in rel) for b in idx] for a in idx]
        data=csvbytes(rows)
        out[f'N{n}_{name}.csv']=data
        decoded=list(csv.reader(io.StringIO(data.decode())))
        assert len(decoded)==n and all(len(row)==n for row in decoded)
        reconstructed[name]={(idx[a],idx[b]) for a in range(n) for b in range(n)
                              if int(decoded[a][b])}
    closure=reconstructed['L'].copy()
    for x in reversed(idx):
        closure.update({(a,b) for a,y in closure if y==x for z,b in closure if z==x})
    assert closure==edges==reconstructed['C'] and reconstructed['L']==links
    assert all(past[i]<past[j] for i,j in edges)
    B=n-sum(c*hist[k] for k,c in enumerate(BETA))
    stats=dict(R=len(edges),R_ueber_Paare=str(Q(len(edges),math.comb(n,2))),
               R_ueber_N2=str(Q(len(edges),n*n)),N0_bis_N3=[hist[k] for k in range(4)],
               B=B,spaetere_Archivnummer_vor_frueherer=sum(i>j for i,j in edges))
    return out,stats,past,future

def extend(n,past,future,aut,base):
    # Alle Ideale durch Entfernen jeweils eines maximalen Elements.
    U=frozenset(range(n))
    I=U-{0,1,2,8,9,10,n-1}
    registry={}
    @cache
    def count(S):
        top=sorted(i for i in S if not S & future[i])
        registry[S]=top
        return sum(count(S-{i}) for i in top) if S else 1
    e=count(U)
    assert e=={25:2139988236,26:11713528128}[n] and e%aut==0
    assert len(registry)=={25:470,26:506}[n]
    rows=[['past_archive_ids','active_inner_equations','witness_i','k_i','beta_i',
           'global_swap_lost','delta_B','classification']]
    total=Counter()
    beta_control={}
    for S in sorted(registry,key=lambda v:(len(v),sorted(v))):
        assert all(past[i]<=S for i in S)
        k={i:len(S&future[i]) for i in S}
        beta={i:BETA[j] if j<4 else 0 for i,j in k.items()}
        active={i for i in S&I if beta[i]}
        witness=['','','']
        if S&I:
            inner_max=[i for i in S&I if not (future[i]&S&I)]
            assert inner_max and all(k[i]<=3 for i in inner_max)
            i=min(inner_max)
            assert i in active
            witness=[i,k[i],beta[i]]
            status='old_J_changed'
        else:
            assert S==set(range(len(S))) and len(S)<=3
            assert [beta[i] for i in sorted(S)]==[[],[1],[-9,1],[16,-9,1]][len(S)]
            status='boundary_root' if len(S)==2 else 'no_root'
        if S==past[18]|{18}:
            beta_control=beta
        lost=len(S&{17,20})==1
        total[status]+=1
        total['global_swap_lost']+=lost
        total['J18_changed']+=18 in active
        total['J17_or_J20_changed']+=bool(active & {17,20})
        total['future_of_18']+=18 in S
        rows.append([' '.join(map(str,sorted(X))) for X in [S,active]]+
                    witness+[int(lost),1-sum(beta.values()),status])
    assert total['old_J_changed']==len(registry)-4
    assert total['boundary_root']==1 and total['global_swap_lost']==132
    assert beta_control=={0:0,1:0,2:-8,15:16,16:-9,17:-9,18:1,20:-9}
    # t* = (sqrt(161)-1)/8. In Q[s]/(s²-161), coefficients of 20-2t*-8t*².
    a,b=Q(-1,8),Q(1,8)
    assert (20-2*a-8*(a*a+161*b*b),-2*b-16*a*b)==(0,0)
    assert 9**2<161<17**2 and (-2-16*a,-16*b)==(0,-2)
    series=[]
    for target in (n,100,1000,100000):
        m=target-n
        nn=[base['N0_bis_N3'][k]+(m if k<2 else 0) for k in range(4)]
        r=base['R']+2*m
        bdg=target-sum(c*z for c,z in zip(BETA,nn,strict=True))
        assert bdg==base['B']+9*m
        series.append(dict(N=target,m=m,N0_bis_N3=nn,B=bdg,R=r,
                           fraction=str(Q(r,math.comb(target,2)))))
    return (dict(Ideale=len(registry),lineare_Erweiterungen=e,Aut=aut,
                 natuerliche_Beschriftungen=e//aut,Befunde=dict(total),
                 parallele_Randkopien=series),csvbytes(rows),beta_control)

def certify_fz(t,beta):
    # Positive Wurzel eines z oberhalb von 18. Intervallrechnung auf
    # Koordinatenboxen des ursprünglichen Einschlusses, t_z = t18 + d.
    def bound(d,power):
        lo=hi=Q(19 if power==2 else 0)
        for i,b in beta.items():
            x=t[18]+d-t[i]
            radius=2*RADIUS if i!=18 else Q(0)
            assert x>=radius
            lr=[b*(x+sgn*radius)**power for sgn in (-1,1)]
            lo+=min(lr)
            hi+=max(lr)
        return lo,hi
    assert sum(beta.values())==-18 and bound(0,1)[1]<0
    l,r=Q(1567876,10**7),Q(1567877,10**7)
    assert bound(l,2)[0]>0 and bound(r,2)[1]<0
    return str(l),str(r)

def numeric(centers,control):
    assert sys.float_info.mant_dig==53 and sys.float_info.radix==2 and sys.float_info.rounds==1
    assert 1.0-float(EPS)!=1 and float(H)>0
    assert struct.unpack('f',struct.pack('f',1-float(EPS)))[0]==1
    rows=[['id','valid','branch','w6_center','x_center','P_center','x_over_h_approx',
           'rounded_absolute_difference','rounded_relative_difference','P_binary64_over_K',
           'control_gap_lo','control_gap_hi']]
    counter=Counter()
    for key,v in sorted(centers.items()):
        n,_,_,branch=key.split('_')
        n,s=int(n),int(branch)
        y=list(map(Q,v))
        assert len(y)==2*n+4
        w6=y[n+6]
        valid=w6>RADIUS
        assert valid or (w6 < -RADIUS and key=='26_8.45_4_+1')
        counter['invalid' if not valid else 'asymmetric' if s else 'neutral']+=1
        a,b=y[17],y[20]
        x=b-a
        P=y[2*n+2]-y[2*n+1]
        assert abs(P/K-x)<=2*RADIUS*(1+Q(1,K))
        mid=Q(39,8)
        assert all(abs(u-mid)+RADIUS<Q(math.ulp(float(mid)))/2 for u in [a,b])
        lost=float(b)-float(a)
        direct=float(x)
        p=float(P)/K
        assert lost==0
        if s:
            assert s*x-2*RADIUS>H and s*P-2*RADIUS>K*H
            if valid:
                assert Q('1.0468')*H < abs(x)-2*RADIUS < abs(x)+2*RADIUS < Q('1.0608')*H
                counter['lost_on_absolute_rounding']+=1
            for sign in (-1,1):
                assert s*float(x+sign*2*RADIUS)>float(H)
                assert s*float(P+sign*2*RADIUS)/K>float(H)
        else:
            assert x==P==0
        bounds=certify_fz(y[:n],control[n]) if valid else ('','')
        rows.append([key,int(valid),s,str(w6),str(x),str(P),float(x/H),lost,direct,p,*bounds])
    assert counter==dict(invalid=1,asymmetric=20,neutral=10,lost_on_absolute_rounding=20)
    return dict(counter),csvbytes(rows)

def run(origin):
    model=json.loads((origin/'basis/quellen/Modell.json').read_bytes())[0]
    centers=json.loads((origin/'basis/Zentren_neu.json').read_bytes())
    autos=json.loads((origin/'Ordnung.json').read_bytes())['ordnungen']
    out,summary,control={},{},{}
    for n in [25,26]:
        inp=model[str(n)]['E']
        rel=set(map(tuple,inp))
        assert len(rel)==len(inp)
        files,stats,past,future=signature(n,rel)
        assert (len(rel),stats['B'])=={25:(190,46),26:(205,-48)}[n]
        out.update(files)
        aut=autos[str(n)]['automorphismen_ohne_mit_Marken']['voll'][0]
        assert aut=={25:4,26:8}[n]
        ext,rows,control[n]=extend(n,past,future,aut,stats)
        summary[str(n)]={**stats,**ext}
        out[f'N{n}_Erweiterungen.csv']=rows
    summary['A7'],out['Praezision.csv']=numeric(centers,control)
    out['Befunde.json']=asjson(summary)
    return out
