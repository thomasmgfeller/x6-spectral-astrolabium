"""Wirkungsstrom und ortsunabhängige Schwerpunktschranken auf den frühen Uhrflächen."""
from fractions import Fraction as F


def brauchbare_kanten(t, y, w, original, delta, I):
    edges=dict(original)
    edges[22,21]=edges[22,21]+I(100-delta,100+delta)
    edges[22,7]=edges[22,7]+I(-F(89,8)-delta,-F(89,8)+delta)
    J={}
    for (i,j),k in edges.items():
        assert t[i].h<t[j].l
        value=k*w[j]*(y[j]-y[i])
        if value.l==value.h==0:
            continue
        assert value.l*value.h>0
        J[i,j]=value
    return J


def phasen(t,J):
    lo,hi=F(15,32),F(17,32)
    assert {i for i,u in enumerate(t) if u.h>=lo and u.l<=hi}=={21,22}
    assert lo<t[22].l<=t[22].h<t[21].l<=t[21].h<hi
    past={i for i,u in enumerate(t) if u.h<lo}
    phases=[]
    for extra,limits in [((),(lo,t[22].h)),((22,),(t[22].l,t[21].h)),((22,21),(t[21].l,hi))]:
        early=past|set(extra)
        phases.append((limits,tuple(e for e in J if e[0] in early and e[1] not in early)))
    return phases


def schnittgrenze(t,D,J,edges,low,high,I,b=17):
    weights={k:[] for k in ('positiv','negativ','betrag')}
    for i,j in edges:
        q=J[i,j]
        # Für die tatsächlich aktiven Geraden gilt 0 <= f <= 1.
        f=(I(low,high)-t[i])/(t[j]-t[i])
        f=I(max(F(0),f.l),min(F(1),f.h))
        interp=(D[b][i]+f*(D[b][j]-D[b][i])).h
        cap=min(D[b][i]+high-t[i].l, D[b][j]+t[j].h-low, interp)
        assert cap>=0
        sign='positiv' if q.l>0 else 'negativ'
        mag=q if q.l>0 else -q
        for name in [sign,'betrag']:
            weights[name].append((cap,mag))
    return {name:sum(cap*mag.h for cap,mag in entries)/sum(mag.l for _,mag in entries)
            for name,entries in weights.items()}


def pruefe_strom(t,c,J,D,L,I):
    phases=phasen(t,J)
    estimates={}
    for (lo,hi),edges in phases:
        # Festes dyadisches Raster innerhalb jeder der drei Uhrenphasen.
        for k in range(16):
            t0=lo+(hi-lo)*k/16
            t1=lo+(hi-lo)*(k+1)/16
            for name,x in schnittgrenze(t,D,J,edges,t0,t1,I).items():
                estimates[name]=max(estimates.get(name,F(0)), x+c[17].h)
    assert max(estimates.values())<F(52,100) and max(estimates.values())<L
    assert not any(j==22 for i,j in J)
    new={j:val for (i,j),val in J.items() if i==22}
    assert set(new)=={7,8,9,10,21} and {j for j,v in new.items() if v.l>0}=={9,21}
    up=sum((v for v in new.values() if v.l>0),I())
    net=sum(new.values(),I())
    assert up.l>0 and net.l<=0<=net.h
    e_before=set(phases[0][1])
    e_after=set(phases[1][1])
    assert e_before<=e_after and e_after-e_before=={(22,j) for j in new}
    return {'Obergrenzen_ganzes_Fenster':{k:str(v) for k,v in estimates.items()},
            'Phasenanzahl':len(phases),'Teilintervalle_je_Phase':16,'Stromgroesse':'rohe Uhr',
            'Eingehende_nichtverschwindende_Stroeme_22':0,'Stroeme_ab_22':{str(j):v.data() for j,v in new.items()},
            'Sprung_positiver_Strom':up.data(),'Sprung_Betragsstrom':(2*up).data(),
            'vorzeichenbehafteter_Summenstrom':[(sum((J[e] for e in es),I())).data() for _,es in phases]}
