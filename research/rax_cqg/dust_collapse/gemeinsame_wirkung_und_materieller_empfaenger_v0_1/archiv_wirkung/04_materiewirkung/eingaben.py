"""Load the two frozen archives and rebuild the actual finite orders."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile


ROOT=Path(__file__).resolve().parent
PLAN=json.loads((ROOT/"Pruefplan.json").read_bytes())

def entpacken(archiv,ziel):
    with ZipFile(archiv) as z:
        z.extractall(ziel)

def vorbereiten(tmp,vorlauf):
    for name,h in PLAN["quellen"].items():
        assert sha256((ROOT/"quellen"/name).read_bytes()).hexdigest()==h
    entpacken(ROOT/"quellen/CST_DUST_Gemeinsamer_Skalarwirkungsansatz_v0_1_Pruefpaket.zip",tmp)
    kg=tmp/"minimal_scalar_action_v0_1"
    entpacken(ROOT/"quellen/CST_DUST_Signalfeld_Pruefpaket.zip",tmp/"signal")
    sig=tmp/"signal"
    if vorlauf:
        for ort,script in ((kg,"verify.py"),(sig,"wiederholen.py")):
            subprocess.run([sys.executable,"-B",script],cwd=ort,check=True,stdout=sys.stderr)
    entpacken(sig/"quellen/CST_DUST_Pulsversuch_Pruefpaket.zip",tmp/"puls")
    puls=tmp/"puls"
    entpacken(puls/"quellen/CST_DUST_Uhrenversuch_Pruefpaket.zip",tmp/"uhr")
    entpacken(tmp/"uhr/basis/CST_DUST_Seitensignal_an_Ereignis_21_Pruefpaket.zip",tmp/"seite")
    seite=tmp/"seite"
    sys.path[:0]=[str(kg),str(seite)]
    import model
    from basislauf import sources
    from brueche import I
    anschluss=json.loads((puls/"Anschluss-Ergebnisse.json").read_bytes())
    sondentest=json.loads((sig/"Sonden-Ergebnisse.json").read_bytes())
    messorte=json.loads((seite/"Messorte.json").read_bytes())
    kgvertrag=json.loads((kg/"action_contract.json").read_bytes())
    assert kgvertrag["parameters"]["direct_dust_scalar_coupling"]==0
    daten=[]
    for name, fall in sorted(sources().items()):
        y=[I(*v) for v in fall["y"]]
        b=len(y); c=b+1; r=c+1
        wc=[I(*v) for v in fall["w"]]+[I(0)]*3
        span=y[7]-y[3]
        from fractions import Fraction as F
        y+= [y[21],y[7],y[7]+span*F(1,16)]
        base=set(map(tuple,fall["order"]))
        base|={(i,b) for i in messorte["P"]}
        base|={(b if i==23 else i,c) for i in messorte["Q"]}
        for extra in (11,13):
            cert,=[v for v in anschluss[name]["kandidaten"] if v["zusaetzliche_vorgaenger"]==[extra]]
            assert cert["status"]=="PASS" and F(cert["D_r"][0])>0
            past={i for i,j in base if j==c}|{c,extra}
            order=base|{(i,r) for i in past}
            assert {j for i,j in order if i==c}=={r}
            assert not any(i==r for i,j in order)
            sign=[(x["regel"],x["faktor_21"],x["faktor_c"]) for x in sondentest["faelle"]
                         if x["praeparation"]==name and x["extra"]==extra and x["polaritaet"]==1]
            assert dict((s,F(n)/F(d)) for s,n,d in sign)=={"linkmittel":F(1,5),"vier_schichten":F(-8)}
            daten.append((name,extra,y,wc,span,order,b,c,r))
    assert len(daten)==20
    return model,daten
