from fractions import Fraction as F
from itertools import product
import json,random,subprocess,sys
from pathlib import Path
from tempfile import TemporaryDirectory
from feld import operator,vorwaerts
from sonde_lesen import lesen
from versuch import ROOT,PLAN,eingaben,speichern

def pruefen(ziel):
    eps=F(PLAN["hintergrund_je_ereignis"][1]);lesef=F(PLAN["auslesefehler_inkl_raster"])
    runde=F(PLAN["raster"])
    response=json.loads((ziel/"Ergebnisse.json").read_bytes())["ordnungen"]
    werte=[];result=[]
    for name,_,graphen in eingaben(mit_vorlauf=False):
        for extra,(relation,c,r) in graphen.items():
            for regel in PLAN["signalregeln"]:
                f,w=operator(relation,r+1,regel)
                row,=[v for v in response if (v["praeparation"],v["extra"],v["regel"])==(name,extra,regel)]
                gf=list(map(F,row["antwort"]))
                E=sum(map(abs,gf))*eps+lesef
                v=[]
                for ort,amplitude in ((c,F(1,4096)),(21,F(1,32768))):
                    for pol in (1,-1):
                        src=[F(0)]*(r+1);src[ort]=pol*amplitude
                        val=vorwaerts(f,w,src)[r]
                        assert val==gf[ort]*pol*amplitude
                        v.append(val)
                zielklasse=lesen(v)
                kontraste=[v[0]-v[1],v[2]-v[3]]
                for pol in (1,-1):
                    digital=[str(runde*round(pol*x/runde)) for x in v]
                    ecken=[lesen([pol*x+sign*E for x,sign in zip(v,signs)]) for signs in product((1,-1),repeat=4)]
                    ok=all(k==zielklasse for k in ecken) and all(abs(x)>2*E for x in kontraste)
                    werte.append((digital,zielklasse))
                    result.append(dict(praeparation=name,extra=extra,regel=regel,polaritaet=pol,
                                       faktor_c=str(gf[c]),faktor_21=str(gf[21]),soll=zielklasse,
                                       robust=ok,abstand_ref=str(abs(kontraste[0])-2*E),
                                       abstand_probe=str(abs(kontraste[1])-2*E)))
    perm=list(range(len(werte)));random.Random(871451).shuffle(perm)
    pakete=[werte[i][0] for i in perm]
    with TemporaryDirectory() as tmp:
        def lesen_blind(werte):
            return json.loads(subprocess.check_output([sys.executable,"-I",str(ROOT/"sonde_lesen.py")],
                   cwd=tmp,input=json.dumps(werte).encode()))
        labels=lesen_blind(pakete)
        assert labels==[werte[i][1] for i in perm]
        assert set(lesen_blind([v[:2]+["0","0"] for v in pakete]))=={"offen"}
    speichern(ziel/"Sonden-Blinddaten.json",pakete)
    speichern(ziel/"Sonden-Ergebnisse.json",dict(faelle=result,permutation=perm,blindantworten=labels,
                 blind_richtig=len(labels),robust=sum(row["robust"] for row in result),
                 anregung_21_aus_ohne_hintergrund="offen"))

if __name__=="__main__":
    pruefen(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT)
