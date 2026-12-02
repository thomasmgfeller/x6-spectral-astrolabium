"""Offline-Reproduktion der Ordnungs-, Richtungs- und Registertests. Python 3.10+."""
import argparse
import json
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path

from geometrie import innenkugel, sicht_trennbar

ROOT = Path(__file__).resolve().parent
PLAN = "847f824c172fab9c04dc83109772e9817811b6c02fb3333c90aa2b2b57f491de"
FENSTER = F(15,32), F(17,32)


def eingaben():
    herkunft = json.loads((ROOT/"Herkunft.json").read_bytes())
    assert sha256((ROOT/"Pruefvertrag.md").read_bytes()).hexdigest() == PLAN
    result = {}
    for name, data in herkunft["Eingaben"].items():
        raw = (ROOT/"quellen"/name).read_bytes()
        assert sha256(raw).hexdigest() == data["SHA256"]
        if name.endswith(".json"):
            result[name] = json.loads(raw)
    return result


def ordnung(data, key, n):
    pairs = data["Ordnungen"][key]
    assert sha256(json.dumps(pairs,separators=(",",":")).encode()).hexdigest() == key
    rel = set(map(tuple,pairs))
    nodes = set(range(n))
    assert len(rel) == len(pairs) and all(a in nodes and b in nodes and a!=b for a,b in rel)
    assert all((a,d) in rel for a,b in rel for c,d in rel if b==c)
    # Zweiter Weg: gesamte Relation aus den unmittelbaren Nachfolgern zurückgewinnen.
    links = {a:{b for i,b in rel if a==i and not any((a,k) in rel and (k,b) in rel for k in nodes)}
             for a in nodes}
    for a in nodes:
        seen=set()
        todo=list(links[a])
        while todo:
            b=todo.pop()
            if b not in seen:
                seen.add(b)
                todo.extend(links[b])
        assert seen=={b for i,b in rel if i==a}
    return rel


def empfang(rel, quellen, ziele, lokal=False):
    return sorted(z for z in ziele if all((q,z) in rel or (lokal and q==z) for q in quellen))


def materielle_quellen(rel, clocks, gewichte, fenster):
    # Explorative Ergänzung: genau ein vorab bestätigter Sendestandort je Quellplatz.
    pool = [i for i,((u,v),(w,_)) in enumerate(zip(clocks,gewichte,strict=True))
            if v<FENSTER[0] and F(w)>0]
    vierer = [g for g in combinations(pool,4)
              if all((i,j) not in rel and (j,i) not in rel for i,j in combinations(g,2))]
    vergangenheiten = {str(z):[i for i in pool if (i,z) in rel] for z in fenster}
    for past in vergangenheiten.values():
        assert past and all((i,j) in rel or (j,i) in rel for i,j in combinations(past,2))
    spaeter = [i for i,(u,v) in enumerate(clocks) if u>FENSTER[1]]
    belege = [{"Gruppe":g,"spaetere_Sammelorte":empfang(rel,g,spaeter)} for g in vierer]
    assert len(vierer)==9 and all(r["spaetere_Sammelorte"] for r in belege)
    assert all(not empfang(rel,g,fenster) for g in vierer)
    return dict(positive_Quellkandidaten=pool, positive_Quellen_vor_Fensterorten=vergangenheiten,
                maximale_Antikette_je_Fensterort=1, Vierergruppen=belege)


def ordnungspruefung(data):
    alt, erweitert = data["N23.json"], data["N35.json"]
    old = ordnung(erweitert,erweitert["N23_Ordnung"],23)
    result={}
    for side in ("heavy","light"):
        prep=alt["Randpraeparationen"][side]["Zwei_Links_Parameterrechteck"]
        clocks=[tuple(map(F,box)) for box in prep["normierte_Uhren"]]
        lo,hi=FENSTER
        safe=[i for i,(a,b) in enumerate(clocks) if lo<=a<=b<=hi]
        possible=[i for i,(a,b) in enumerate(clocks) if b>=lo and a<=hi]
        later=[i for i,(a,b) in enumerate(clocks) if a>hi]
        assert safe==possible==[21,22] and (22,21) in old
        assert not {b for a,b in old if a==21}
        n23=dict(Fenster=safe,spaeter=later,
                 gemeinsame_spaetere_Empfaenger=empfang(old,safe,later),
                 lokaler_Zusammenfluss_im_Fenster=empfang(old,safe,safe,lokal=True))
        assert n23["gemeinsame_spaetere_Empfaenger"]==[] and n23["lokaler_Zusammenfluss_im_Fenster"]==[21]
        n23["explorative_Quellgruppen"]=materielle_quellen(old,clocks,prep["Gewichte"],safe)
        rows=[]
        for row in erweitert["Praeparationen"][side]["Sechs_Nahechos"]:
            rel=ordnung(erweitert,row["Ordnung_SHA256"],35)
            assert {(a,b) for a,b in rel if max(a,b)<23}==old
            receipts=list(range(24,35,2))
            contacts=list(range(23,35,2))
            assert all((17,k) in rel and (k,k+1) in rel for k in contacts)
            both=empfang(rel,safe,receipts)
            six=empfang(rel,contacts,receipts)
            ledger=empfang(rel,receipts,receipts,lokal=True)
            assert len(ledger)==1 and ledger[0] in six and len(both)==6
            stamps=[tuple(map(F,box)) for ring in row["Empfangsuhren"] for box in ring]
            assert len(stamps)==6 and all(a>hi for a,b in stamps)
            last=max(b for a,b in stamps)
            assert last==F(row["letzter_Empfang"])
            emit_lo,emit_hi=clocks[17]
            length=(last-emit_lo)/2
            contact_hi=(last+emit_hi)/2
            assert min((a+emit_lo)/2 for a,b in stamps)>hi
            radius=F(row["Radius_Soll"])-(contact_hi-F(1,2))/8
            x2=(length/radius)**2
            assert 0<x2<1 and radius>0
            # sin²(theta)<=x², acute theta; sqrt(1-x²)>=1-x².
            cap=x2/(4-2*x2)
            rows.append(dict(R_bei_halb=row["Radius_Soll"],verschoben=row["verschoben"],
                             Ordnung=row["Ordnung_SHA256"],beide_Fensterberichte_erreichbar=both,
                             alle_sechs_Kontakte_erreichbar=six,letzter_Registerplatz=ledger[0],
                             Nahweg_oben=str(length),Materialradius_unten=str(radius),
                             Kappenanteil_oben=str(cap)))
        result[side]=dict(N23=n23,N35=rows)
    return result


def klassifizieren(register):
    """Anwendbar nur bei geeichter Viererpräparation, gemeinsamem Kanal und bestätigter Auslösung."""
    if sorted(k for k,v in register)!=[0,1,2,3] or any(v not in ("1","0","?") for k,v in register):
        raise ValueError("Registerplätze oder Signalzustände ungültig")
    states={v for _,v in register}
    full="0" not in states
    cap=states!={"1"} and states!={"0"}
    return full,cap


def registertest():
    muster=list(product((0,1),repeat=4))
    bilanz=Counter()
    for obs in product("01?",repeat=4):
        ok=[bits for bits in muster if all(s=="?" or int(s)==b for s,b in zip(obs,bits))]
        direct=(any(all(bits) for bits in ok),any(0<sum(bits)<4 for bits in ok))
        answer=klassifizieren(list(enumerate(obs)))
        assert answer==direct
        bilanz[{(True,False):"nur_Vollsicht",(False,True):"nur_Kappe",
                (True,True):"beide_moeglich",(False,False):"ausserhalb_beider_Modelle"}[answer]]+=1
    for bad in ([(0,"1")]*4, [(0,"1")],[(0,"1"),(1,"?"),(2,"?"),(3,"x")]):
        try:
            klassifizieren(bad)
        except ValueError:
            continue
        raise AssertionError("ungültiges Register akzeptiert")
    return dict(sorted(bilanz.items()))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def distanzen(v):
    return [sum((x-y)**2 for x,y in zip(a,b)) for a,b in combinations(v,2)]


def viererprobe(p):
    v=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    assert all(dot(a,b)==-1 for a,b in combinations(v,2))
    assert innenkugel(distanzen(v))==F(1,9)
    assert not sicht_trennbar(distanzen(v),F(2,3)) and sicht_trennbar(distanzen(v),p)
    # Unabhängiger Orientierungszeuge für jedes echte nichtleere Treffermuster.
    # Die Achse ist die normierte Summe der zu treffenden Ecken, der Schwellwert ist negativ.
    threshold=1-2*p
    for bits in product((0,1),repeat=4):
        if sum(bits) in (0,4):
            continue
        axis=[sum(q[i] for q,bit in zip(v,bits) if bit) for i in range(3)]
        norm2=3*dot(axis,axis)
        hits=[dot(q,axis)>=0 or dot(q,axis)**2<=threshold**2*norm2 for q in v]
        assert hits==list(map(bool,bits))
    # Rationale Verdrehung einer Marke, alle möglichen Benennungen und globale Längeneinheiten.
    variations=[]
    for t in [F(0),F(1,20),F(1,10),F(1,5),F(1,2)]:
        c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
        points=[(c-s,s+c,F(1)),*v[1:]]
        edges=distanzen(points)
        ratio=innenkugel(edges)
        for perm in permutations(points):
            assert innenkugel([7*q for q in distanzen(perm)])==ratio
        # Direkter Abstand des Ursprungs von allen vier Flächen in Koordinaten.
        radii=[]
        for a,b,d in combinations(points,3):
            u=[x-y for x,y in zip(b,a)]
            w=[x-y for x,y in zip(d,a)]
            n=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]]
            radii.append(F(dot(n,a)**2,3*dot(n,n)))
        assert min(radii)==ratio
        variations.append(dict(t=str(t),zentrierter_Innenradius_quadrat=str(ratio),
                               Kappe_ausgeschlossen_bei_vier_Treffern=sicht_trennbar(edges,p)))
    for bad in ([0]*6,[1,1,1,1,1,9],[1,1,1,3,3,3]):
        try:
            innenkugel(bad)
        except ValueError:
            continue
        raise AssertionError("Entartete Eingabe akzeptiert")
    return dict(Grenzanteil="2/3",Maskenanteil_Archiv=str(p),Sehnenfehler_strikt_unter=str(F(4,3)-2*p),
                Verzerrungskontrollen=variations,Register=registertest())


def auswerten():
    data=eingaben()
    p=F(str(data["Winkel.json"]["Maskenanteil"]))
    assert F(640,1000)<p<F(641,1000)
    for src in ("N23.json","N35.json"):
        for key,n in [("physische_Pilotradien",8),("physische_P3_Punkte",60)]:
            assert data[src][key]=={"Anzahl":n,"Status":"NOT_RUN"}
    return dict(Ordnung=ordnungspruefung(data),Vierermarken=viererprobe(p),P3="HOLD",
                physische_Pilotradien={"Anzahl":8,"Status":"NOT_RUN"},
                physische_P3_Punkte={"Anzahl":60,"Status":"NOT_RUN"})


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--erzeugen",action="store_true")
    args=parser.parse_args()
    raw=(json.dumps(auswerten(),indent=2,ensure_ascii=False,sort_keys=True)+"\n").encode()
    report=ROOT/"Ergebnisse.json"
    if args.erzeugen:
        report.write_bytes(raw)
    elif raw!=report.read_bytes():
        raise SystemExit("Auswertung weicht ab")
    print("PASS · N23, sechs N35-Kontrollen, Tetraedergeometrie und alle 81 Register")
