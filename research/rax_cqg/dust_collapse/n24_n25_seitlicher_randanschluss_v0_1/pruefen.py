"""Interval witnesses for a material connection to an existing future collar.
All proof arithmetic is rational. Run with Python >=3.10, without -O.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import ceil, floor, isqrt
import json

from ordnung import ARCHIVE, PAIR, OLD, LAYERS, ROOT, placements, prepare, mixed_order
from quellen.modell import POS, make
from zeugen import inequalities, objective
from quellen.brueche import I

if not __debug__:
    raise RuntimeError("Prüfung ohne -O starten.")

def interval(v, digits=12):
    scale=10**digits
    return [str(F(floor(v.l*scale),scale)),str(F(ceil(v.h*scale),scale))]

def intersection(a,b):
    low,high=max(a.l,b.l),min(a.h,b.h)
    return I(low,high) if low<=high else None

def square(v):
    return I(0 if v.l<=0<=v.h else min(v.l**2,v.h**2),v.mag()**2)

def sqrt_bounds(v):
    scale=10**15
    assert v.h>=0
    return I(F(isqrt(floor(max(0,v.l)*scale**2)),scale),F(isqrt(floor(v.h*scale**2))+1,scale))

def roots(p,y,k,cap):
    # D_b(t)=K x^2 - 2 B x + C, x=t-centre.
    centre=y[21].mid()
    K=sum(k.values())
    delta={i:y[i]-centre for i in p}
    B=sum((k[i]*delta[i] for i in p),I())
    C=19+sum((k[i]*square(delta[i]) for i in p),I())
    low=max(y[i].l for i in p)
    if low>cap:
        return []
    possible=I(low,cap)
    if K:
        disc=square(B)-K*C
        if disc.h<0:
            return []
        rad=sqrt_bounds(disc)
        trials=[centre+(B+sign*rad)/K for sign in (-1,1)]
    elif B.l*B.h>0:
        trials=[centre+C/(2*B)]
    else:
        trials=[possible]
    return [v for t in trials if (v:=intersection(t,possible)) is not None]

def tighten_density(y):
    # Every new free site lies after 21 and has only collar events in its old future.
    # Consequently all density equations at old positive free sites keep their columns.
    _,old_coeff=make(PAIR,ARCHIVE["Vergangenheit_22"],ARCHIVE["Zukunft_22"])
    old_coeff[22,21]+=100
    old_coeff[22,7]-=F(89,8)
    y=y.copy()
    for site in sorted(POS,key=lambda b:sum(j==b for i,j in OLD)):
        p={i for i,j in OLD if j==site}
        k={i:old_coeff.get((i,site),0) for i in p}
        trials=[v for t in roots(p,y,k,y[site].h) if (v:=intersection(t,y[site])) is not None]
        assert trials, site
        y[site]=I(min(t.l for t in trials),max(t.h for t in trials))
    return y

def candidate_branches(p,u,y,w,gate):
    incoming={i:LAYERS[min(4,sum((i,a) in OLD for a in p))] for i in p}
    outgoing={j:LAYERS[min(4,sum((a,j) in OLD for a in u))] for j in u}
    assert incoming[21]==1
    candidates=[]
    times=roots(p,y,incoming,y[gate].h)
    for t in times:
        centre=t.mid()
        S=sum(incoming.values())*(t-centre)+sum((k*(centre-y[i]) for i,k in incoming.items()),I())
        out=sum((k*w[j]*(y[j]-t) for j,k in outgoing.items()),I())
        if S.l*S.h>0:
            mass=intersection(out/S,I(0,1))
        else:
            mass=I(0,1) if intersection(S*I(0,1),out) is not None else None
        if mass is None or mass.h<=0 or mass.l>=1:
            continue
        candidates.append((t,mass,incoming[22]))
    return times,candidates

def forward_net(edge,y,w,node):
    return sum((edge.get((node,j),0)*w[j]*(y[j]-y[node]) for j in (7,8,9,10)),I())

def clock_witness(family, proof, y, gauge):
    choices=[proof[p][1] for p in family]
    if any(not proof[p][0] for p in family):
        return "Dichte_oder_Zeitordnung",None
    if any(not c for c in choices):
        return "freies_Gewicht",None
    base21,base22,S21,c22=gauge
    allowed=[]
    for b in product(*choices):
        f21=base21+sum((mass*(t-y[21]) for t,mass,_ in b),I())
        f22=base22+sum((kk*mass*(t-y[22]) for t,mass,kk in b),I())
        # w22=0. A single free positive old weight remains in both rows.
        w21=intersection(-f22/c22,I(0,1)) if c22.l*c22.h>0 else I(0,1)
        if w21 is None:
            allowed.append(("Uhr_22",None))
            continue
        balance=f21-w21*S21
        if balance.l>0 or balance.h<0:
            allowed.append(("Uhr_21",interval(balance)))
            continue
        allowed.append(("offen",None))
    tag=("offen" if any(k=="offen" for k,v in allowed) else
         "Uhr_21" if any(k=="Uhr_21" for k,v in allowed) else "Uhr_22")
    return tag,allowed

def geometry():
    grouped=defaultdict(list)
    catalog=[]
    for p,u,gate in placements():
        order,e,broken=prepare(p,u,1)
        added=sorted((a,b) for a,b in order-OLD if a<23 and b<23)
        assert added==[(21,j) for j in sorted(u)]
        assert all((a,c) in order and a!=c for a,b in order for k,c in order if b==k)
        catalog.append({"P":sorted(p),"Rand":gate,"alte_neue_Paare":added,"verlorene_Geraetelinks":broken})
        if not broken:
            grouped[gate].append(p)
    return grouped,catalog

def run(side,radius,grouped,duals,subdivision,used):
    ref=ARCHIVE["Randpraeparationen"][side]["Zwei_Links_Nennpunkt"]
    y=[I(*v) for v in ref['rohe_Uhren']]
    # Keep collar clocks in their archived N22 intervals; all old free clocks move independently.
    for i in range(23):
        if i in (0,1,2,3,7,8,9,10):
            y[i]=I(*PAIR[side]["clock_box"][i])
        else:
            y[i]+=I(-radius,radius)
    original_y=y
    y=tighten_density(y)
    w=[I(*v) for v in PAIR[side]['weight_box']]
    tau=[(t-y[3])/(y[7]-y[3]) for t in y]
    win=I(F(15,32),F(17,32))
    possible=[i for i,v in enumerate(tau) if intersection(v,win) is not None]
    incomparable=[i for i in possible if i!=21 and (21,i) not in OLD and (i,21) not in OLD]
    stats={}; details={}
    for gate,ps in sorted(grouped.items()):
        u=frozenset(range(gate,11))
        proof={p:candidate_branches(p,u,y,w,gate) for p in ps}
        for m in (1,2):
            order,edges,broken=prepare(ps[0],u,m)
            assert not broken
            S21=sum((coef*(y[21]-y[i]) for (i,j),coef in edges.items() if j==21),I())
            gauge=forward_net(edges,y,w,21),forward_net(edges,y,w,22),S21,edges[22,21]*(y[21]-y[22])
            cases=[];counts=Counter()
            for family in combinations_with_replacement(ps,m):
                ids=[ps.index(p) for p in family]
                status,proofrows=clock_witness(family,proof,y,gauge)
                additional=[]
                if status=="offen":
                    order,full_edges=mixed_order(family,u)
                    prefix=f"{side}_{radius}:{gate}_{m}:"+",".join(map(str,ids))
                    if prefix==subdivision["key"]:
                        i=subdivision["Uhr"]
                        n=subdivision["Teile"]
                        assert len(subdivision["Zeugen"])==n and n>=2
                        step=(original_y[i].h-original_y[i].l)/n
                        for j,witnesses in enumerate(subdivision["Zeugen"]):
                            yy=original_y.copy()
                            yy[i]=I(original_y[i].l+j*step,original_y[i].l+(j+1)*step)
                            yy=tighten_density(yy)
                            candidates=[candidate_branches(p,u,yy,w,gate)[1] for p in family]
                            for values,dual in zip(product(*candidates),witnesses,strict=True):
                                inequalities_data=inequalities(full_edges,yy,w,family,values)
                                gap=objective(*inequalities_data,dual)/sum(dual)
                                assert gap>0
                                additional.append({"Teil":j,"Uhr":i,"Intervall":interval(yy[i]),
                                                   "Untergrenze":interval(I(gap),20)[0]})
                        status="alle_Uhren_mit_Teilung"
                    else:
                        for j,values in enumerate(product(*(proof[p][1] for p in family))):
                            label=prefix+":"+str(j)
                            dual=duals[label]
                            used.add(label)
                            gap=objective(*inequalities(full_edges,y,w,family,values),dual)/sum(dual)
                            assert gap>0
                            additional.append({"Zeuge":label,"Untergrenze":interval(I(gap),20)[0]})
                        status="alle_Uhren"
                cases.append({"P_Indizes":ids,"Urteil":status,"Uhrzeugen":proofrows,"Zusatzzeugen":additional})
                counts[status]+=1
            key=f'{gate}_{m}'
            stats[key]=dict(sorted(counts.items()))
            details[key]={"alte_Vergangenheiten":[sorted(p) for p in ps],
                "Einzelwurzeln":[{"D_Uhren":[interval(v) for v in proof[p][0]],
                                   "nach_G":[{"t":interval(t),"w":interval(v),"k22":k} for t,v,k in proof[p][1]]} for p in ps],
                "Zeilen":cases}
    return {"Radius":str(radius),"moegliche_alte_Fensterorte":possible,"zu_21_unvergleichbar":incomparable,
            "Zaehler":stats,"Fallregister":details}

def main():
    grouped,catalog=geometry()
    duals=json.loads((ROOT/"Multiplikatoren.json").read_text())
    subdivision=json.loads((ROOT/"Teilung.json").read_text())
    used=set()
    result={"commit":"9fb42082c09855ce71bf9d0a426bc4258853f859","Ordnungen_einfreier_Ort":catalog,"Versuche":{}}
    for side in ("heavy","light"):
        for radius in (F(1,1024),F(1,64)):
            result["Versuche"][f"{side}_{radius}"]=run(side,radius,grouped,duals,subdivision,used)
    assert used==set(duals)
    for record in result["Versuche"].values():
        assert record["moegliche_alte_Fensterorte"]==[21,22] and not record["zu_21_unvergleichbar"]
        assert sum(sum(row.values()) for row in record["Zaehler"].values())==1888
        assert all("offen" not in row for row in record["Zaehler"].values())
    result.update(P3="HOLD",physische_Pilotradien_ausgefuehrt=0,physische_P3_Pruefpunkte_ausgefuehrt=0)
    print(json.dumps(result,separators=(',',':'),sort_keys=True))
if __name__=="__main__":
    main()
