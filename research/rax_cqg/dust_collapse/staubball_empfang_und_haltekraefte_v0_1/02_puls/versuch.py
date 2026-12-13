"""Receiver experiment and audit. Run into a specified output directory."""
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import random
from math import pi
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from intervall import GRID, box
from dynamik import rechnen
from gegenrechnung import rechnen as drei_uhren
from lesen import lesen,SCHWELLE

ROOT=Path(__file__).resolve().parent
PLAN=json.loads((ROOT/"Pruefplan.json").read_bytes())

def schreiben(p, daten):
    p.write_text(json.dumps(daten,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

def quellen():
    archiv=ROOT/"quellen/CST_DUST_Uhrenversuch_Pruefpaket.zip"
    assert sha256(archiv.read_bytes()).hexdigest()==PLAN["quelle_sha256"]
    with TemporaryDirectory() as temp:
        p=Path(temp)
        with ZipFile(archiv) as z:
            z.extractall(p)
        subprocess.run([sys.executable,"-B","wiederholen.py"],cwd=p,check=True,stdout=sys.stderr)
        with ZipFile(p/"basis/CST_DUST_Seitensignal_an_Ereignis_21_Pruefpaket.zip") as z:
            d=p/"seite";z.extractall(d)
        daten=json.loads((d/"Ergebnisse.json").read_bytes())["Faelle"]
        # Actual base relations and the two appended events from the pinned source.
        sys.path.insert(0,str(d))
        try:
            from basislauf import sources
            from brueche import I as Quellintervall
            base=sources()
        finally:
            sys.path.pop(0)
        anschluss=json.loads((d/"Messorte.json").read_bytes())
        for name, fall in daten.items():
            raw=[Quellintervall(*v) for v in base[name]["y"]]
            u=(raw[21]-raw[3])/(raw[7]-raw[3])
            a,bound=map(F,fall["Modelluhr_21_und_Seite"])
            assert a<=u.l<=u.h<=bound
            b,c=fall["Seitenort"],fall["Empfangsort"]
            original=set(map(tuple,base[name]["order"]))
            relation=original|{(i,b) for i in anschluss["P"]}
            relation|={(b if i==23 else i,c) for i in anschluss["Q"]}
            assert len(relation)==fall["Ordnungspaare"]
            assert {(i,j) for i,j in relation if i==b}=={(b,c)}
            assert (21,c) in relation
            assert not any(i==c for i,j in relation)
            for vorg in (21,b):
                assert not any(i==vorg and (j,c) in relation for i,j in relation)
        return daten

def garantiert(q,eps,klasse):
    band=q+box(-eps,eps)
    return all(lesen(str(F(x,GRID)))==klasse for x in (band.lo,band.hi))

def versuch(ziel):
    assert __debug__, "Ohne -O starten"
    assert F(PLAN["schwelle_roh_q"])==SCHWELLE
    klein=F(PLAN["fehler_q_inkl_digitalisierung"])
    grob=F(PLAN["grober_fehler_q"])
    stoergrenze=F(PLAN["maximale_stoerung_relativ"])
    raster=F(PLAN["adc_raster"])
    stufen=list(map(F,PLAN["stufen"]))
    daten=quellen()
    assert len(daten)==10
    namen=["relativ_gegen_ohne_Puls","relativ_gegen_Anfang","Einzeluhr_b","Einzeluhr_21","Einzeluhr_c"]
    alle={}
    for modus,m,ein in [("haupt",PLAN["haupt_traegheit"],True),("leicht",PLAN["kontroll_traegheit"],True),
                       ("puls_aus",PLAN["haupt_traegheit"],False)]:
        zeilen=[]
        pakete=[]
        grade=[]
        kandidaten=[]
        spaet=[]
        for name,fall in sorted(daten.items()):
            x=box(*fall["Modelluhr_21_und_Seite"])
            mitte=F(x.lo+x.hi,2*GRID)
            gruppe=[]
            for delta,klasse in zip(stufen,["früher","mittlere Einstellung","später"],strict=True):
                result=rechnen(x,delta,PLAN,m,ein)
                direkt,rest=drei_uhren(float(mitte),float(delta),m,ein,float(F(PLAN["letzte_auslese"])))
                qwerte=[]
                for zustand,key in zip(direkt,["q_start","q_ende"]):
                    q=F(float(zustand[3]))
                    assert result[key].contains(box(q))
                    qdigital=raster*round(q/raster)
                    assert abs(qdigital-q)<=raster/2<=klein
                    qwerte.append(str(qdigital))
                d_ist=F(float(direkt[-1][1]-direkt[-1][0]))-delta
                # Float differences of two clocks near 1/2 lose a few ulps.
                assert (result["d_ende"]+box("-1e-14","1e-14")).contains(box(d_ist))
                grenzwerte={n:str(F(v,GRID)) for n,v in zip(namen,result["maxima"],strict=True)}
                stoer=F(result["maxima"][0],GRID)
                if stoer<stoergrenze:
                    status="PASS"
                elif F(result["d_ende"].distance(),GRID)>=stoergrenze:
                    status="FAIL"
                else:
                    status="OFFEN"
                zeilen.append(dict(fall=name,delta=str(delta),klasse=klasse,anzeige_fenster=result["q_fenster"].record(),
                                   anzeige_start=result["q_start"].record(),anzeige_ende=result["q_ende"].record(),
                                   versatzstoerung_ende=result["d_ende"].record(),stoergrenzen=grenzwerte,
                                   kleinster_positiver_arm=str(F(result["arme"].lo,GRID)),
                                   fein_eindeutig=garantiert(result["q_fenster"],klein,klasse),stoertest=status,
                                   direkte_rohwerte=qwerte,max_energiedrift=float(rest)))
                # The free oscillator reverses the sign of q after half a period.
                if modus=="haupt":
                    spaete_bahn,_=drei_uhren(float(mitte),float(delta),m,ein,1+pi)
                    spaet_q=F(float(spaete_bahn[-1][3]))
                    assert abs(float(spaet_q)+direkt[0][3])<1.e-13
                    gegen={"früher":"später","später":"früher","mittlere Einstellung":"mittlere Einstellung"}[klasse]
                    assert garantiert(-result["q_start"],klein,gegen)
                    spaet.append(dict(fall=name,delta=str(delta),ausgelesen=lesen(str(raster*round(spaet_q/raster)))))
                    assert spaet[-1]["ausgelesen"]==gegen
                gruppe.append(result["q_start"])
                pakete.extend(qwerte)
                grade.extend([klasse]*len(qwerte))
            for index in (0,2):
                # A single ADC lattice point must be achievable for any true q in
                # either certified start interval with the coarse error allowance.
                lo=F(max(gruppe[index].hi,gruppe[1].hi),GRID)-grob
                hi=F(min(gruppe[index].lo,gruppe[1].lo),GRID)+grob
                punkt=-((-lo)//raster)*raster
                if punkt<=hi:
                    kandidaten.append(dict(fall=name,delta=str(stufen[index]),gemeinsamer_adc_wert=str(punkt)))
        perm=list(range(len(pakete)))
        random.Random(4122604).shuffle(perm)
        eingabe=[pakete[i] for i in perm]
        with TemporaryDirectory() as tmp:
            antwort=json.loads(subprocess.check_output([sys.executable,"-I",str(ROOT/"lesen.py")],
                              input=json.dumps(eingabe).encode(),cwd=tmp))
        assert len(antwort)==len(grade)
        korrekt=sum(antwort[j]==grade[i] for j,i in enumerate(perm))
        schreiben(ziel/("Blinddaten_"+modus+".json"),eingabe)
        alle[modus]=dict(faelle=zeilen,blind_richtig=korrekt,blind_anzahl=len(antwort),
                        blindantworten=antwort,permutation=perm,grobe_kollisionen=kandidaten,spaetkontrolle=spaet)
    schreiben(ziel/"Ergebnisse.json",dict(modell=alle,kausalitaet={"praeparationen":len(daten),
             "ohne_nachfolger_von_c":len(daten)},P3="HOLD",pilotradien="8 NOT_RUN",pruefpunkte="60 NOT_RUN"))

if __name__=="__main__":
    versuch(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT)
