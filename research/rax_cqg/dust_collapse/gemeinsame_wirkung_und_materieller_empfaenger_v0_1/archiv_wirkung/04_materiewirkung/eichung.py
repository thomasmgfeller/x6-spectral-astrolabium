"""Forecast the held-back source sign using only the reference at c."""
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse,json
from eingaben import vorbereiten
from geburt import vorwaerts

ROOT=Path(__file__).resolve().parent
PLAN=json.loads((ROOT/"Eichplan.json").read_bytes())
JC=F(1,4096); JP=F(1,32768)

def zeile(reihe,w,t,frei,r):
    g=[F(0)]*len(reihe);g[r]=F(1)
    for j in reversed(reihe):
        if j not in frei:
            g[j]=0
            continue
        g[j]/=t+sum(w[j].values())
        for i,k in w[j].items():
            g[i]+=k*g[j]
    for i in frei:
        assert vorwaerts(reihe,w,t,frei,i)[r]==g[i]
    return g

def lauf(model,daten):
    gruppen={}
    namen={}
    for name,extra,y,weights,span,order,b,c,r in daten:
        namen.setdefault(name,{})[extra]=(order,y,c,r)
    for name,beide in namen.items():
        rel,y,c,r=beide[11]
        rel2=beide[13][0];s=r+1
        beide_rel=rel|{(i,s) for i,j in rel2 if j==r}
        assert (r,s) not in beide_rel and (s,r) not in beide_rel
        from seitentest import density,structure
        from brueche import I
        k=structure(beide_rel,s+1)
        yy=y+[y[r]]
        yy[c-1]=yy[c-1]+(yy[7]-yy[3])*I(-F(1,16384),F(1,16384))
        for nr,single,ort in ((r,rel,r),(s,rel2,r)):
            alt=structure(single,r+1)
            assert all(k[i,nr if j==ort else j]==v for (i,j),v in alt.items())
            assert density(nr,k,yy).l>0
        group=f"N{s+1}"
        if group in gruppen:
            assert gruppen[group]["ordnung"]==sorted(beide_rel)
            gruppen[group]["praeparationen"].append(name)
            continue
        n=s+1
        past=[{i for i,j in beide_rel if j==z} for z in range(n)]
        folge=sorted(range(n),key=lambda j:(len(past[j]),j))
        frei={i for i in folge if past[i]}
        B=model.bd_matrix(model.g.encode(beide_rel,n),n)
        w=[{i:int(B[j,i]) for i in past[j] if B[j,i]} for j in range(n)]
        cases={}
        for t in map(F,PLAN["parameter"]):
            g=zeile(folge,w,t,frei,r);h=zeile(folge,w,t,frei,s)
            x=vorwaerts(folge,w,t,frei,c)
            m11=JC*x[r];m13=JC*x[s]
            Z=m11/m13
            t_hat=(32-7*Z)/(Z-1)
            kontrast=24*m11-49*m13
            vorzeichen=int(kontrast>0)-int(kontrast<0)
            assert t_hat==t and Z==(t+32)/(t+7)
            assert kontrast==25*JC*(17-t)/((t+20)*(t+7)*(t+32))
            vorhersage=(-109-116*Z)/(49-24*Z)
            test=vorwaerts(folge,w,t,frei,21)
            assert test[r]/x[r]==test[s]/x[s]==vorhersage
            assert vorzeichen==int(test[r]>0)-int(test[r]<0)
            pruef={}
            for fehler in PLAN["fehler"]:
                eps=F(fehler["quelle_je_ort"]);e=F(fehler["ablesung"])
                ec=73*e+eps*sum(abs(24*a-49*b) for a,b in zip(g,h))
                ep=e+eps*sum(map(abs,g))
                er=e+eps*sum(map(abs,h))
                amp=JP*test[r]
                kal_ok=abs(kontrast)>ec and m13>er
                test_ok=abs(amp)>ep
                pruef[fehler["name"]]=dict(Fehler_Differenz=str(ec),Fehler_Ref13=str(er),
                     Kalibrier_Vorzeichen_garantiert=kal_ok,Fehler_Probe11=str(ep),
                     Probe_garantiert=test_ok,beides_garantiert=kal_ok and test_ok)
            cases[str(t)]=dict(Ref11_halbdifferenz=str(m11),Ref13_halbdifferenz=str(m13),
                 Z=str(Z),t_aus_c=str(t_hat),vorhergesagter_Quotient=str(vorhersage),
                 Probe21_am_11_halbdifferenz=str(JP*test[r]),vorzeichen=vorzeichen,fehlerpruefung=pruef)
        gruppen[group]=dict(ordnung=sorted(beide_rel),praeparationen=[name],ergebnisse=cases)
    return gruppen

if __name__=="__main__":
    assert __debug__
    pa=argparse.ArgumentParser();pa.add_argument("--ausgabe",type=Path,required=True)
    args=pa.parse_args()
    with TemporaryDirectory() as tmp:
        m,d=vorbereiten(Path(tmp),False)
        out=lauf(m,d)
    args.ausgabe.write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
