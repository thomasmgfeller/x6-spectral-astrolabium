# SPDX-License-Identifier: Apache-2.0
"""Abgleich mit #549. Die Antwort des simultanen Zukunftsblocks ist nicht retardiert."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from feld import *
def station(n,W):
    sys.path.insert(0,str(V))
    from kopplung import Joint,RAD,I,inv,dec,op,defect,mv
    joint=Joint(f'V{n}-',W)
    u=json.loads((V/'daten'/f'V{n}-_{W}.json').read_text())['versuche']
    d=u['ohne_Leser'];x=list(map(Q,d['x']));y=list(map(Q,d['wege']))
    val=[x[j]for j in joint.q.idx]+[y[k]for k in I]+[Q(d['nu']),Q(d['werte']['z'])]
    from raum import checkidentity
    cert=joint.certify(val,G,Q(0),Q(0))
    cert["delta_h"]=checkidentity(joint,val,G,0,0)
    assert d==json.loads(raw(cert))
    f,H,_,_=joint.eq(val,G,0,0)
    pairs=((11,16),(12,13),(18,19))
    rows=((-8,0,0),(16,-8,0),(-9,16,-8))
    C={(i,j):c for i,j,c in joint.q.q.r}
    gaps=[]
    for (a,b),row in zip(pairs,rows):
        assert all(tuple(C.get((k,j),0) for j in (8,9,10))==row for k in (a,b))
        gaps.append(abs(x[a]-x[b])-2*RAD)
    assert all(r>d for r,d in zip(gaps,map(Q,('.73','.115','.021'))))
    assert all(x[n+j]>RAD for j in (8,9,10))
    assert all((a,j)not in joint.edgepaths for pair in pairs for a in pair for j in (8,9,10))
    idx=[joint.at[i]for i in [8,9,10,n+8,n+9,n+10,2*n,2*n+1,2*n+2]]
    A9=[[H[i][j]for j in idx]for i in idx]
    R=[[Q(x)for x in row]for row in inv([list(map(dec,row))for row in A9])]
    delta=defect(R,A9)+op(R)*10**6*(RAD+joint.q.e)
    assert delta<1 and op(R)<Q('.041')
    err=op(R)*delta/(1-delta);assert err<Q('1e-44')
    response=bound(-R[0][2],err)
    assert response.a>Q('.00236')*SCALE
    assert abs(R[0][2]-R[2][0])<=2*err
    return dict(n=n,W=W,abstaende=gaps,alte_Zeilen=rows,inv_Fehler=err,
                dt8_dLast10=response.fmt(),alter_Wechsel=Q(u['Leser_18']['werte']['z'])-Q(u['Leser_19']['werte']['z']))
def input_cell(n,prep,past_records,amount,drives):
    times,par,S=prep;times=times.copy()
    i=8+len(past_records)
    assert i in (8,9,10)
    for j,v in past_records.items():times[j]=getB(v['werte'][0])
    E=graph0(n)[2]
    cone=past(E,i)-{i}
    assert set(times)==cone
    p=[(times[a].fmt(),sum((a,b)in E for b in cone),a==i-1)for a in sorted(cone)]
    k,H,Ha,Hb=par
    u=Ha/H if i==8 else getB(past_records[i-1]['werte'][2])
    return dict(vorgaenger=p,letzte_zeit=times[i-1].fmt(),rand=u.fmt(),k=k.fmt(),H=H.fmt(),S=S.fmt(),
                fluss=G*amount,endlast=Hb.fmt()if i==10 else Box(0).fmt(),antrieb=drives[i-8])
def earlier(n,prog,tmp):
    import subprocess
    N,H,E,Z=graph0(n)
    cone=past(E,16)
    order=process(cone,restrict(H,cone),Z&cone,r=prog[0],leak=prog[1])[2]
    local=pred(cone,restrict(H,cone))
    obj=dict(folge=[(j,j in Z,local[j],j==2)for j in order],programm=prog)
    packet=subprocess.check_output([sys.executable,'-I','-B','-S','vorlauf.py'],cwd=tmp,input=raw(obj))
    R=prefix(n,*prog)
    assert raw(R)==packet
    # Neustart aus der unveränderlichen serialisierten Ausgabe.
    rec={int(i):Ort(a,tuple(Paket(art,Q(q),Q(m),None if r is None else Q(r),Q(se)) for art,q,m,r,se in aus),tuple(an))
         for i,(a,aus,an) in json.loads(packet).items()}
    assert R==rec
    return dict(eingabe=obj,ausgabe=rec,sha256=seal(rec))
def restart(n,pre,reverse=False):
    N,H,E,Z=graph0(n);R=pre['ausgabe'].copy()
    ps=pred(N,H)
    while len(R)<len(N):
        ready=[i for i in N-R.keys()if set(ps[i])<=R.keys()]
        j=(max if reverse else min)(ready)
        R[j]=step(j,Z,ps,{i:R[i]for i in ps[j]})[0]
    assert R==process(N,H,Z,r=pre['eingabe']['programm'][0],leak=pre['eingabe']['programm'][1])[0]
    return R

def overlay(n,W,cases,early):
    """Nur die Farbe auf die Stromlösung ohne Leser legen. Kein Eingriff ins frühere Feld."""
    sys.path.insert(0,str(V))
    from kopplung import P,RAD,I
    d=json.loads((V/'daten'/f'V{n}-_{W}.json').read_text())['versuche']['ohne_Leser']
    y=list(map(Q,d['wege']))
    N,H,E,Z=graph0(n)
    assert set([6,7])<=set(I) and all(e in H for p in P for e in p)
    assert all((2,15) in P[k] and (15,16) in P[k] and (1,2) in P[k] and P[k][-3:]==((7,8),(8,9),(9,10))for k in [6,7])
    assert P[6][4:6]==((16,18),(18,7))and P[7][4:6]==((16,19),(19,7))
    assert all((19,21)not in p for p in P)
    assert all((16,18)not in p and (16,19)not in p for j,p in enumerate(P)if j not in (6,7))
    assert all(y[k]-RAD>A+Q('.02354') for k in (6,7))
    # Die originale Mischung ist geringfügig asymmetrisch.
    assert Q(d['werte']['z'])-RAD>Q(1,2)
    ans={}
    for key,pr in early.items():
        r,b=pr['eingabe']['programm'];R=cases[n,key]
        R0,used,_=process(N,H,Z,r=r,leak=b);assert R==R0
        coloured={(i,j2):R[i].aus[j].marke for (i,j),j2 in used.items()}
        assert len(coloured)==len(used)
        if b:
            assert coloured[19,21]==A*b*(1-r)
            # Selbst bei verschwindender Marke bräuchte der Seitenträger Strom.
            assert R[21].aus[0].menge==M*b/2
            continue
        legs=[R[16].aus[j].marke for j in (0,1)]
        z=[Q(0)]*13;z[6:8]=legs
        assert all(z[j]<=y[j]-(RAD if j in I else 0) for j in range(13))
        for e in H:
            expected=sum(z[k]for k,p in enumerate(P)if e in p[2:])
            assert expected==coloured.get(e,0)
        for j in N:
            div=sum(h for (a,c),h in coloured.items()if a==j)-sum(h for (a,c),h in coloured.items()if c==j)
            assert div==A*((j==2)-(j==10))
        # Grösste mögliche passive Markierung mit diesem Anteil.
        cap=[min((y[k]+s*RAD)/p for k,p in [(6,r),(7,1-r)]if p)for s in (-1,1)]
        ans[str(r)]=dict(reserve=[y[k]-RAD-z[k]for k in (6,7)],kapazitaet=cap)
    assert len(ans)==5
    return dict(y6=y[6],y7=y[7],radius=RAD,alte_Farbe=Q(d['werte']['z']),faelle=ans)
