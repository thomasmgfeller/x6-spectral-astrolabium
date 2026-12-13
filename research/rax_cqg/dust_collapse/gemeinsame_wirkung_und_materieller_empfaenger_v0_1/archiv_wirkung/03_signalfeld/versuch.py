from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json, random, subprocess, sys
from intervall import box,GRID
from feld import operator,antwort,vorwaerts
from sender import puls,nominal
from lesen import lesen,SCHWELLE

ROOT=Path(__file__).resolve().parent
PLAN=json.loads((ROOT/"Pruefplan.json").read_bytes())
NAMEN=["früher","mittlere Einstellung","später"]

def speichern(p,datum):
    p.write_text(json.dumps(datum,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")

def eingaben(mit_vorlauf=True):
    zipdatei=ROOT/"quellen/CST_DUST_Pulsversuch_Pruefpaket.zip"
    assert sha256(zipdatei.read_bytes()).hexdigest()==PLAN["ausgang_zip_sha256"]
    with TemporaryDirectory() as tmp:
        p=Path(tmp)
        with ZipFile(zipdatei) as z:
            z.extractall(p)
        if mit_vorlauf:
            subprocess.run([sys.executable,"-B","wiederholen.py"],cwd=p,check=True,stdout=sys.stderr)
        register=json.loads((p/"Anschluss-Ergebnisse.json").read_bytes())
        with ZipFile(p/"quellen/CST_DUST_Uhrenversuch_Pruefpaket.zip") as z:
            z.extractall(p/"uhr")
        seit=p/"seite"
        with ZipFile(p/"uhr/basis/CST_DUST_Seitensignal_an_Ereignis_21_Pruefpaket.zip") as z:
            z.extractall(seit)
        sys.path.insert(0,str(seit))
        try:
            from basislauf import sources
            basis=sources()
        finally:
            sys.path.pop(0)
        daten=json.loads((seit/"Ergebnisse.json").read_bytes())["Faelle"]
        plan=json.loads((seit/"Messorte.json").read_bytes())
        for name,h in sorted(basis.items()):
            b=len(h["y"]);c=b+1;r=c+1
            alt=set(map(tuple,h["order"]))|{(i,b) for i in plan["P"]}
            alt|={(b if i==23 else i,c) for i in plan["Q"]}
            pos=box(*daten[name]["Modelluhr_21_und_Seite"])
            graphen={}
            for extra in PLAN["anschluesse"]:
                row,=[v for v in register[name]["kandidaten"] if v["zusaetzliche_vorgaenger"]==[extra]]
                assert row["status"]=="PASS" and F(row["D_r"][0])>0
                vorg={i for i,j in alt if j==c}|{c,extra}
                relation=alt|{(i,r) for i in vorg}
                graphen[extra]=(relation,c,r)
            yield name,pos,graphen

def graphpruefung(relation,c,r,extra,regel):
    n=r+1
    folge,zeilen=operator(relation,n,regel)
    g=antwort(folge,zeilen,r)
    links=operator(relation,n,"linkmittel")[1][r]
    assert set(links)=={c,extra}
    zwischen={i for a,i in relation if a==21 and (i,r) in relation}
    assert zwischen=={c}
    assert len(operator(relation,n,"linkmittel")[1][c])==5
    # Disable the field coupling at just one edge without changing the poset.
    stumm=[row.copy() for row in zeilen]
    del stumm[r][c]
    g_off=antwort(folge,stumm,r)
    assert g_off[c]==0
    perm=list(range(n));random.Random(PLAN["seed"]+extra+n).shuffle(perm)
    rel={(perm[i],perm[j]) for i,j in relation}
    f,z=operator(rel,n,regel)
    neu=antwort(f,z,perm[r])
    assert all(neu[perm[i]]==g[i] for i in range(n))
    gain=g[c];L=sum(map(abs,g))
    assert gain==(F(1,2) if regel=="linkmittel" else 1)
    extrem=[F((v>0)-(v<0)) for v in g]
    assert vorwaerts(folge,zeilen,extrem)[r]==L
    return folge,zeilen,g,gain,L

def pruefung(ziel):
    assert __debug__ and F(PLAN["schwelle_phi"])==SCHWELLE
    fein=F(PLAN["auslesefehler_inkl_raster"]);raster=F(PLAN["raster"]);lim=F(PLAN["stoergrenze"])
    epsilons=list(map(F,PLAN["hintergrund_je_ereignis"]))
    register={"sender":[],"ordnungen":[],"faelle":[],"kollisionen":[]}
    blinde=[]
    for name,u,graphen in eingaben():
        quellen={}
        for m in PLAN["uhrtraegheiten"]:
            tri=[]
            for delta,klasse in zip(map(F,PLAN["versatz"]),NAMEN):
                paket,q,D,grenzen=puls(u,delta,m,PLAN)
                S,diff,drift=nominal(float(F(u.lo+u.hi,2*GRID)),float(delta),m)
                assert paket.contains(box(F(S))) and q.contains(box(F(S)))
                assert (D+box("-1e-14","1e-14")).contains(box(F(diff)))
                status="PASS" if grenzen["gesamt_gegen_freie_uhren"]<lim else (
                    "FAIL" if F(D.distance(),GRID)>=lim else "OFFEN")
                register["sender"].append(dict(praeparation=name,m=m,klasse=klasse,delta=str(delta),
                    paket=paket.record(),q_am_schalter=q.record(),d_ende=D.record(),stoertest=status,
                    grenzen={k:str(v) for k,v in grenzen.items()},energiebilanz_rest=drift))
                tri.append((F(paket.lo,GRID),F(paket.hi,GRID),F(S),klasse))
            quellen[m]=tri
        for extra,(relation,c,r) in graphen.items():
            for regel in PLAN["signalregeln"]:
                folge,zeilen,g,gain,L=graphpruefung(relation,c,r,extra,regel)
                register["ordnungen"].append(dict(praeparation=name,extra=extra,regel=regel,N=r+1,
                    empfaenger=r,sender=c,antwort=list(map(str,g)),gain=str(gain),hintergrundfaktor=str(L),
                    summenverstärkung_scharf=True,stumm_gain="0"))
                for m,tri in quellen.items():
                    for lo,hi,S,klasse in tri:
                        quell=[F(0)]*(r+1);quell[c]=S
                        x=vorwaerts(folge,zeilen,quell)[r]
                        assert x==gain*S
                        digital=raster*round(x/raster)
                        blinde.append((str(digital),klasse,name,extra,regel,m))
                        # Worst guaranteed independent additive source error for this threshold.
                        if klasse=="früher":
                            reserve=gain*lo-SCHWELLE-fein
                        elif klasse=="später":
                            reserve=-SCHWELLE-gain*hi-fein
                        else:
                            reserve=SCHWELLE-max(abs(gain*lo),abs(gain*hi))-fein
                        for eps in epsilons:
                            band=[gain*lo-L*eps-fein,gain*hi+L*eps+fein]
                            ok=all(lesen(str(x))==klasse for x in band)
                            assert ok==(reserve>L*eps)
                            register["faelle"].append(dict(praeparation=name,extra=extra,regel=regel,m=m,klasse=klasse,
                                hintergrund=str(eps),intervall=list(map(str,band)),robust=ok,
                                garantierte_offene_fehlergrenze=str(reserve/L)))
                    for eps in epsilons:
                        # A common *pre-ADC* lattice value, attainable using upstream
                        # source disturbances alone. The detector error may equal zero.
                        for j in (0,2):
                            low=max(gain*tri[i][1] for i in (1,j))-L*eps
                            high=min(gain*tri[i][0] for i in (1,j))+L*eps
                            lattice=-((-low)//raster)*raster
                            if lattice<=high:
                                for i in (1,j):
                                    S=tri[i][2]
                                    eta=[((v>0)-(v<0))*(lattice-gain*S)/L for v in g]
                                    assert max(map(abs,eta))<=eps
                                    eta[c]+=S
                                    assert vorwaerts(folge,zeilen,eta)[r]==lattice
                                register["kollisionen"].append(dict(praeparation=name,extra=extra,regel=regel,m=m,
                                    klasse=tri[j][3],hintergrund=str(eps),gemeinsame_meldung=str(lattice)))
    random.Random(PLAN["seed"]).shuffle(blinde)
    eingang=[x[0] for x in blinde]
    with TemporaryDirectory() as tmp:
        def ablesen(werte):
            return json.loads(subprocess.check_output([sys.executable,"-I",str(ROOT/"lesen.py")],
                              cwd=tmp,input=json.dumps(werte).encode()))
        labels=ablesen(eingang)
        stumm=ablesen(["0"]*len(eingang))
    assert len(labels)==len(blinde)==240
    register["blind"]=[dict(soll=x[1],ist=z,stumm=k,praeparation=x[2],extra=x[3],regel=x[4],m=x[5])
                        for x,z,k in zip(blinde,labels,stumm,strict=True)]
    register["p3"]={"status":"HOLD","physische_pilotradien":"8 NOT_RUN","pruefpunkte":"60 NOT_RUN"}
    speichern(ziel/"Blinddaten.json",eingang)
    speichern(ziel/"Ergebnisse.json",register)

if __name__=="__main__":
    pruefung(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT)
