"""Generator, getrennte Auslese und Reproduktion der Kontrollregister. Python 3.10+."""
import argparse
import copy
import hashlib
import json
import subprocess
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from kontrollwelt import ecken, kegelachse, modell
from lesen import auslesen, SEP, FITS, UNSURE
from intervall import I

ROOT=Path(__file__).resolve().parent
PLAN="7252412b41bb115a9fabd8afc0e4e1a9afbd9f169ddd39a8672f1c76bb0e10b9"
VORHER="70be798ef0254244f95fec1b12ec43cc96857c413c4ee459cbd9431b8a09e1cd"


def raw(data):
    return (json.dumps(data,ensure_ascii=False,sort_keys=True,indent=2)+"\n").encode()


def archiv():
    radiusquelle = ROOT / "quellen/Radiusfamilie.md"
    assert hashlib.sha256(radiusquelle.read_bytes()).hexdigest() == "59314753314d0d10a525193a1a0a6a2d82be9d147ac9a2af31929c5458f493bc"
    with ZipFile(ROOT/"quellen/PR429.zip") as z, TemporaryDirectory() as tmp:
        assert hashlib.sha256((ROOT/"quellen/PR429.zip").read_bytes()).hexdigest()==VORHER
        z.extractall(tmp)
        for line in z.read("SHA256SUMS").decode().splitlines():
            digest,name=line.split("  ",1)
            assert hashlib.sha256(z.read(name)).hexdigest()==digest
        subprocess.run([sys.executable,"-B","pruefen.py"],cwd=tmp,check=True,stdout=subprocess.DEVNULL)
        data=json.loads(z.read("Ergebnisse.json"))
        oldclocks=json.loads(z.read("quellen/N23.json"))["Randpraeparationen"]
    counts={}
    for side,cases in data["Ordnung"].items():
        assert not cases["N23"]["gemeinsame_spaetere_Empfaenger"]
        assert len(cases["N35"])==3 and all(r["alle_sechs_Kontakte_erreichbar"] for r in cases["N35"])
        # Ergänzende zeitliche Machbarkeitsgrenze für die zwei PR423-Kontrollradien.
        clocks=oldclocks[side]["Zwei_Links_Parameterrechteck"]["normierte_Uhren"]
        first=min(F(lo) for lo,hi in clocks)
        assert first==F(clocks[0][0])
        budget=F(17,32)-first
        limits={}
        p=F(data["Vierermarken"]["Maskenanteil_Archiv"])
        for radius in (1024,2048):
            r=F(radius)-(F(17,32)-F(1,2))/8
            limit=4*r*I.of(p).sqrt()
            assert budget<limit.lo and budget**2 <16*p*r*r
            limits[str(radius)]=limit.report()[0]
        counts[side]=dict(Uhr_bis_Fensterschluss_oben=str(budget),Radar_Rundlauf_unten=limits,
                          N23_spaetere_Sammler_beider_Fensterbefunde=0,
                          spaetere_N35_Kontrollen=len(cases["N35"]),
                          Kappenanteil_Nahkontakte_oben=str(max(F(r["Kappenanteil_oben"]) for r in cases["N35"])))
    assert data["physische_Pilotradien"]=={"Anzahl":8,"Status":"NOT_RUN"}
    assert data["physische_P3_Punkte"]=={"Anzahl":60,"Status":"NOT_RUN"}
    return counts


def daten():
    packets,truth,orders,index={},{},{},{}
    for shape,t in enumerate([F(0),F(1,20),F(1,10),F(1,5)]):
        for motion,z in enumerate([F(0),F(1,32)]):
            for precision,tick in enumerate([F(1,2**20),F(1,2**12),F(4)]):
                axes=[None,(1,1,1),(1,0,0),(-1,-1,-1)] if shape<3 else [kegelachse(ecken(t))[1]]
                for mask,axis in enumerate(axes):
                    packet,check,rel=modell(t,z,tick,axis)
                    name=str(len(packets)+1).zfill(3)
                    packets[name]=packet
                    order=hashlib.sha256(raw(rel)).hexdigest()
                    orders[order]=rel
                    truth[name]=dict(**check,ordnung=order,t=str(t),bewegung=motion,
                                     tick=str(tick),maske="VOLL" if axis is None else "KAPPE")
                    index[shape,motion,precision,mask]=name
    return packets,truth,orders,index


def umbenannt(src,wechsel):
    out=copy.deepcopy(src)
    out["marken"]=[wechsel[m] for m in out["marken"]][::-1]
    out["radar"].reverse()
    out["telemetrie"].reverse()
    for row in out["radar"]:
        for k in ("sender","spiegel","rueckkehr"):
            row[k]=wechsel[row[k]]
    for row in out["telemetrie"]:
        m=wechsel[row["marke"]]
        row.update(marke=m,puls="P-"+m)
        for slot in row.get("protokoll",[]):
            slot["pulse"]=["P-"+m] if slot["pulse"] else []
    return out


def kontrollen(packets,index):
    ref=packets[index[2,1,1,0]]
    expected=auslesen(ref)
    for perm in permutations("ABCD"):
        out=auslesen(umbenannt(ref,dict(zip("ABCD",perm))))
        assert out["ausgang"]==expected["ausgang"] and out["geometrie"]["k2"]==expected["geometrie"]["k2"]
    # Gemeinsamer, positiver Zeitmassstab; physische Sehnenquadrate skalieren quadratisch.
    scaled=copy.deepcopy(ref)
    scaled["zweite_epoche"]="6"
    for r in scaled["radar"]:
        r["epoche"]=str(3*F(r["epoche"]))
        r["dauer"]=[str(3*F(x)) for x in r["dauer"]]
    for msg in scaled["telemetrie"]:
        msg["tau"]=str(3*F(msg["tau"]))
        for slot in msg.get("protokoll",[]):
            slot["tau"]=str(3*F(slot["tau"]))
    alt=auslesen(scaled)
    assert alt["ausgang"]==expected["ausgang"]
    assert alt["geometrie"]["k2"]==expected["geometrie"]["k2"]
    assert alt["register"]==expected["register"]

    # Bei drei Treffern wird der einzige bestätigte Nichttreffer gezielt unzugänglich.
    p=packets[index[0,0,0,3]]
    original=auslesen(p)
    zero,=[m for m,bit in original["register"].items() if bit=="0"]
    assert original["ausgang"]=="VOLLSICHT_AUSGESCHLOSSEN"
    def without(msgkind):
        q=copy.deepcopy(p)
        q["telemetrie"]=[m for m in q["telemetrie"] if (m["marke"],m["art"])!=(zero,msgkind)]
        return q
    incomplete=copy.deepcopy(p)
    next(m for m in incomplete["telemetrie"] if (m["marke"],m["art"])==(zero,"geschlossen"))["protokoll"].pop(3)
    for q in [without("ausgeloest"),without("geschlossen"),incomplete]:
        answer=auslesen(q)
        assert answer["register"][zero]=="?" and answer["ausgang"]==UNSURE
    nohits=copy.deepcopy(p)
    for m in nohits["telemetrie"]:
        for row in m.get("protokoll",[]):
            row["pulse"]=[]
    assert auslesen(nohits)["ausgang"]=="MODELLWIDERSPRUCH"

    # Fehlerbeispiele: ein erkennbar verfälschter Datensatz darf kein Resultat liefern.
    faults=[]
    for kind in ("abweichender_Takt","fremde_Marke","fremde_Schale","falscher_Kanal","doppelte_Quittung",
                 "Radar_fehlt","Radar_doppelt","falscher_Empfaenger","Radarepoche","Rate_widerspricht",
                 "Zeit_des_Abschlusses","doppelter_Slot","unbekannter_Puls"):
        q=copy.deepcopy(ref)
        msg=q["telemetrie"][1]
        if kind=="abweichender_Takt": q["uhrtyp"]="verschiedene_Taktraten"
        elif kind=="fremde_Marke": msg["marke"]="X"
        elif kind=="fremde_Schale": msg["schale"]="andere_Schale"
        elif kind=="falscher_Kanal": msg["kanal"]="anderes_Winkelband"
        elif kind=="doppelte_Quittung": q["telemetrie"].append(msg)
        elif kind=="Radar_fehlt": q["radar"].pop()
        elif kind=="Radar_doppelt": q["radar"].append(q["radar"][0])
        elif kind=="falscher_Empfaenger": q["radar"][0]["rueckkehr"]="D"
        elif kind=="Radarepoche": q["radar"][0]["epoche"]="1"
        elif kind=="Rate_widerspricht": q["radar"][6]["dauer"]=["1/2","3/4"]
        elif kind=="Zeit_des_Abschlusses": msg["tau"]="21/2"
        elif kind=="doppelter_Slot": msg["protokoll"].append(msg["protokoll"][0])
        elif kind=="unbekannter_Puls": msg["protokoll"][0]["pulse"]=["P-X"]
        try:
            auslesen(q)
        except ValueError:
            faults.append(kind)
        else:
            raise AssertionError(kind)
    return dict(Umbenennungen=24,Skalierungsfaktor=3,Ausfallproben=3,Vier_Nullen="MODELLWIDERSPRUCH",
                gesperrte_Eingaben=faults)


def lauf():
    assert hashlib.sha256((ROOT/"Pruefvertrag.md").read_bytes()).hexdigest()==PLAN
    if not __debug__:
        raise RuntimeError("Prüfer ohne Python-Optimierungsflag ausführen")
    history=archiv()
    packets,truth,orders,index=daten()
    with TemporaryDirectory() as tmp:
        # Der zweite Prozess bekommt nur Leser, Intervallarithmetik und anonymisierte Messmeldungen.
        for name in ("lesen.py","intervall.py"):
            copyfile(ROOT/name,Path(tmp)/name)
        (Path(tmp)/"Meldungen.json").write_bytes(raw(packets))
        out=json.loads(subprocess.check_output([sys.executable,"-B","lesen.py","Meldungen.json"],cwd=tmp))
    summary={}
    for name,row in truth.items():
        result=out[name]
        g=result["geometrie"]
        def includes(bounds,x): return F(bounds[0])<=F(x)<=F(bounds[1])
        assert includes(g["h"],row["h"])
        for pair,val in row["quadrate"].items():
            assert includes(g["sehnenquadrate"][pair],val)
        if g["k2"]:
            assert includes(g["k2"],row["k2"])
        if row["t"]!="1/5" and row["tick"]!="4":
            assert g["status"]==SEP
            assert result["ausgang"]==("VOLLSICHT_IM_MODELLPAAR" if row["maske"]=="VOLL" else "VOLLSICHT_AUSGESCHLOSSEN")
        if row["t"]=="1/5" and row["tick"]!="4":
            assert g["status"]==FITS and result["ausgang"]==UNSURE
        assert sum(bit=="1" for bit in result["register"].values())==row["treffer"]
        summary.setdefault(row["tick"],Counter())[g["status"]]+=1
    first,second=index[0,0,2,0],index[3,0,2,0]
    assert raw(packets[first])==raw(packets[second]) and out[first]==out[second]
    assert truth[first]["maske"]=="VOLL" and truth[second]["maske"]=="KAPPE"
    assert truth[first]["treffer"]==truth[second]["treffer"]==4 and out[first]["ausgang"]==UNSURE
    report=dict(Archiv=history,Geometrie_nach_Takt=summary,Wahrheitsvergleich=truth,
                grobes_Gegenpaar=[first,second],Kontrollen=kontrollen(packets,index),
                physische_Pilotradien={"Anzahl":8,"Status":"NOT_RUN"},
                physische_P3_Punkte={"Anzahl":60,"Status":"NOT_RUN"})
    return {"Meldungen.json":packets,"Auslese.json":out,"Kontrollordnungen.json":orders,"Ergebnisse.json":report}


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--erzeugen",action="store_true")
    gen=parser.parse_args().erzeugen
    for name,data in lauf().items():
        path=ROOT/name
        if gen:
            path.write_bytes(raw(data))
        elif path.read_bytes()!=raw(data):
            raise SystemExit("abweichendes Ergebnis: "+name)
    print("PASS · Radar, gemeinsame Messunsicherheit, Register und Kontrollordnungen")
