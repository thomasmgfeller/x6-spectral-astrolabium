"""Stationarity at a single causal birth with the previous field held fixed."""
from fractions import Fraction as F
import json
import random
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
from eingaben import vorbereiten

ROOT=Path(__file__).resolve().parent
PLAN=json.loads((ROOT/"Wachstumsplan.json").read_bytes())

def vorwaerts(reihenfolge,zeilen,t,frei,quelle):
    phi=[F(0)]*len(reihenfolge)
    for j in reihenfolge:
        if j in frei:
            row=zeilen[j]
            phi[j]=(int(j==quelle)+sum(k*phi[i] for i,k in row.items()))/(t+sum(row.values()))
    return phi

def pruefen(model,order,extra,c,r,b):
    n=r+1
    B=model.bd_matrix(model.g.encode(order,n),n)
    zeilen=[{i:int(B[j,i]) for i,k in order if k==j and B[j,i]} for j in range(n)]
    summe=[sum(row.values()) for row in zeilen]
    past=[{i for i,k in order if k==j} for j in range(n)]
    seq=sorted(range(n),key=lambda j:(len(past[j]),j))
    # Another topological ordering, obtained by choosing among currently available births.
    rest=set(seq);seq2=[];rng=random.Random(4102+n+extra)
    while rest:
        ready=sorted(j for j in rest if not rest.intersection(past[j]))
        j=ready[rng.randrange(len(ready))]
        seq2.append(j);rest.remove(j)
    assert seq!=seq2
    # Control for arbitrary fields: individual increments telescope to the full action.
    feld=[F(((j*11+5)%13)-6,3) for j in range(n)]
    tprobe=F(1,2)
    for reihe in (seq,seq2):
        schritte=[]
        for j in reihe:
            def neu(wert):
                return (sum(k*(wert-feld[i])**2 for i,k in zeilen[j].items())+tprobe*wert**2)/2
            h=F(1,131072)
            s=(neu(feld[j]+h)-neu(feld[j]-h))/(2*h)
            assert s==(summe[j]+tprobe)*feld[j]-sum(k*feld[i] for i,k in zeilen[j].items())
            schritte.append(neu(feld[j]))
        assert sum(schritte)==-2*model.scalar_action(B,feld,[1]*n,tprobe/2)
    L=-2*model.scalar_hessian(B,[1]*n)
    collar={0,1,2,3,7,8,9,10}|({b-1} if b>23 else set())
    profile={}
    for rand,frei in (("minimaler_rand",set(i for i in seq if past[i])),
                      ("archivkragen",set(seq)-collar)):
        assert {21,c,r,extra}<=frei
        mutest={}
        ausnahmen={str(t):[i for i in sorted(frei) if summe[i]+t==0]
                   for t in sorted({-summe[i] for i in frei if summe[i]<=0})}
        for t in map(F,PLAN["parameter"]):
            nullen=[i for i in sorted(frei) if t+summe[i]==0]
            if nullen:
                mutest[str(t)]=dict(status="VORWAERTSSYSTEM_SINGULAER",orte=nullen)
                continue
            referenz=vorwaerts(seq,zeilen,t,frei,c)
            probe=vorwaerts(seq,zeilen,t,frei,21)
            assert referenz==vorwaerts(seq2,zeilen,t,frei,c)
            assert probe==vorwaerts(seq2,zeilen,t,frei,21)
            for i in range(n):
                if i!=c and (c,i) not in order: assert referenz[i]==0
                if i!=21 and (21,i) not in order: assert probe[i]==0
            assert referenz[r]==1/((t+summe[c])*(t+summe[r]))
            ratio=probe[r]/referenz[r]
            assert ratio==(1-9*(t+summe[c]))/(t+summe[21])
            rest={str(j):sum(F(L[j,i])*referenz[i] for i in range(n))+t*referenz[j]-int(j==c)
                  for j in (21,extra)}
            assert rest[str(extra)]==-referenz[r] and rest[str(21)]==9*referenz[r]-referenz[c]
            mutest[str(t)]=dict(status="REGULAER",G_c=str(referenz[r]),G_21=str(probe[r]),
                                normalisiert=str(ratio),zeichen=int(ratio>0)-int(ratio<0),
                                globale_restzeilen_bei_Quelle_c={k:str(v) for k,v in rest.items()})
        profile[rand]=dict(singulaere_t=ausnahmen,parameter=mutest)
    return dict(Geburtssummen={"21":summe[21],"c":summe[c],"r":summe[r]},
                formale_quotientennullstelle=str(F(1,9)-summe[c]),formale_nennernullstelle=str(-summe[21]),
                randprofile=profile,reihenfolgen=[seq,seq2])

def rechnen():
    with TemporaryDirectory() as tmp:
        model,daten=vorbereiten(Path(tmp),False)
        result={}
        for name,extra,_,_,_,order,b,c,r in daten:
            key=f"N{r+1}_Zusatz{extra}"
            if key not in result:result[key]=pruefen(model,order,extra,c,r,b)
        return result

if __name__=="__main__":
    assert __debug__
    pa=argparse.ArgumentParser()
    pa.add_argument("--ausgabe",type=Path,required=True)
    args=pa.parse_args()
    args.ausgabe.write_text(json.dumps(rechnen(),indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
