"""Verifiziert Projektquellen, simuliert unabhängige Tracer und wertet den isolierten Leser aus."""
from argparse import ArgumentParser
import base64
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
import json
import math
from pathlib import Path
from shutil import copyfile
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.stats import binom

from lesen import Offen, TAIL, binomial, lesen
from n23 import auswerten
from quellen.geometrie import welt

ROOT=Path(__file__).resolve().parent
PINS={"Pruefvertrag.md":"78cc689cc85fb5d19fd0603b0a118be5fc137c03dc7a333aa1523dd4a000618c",
      "quellen/Abdeckung.json":"58cce4a436e7722fc8dab7da2bb5cf29eca9bbaedef9f9852519327d710a013d",
      "quellen/Ergebnisse.json":"26c0904cf75af797e08d76be9e98c439116aadad6b04bbcec2ded933849a41ba",
      "quellen/geometrie.py":"d5159036f7c21d1c3ffc58b326b338d15b9d19f5338f391c995b6bf178c285ef"}
MASSEN=(.25,1,4)
BUDGET=(64,1024,4096,16384)
SIDES=("Klassik_Teil","Winkel_Voll")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def paket(token,n,ticks,xy,hits):
    a,b=token+"a",token+"i"
    tests=dict(Schnitt=token, Randpaar=[a,b], Register=token, Anzahl_ausgeloester_Proben=n,
               Alle_Ausloesungen_bestaetigt=True, Frische_unabhaengige_Richtungen=True,
               Empfang_abgeschlossen=True)
    return dict(Schnitt=token, Randpaar=[a,b], Radarweg=[a,b,a], Empfangsregister=token,
                Gebietszaehlung=int(xy[0]), Eichzaehlung=int(xy[1]), Dauertakte=ticks,
                Materiell=True,Synchron=True,Dichteeichung=True,Gleicher_Kanal=True,
                Testregister=tests,Trefferbits=base64.b64encode(np.packbits(hits,bitorder="little")).decode())


def negativtests(p):
    valid=lesen(p)
    r=p["Testregister"]
    for q in ({**p,"Gleicher_Kanal":False}, {**p,"Empfangsregister":"falsch"},
              {**p,"Trefferbits":""}, {**p,"Testregister":{**r,"Schnitt":"fremd"}},
              {**p,"Testregister":{**r,"Randpaar":list(reversed(r["Randpaar"]))}},
              *({**p,"Testregister":{**r,k:False}} for k in ("Frische_unabhaengige_Richtungen",
                    "Alle_Ausloesungen_bestaetigt","Empfang_abgeschlossen")),
              {**p,"Testregister":{**r,"Anzahl_ausgeloester_Proben":0}}):
        try: lesen(q)
        except Offen: continue
        raise AssertionError("Ungültiges Testregister akzeptiert")
    no_hits={**p,"Trefferbits":base64.b64encode(bytes((r['Anzahl_ausgeloester_Proben']+7)//8)).decode()}
    assert lesen(no_hits)["Flaechen"]["0"] == [None]*3
    # Jeder Puls hat genau eine bestätigte Auslösung; Wiederholung einer Antwort
    # in einem anderen Register darf nicht als unabhängige Auslösung zählen.
    q=paket("umb",r["Anzahl_ausgeloester_Proben"],p["Dauertakte"],(p["Gebietszaehlung"],p["Eichzaehlung"]),
            np.unpackbits(np.frombuffer(base64.b64decode(p["Trefferbits"]),dtype=np.uint8),
                          bitorder="little")[:r["Anzahl_ausgeloester_Proben"]])
    assert lesen(q)==valid
    for k,n in ((1,64),(45,64),(632,1024),(16384,16384),(151000,422000)):
        l,h=binomial(k,n)
        assert abs(binom.sf(k-1,n,l)-TAIL)<3e-8
        if k<n: assert abs(binom.cdf(k,n,h)-TAIL)<3e-8


def lauf(tmp):
    for p,h in PINS.items(): assert digest(ROOT/p)==h,p
    basis=json.loads((ROOT/"quellen/Ergebnisse.json").read_bytes())
    alt=json.loads((ROOT/"quellen/Abdeckung.json").read_bytes())
    zielp=F(alt["262144"]["ausreichende_Abdeckung_alle_Serien"])
    archiv=auswerten(zielp)
    assert archiv["physische_P3_Punkte"]==basis["N23"]["physische_P3_Punkte"]
    assert archiv["physische_Pilotradien"]==basis["N23"]["physische_Pilotradien"]
    referenz={}
    for m in MASSEN:
        a,b=welt(m,"Staub"),welt(m,"Winkel")
        p=b["V4"]/a["V4"]
        assert math.isclose(p,basis["Zusaetzliche_Abdeckungskontrolle"]["beobachteter_Raumwinkelanteil"],abs_tol=2e-14)
        assert a["Radar"]==b["Radar"] and math.isclose(b["Flaeche"]/a["Flaeche"],16/25)
        referenz[m]=(a,b,p)
    rng=np.random.Generator(np.random.PCG64(2026120207))
    daten=tmp/"Meldungen.jsonl"
    baender=tmp/"Intervalle.jsonl"
    labels=[]
    beispiel=None
    with daten.open("w") as out:
        for n in BUDGET:
            for i in range(256):
                gruppe=[];ziele={}
                for m,faktor in zip(MASSEN,(.9,1.1,1)):
                    a,b,p=referenz[m]
                    xy=rng.poisson(262144*faktor*np.array([b["V4"],1.]))
                    for j,accept in enumerate((p,1.0)):
                        token=rng.bytes(12).hex()
                        assert token not in ziele
                        # U=(1−cos(theta))/2 besitzt bei uniformer Richtung auf S²
                        # eine uniforme Verteilung. Geprüfte Maske ist die definierte Kappe.
                        u=rng.random(n)
                        hits=u<accept
                        gruppe.append(paket(token,n,math.ceil(262144*a["Radar"]),xy,hits))
                        ziele[token]=(m,j)
                gruppe.sort(key=lambda q:q["Empfangsregister"])
                out.write(json.dumps(gruppe,separators=(",",":"))+"\n")
                labels.append(ziele)
                if beispiel is None: beispiel=gruppe[0]
    negativtests(beispiel)
    copyfile(ROOT/"lesen.py",tmp/"lesen.py")
    subprocess.run([sys.executable,"-I","-B","lesen.py",daten.name,baender.name],cwd=tmp,check=True)
    bericht={}; muster=[]
    with baender.open() as inp:
        for index,n in enumerate(BUDGET):
            alle={key:dict(Sechs_enthalten=0, Drei_Paare_getrennt=0, Sechs_bis_5_Prozent=0,
                           Akzeptanzen_enthalten=0, Max_Halbbreite=0.) for key in ("0","0.01","0.03")}
            for i in range(256):
                ziele=labels[index*256+i]
                ergebnis=json.loads(next(inp))
                assert set(ziele)==set(ergebnis)
                for eps,bilanz in alle.items():
                    hull={}; breite=0.; drin=True; test_ok=True
                    for token,(m,j) in ziele.items():
                        z=referenz[m][j];p=referenz[m][2] if j==0 else 1.
                        q=ergebnis[token]
                        l,h=q["Akzeptanzintervall"]
                        test_ok &= l-float(eps)<=p<=h+float(eps)
                        intervals=q["Flaechen"][eps]
                        assert all(v is not None for v in intervals)
                        breite=max(breite,max((b-a)/(b+a) for a,b in intervals))
                        drin &= all(a<=z["Flaeche"]<=b for a,b in intervals)
                        hull[m,j]=(min(a for a,b in intervals),max(b for a,b in intervals))
                        if i==0 and n==16384 and m==4 and eps=="0":
                            muster.append(dict(Zweig=SIDES[j],Treffer=q["Treffer"],Register=n,
                                Akzeptanz=q["Akzeptanzintervall"],Flaeche=intervals[1],Soll=z["Flaeche"]))
                    bilanz["Sechs_enthalten"]+=int(drin)
                    bilanz["Sechs_bis_5_Prozent"]+=int(breite<=.05)
                    bilanz["Drei_Paare_getrennt"]+=int(all(hull[m,0][0]>hull[m,1][1] for m in MASSEN))
                    bilanz["Akzeptanzen_enthalten"]+=int(test_ok)
                    bilanz["Max_Halbbreite"]=max(bilanz["Max_Halbbreite"],breite)
            bericht[str(n)]=alle
        assert not inp.read()
    # Exakte Gegenprobe: U=pV und p bzw. 1 sind für den alten Zähler gleich.
    # Liegt der Testsender selbst in der Kappe, trifft er in beiden Welten mit Wkt. 1.
    p=referenz[1][2]
    rng_bad=np.random.Generator(np.random.PCG64(2026120208))
    bad_u=p*rng_bad.random(16384)
    assert (bad_u<p).all() and (bad_u<1).all()
    # Ersetze alle Testbits im Beispiel durch Volltreffer; dieselben anonymen
    # Daten ergeben bei beiden verborgenen Zuordnungen dieselben Intervalle.
    all_yes=paket("blind",16384,math.ceil(262144*referenz[4][0]["Radar"]),
                  (round(262144*referenz[4][1]["V4"]),262144),np.ones(16384,dtype=np.uint8))
    h=lesen(all_yes)["Flaechen"]["0"][1]
    assert h[0]<referenz[4][1]["Flaeche"]<h[1]<referenz[4][0]["Flaeche"]
    return dict(N23=archiv,Vorige_hinreichende_Akzeptanz=str(zielp),Maskenanteil=p,
                Serien=bericht,Beispiel=sorted(muster,key=lambda r:r["Zweig"]),
                Verzerrter_Sender={"Treffer":16384,"Versuche":16384,"Minimaxflaeche":"9/41",
                                   "Scheinintervall_Beispiel":h},
                Meldungen_SHA256=digest(daten),Intervalle_SHA256=digest(baender),Plan_SHA256=PINS["Pruefvertrag.md"])


if __name__=="__main__":
    parser=ArgumentParser();parser.add_argument("--erzeugen",action="store_true"); args=parser.parse_args()
    with TemporaryDirectory() as t:
        tmp=Path(t)
        report=lauf(tmp)
        result=json.dumps(report,sort_keys=True,indent=2,ensure_ascii=False)+"\n"
        if args.erzeugen:
            (ROOT/"Ergebnisse.json").write_text(result)
            for name in ("Meldungen.jsonl","Intervalle.jsonl"): copyfile(tmp/name,ROOT/name)
        else:
            assert result==(ROOT/"Ergebnisse.json").read_text()
            for name in ("Meldungen.jsonl","Intervalle.jsonl"): assert digest(tmp/name)==digest(ROOT/name)
    print("PASS · N23-Kappen, unabhängige Winkelproben, sechs Flächen und gemeinsamer blinder Fleck.")
