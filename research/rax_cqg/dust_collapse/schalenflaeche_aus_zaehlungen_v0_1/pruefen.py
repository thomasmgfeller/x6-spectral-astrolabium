"""Erzeugt und prüft verblindete Zähl- und Uhrmeldungen. Python mit NumPy und SciPy."""
import argparse
from copy import deepcopy
import hashlib
import json
import math
import subprocess
import sys
from fractions import Fraction
from shutil import copyfile
from tempfile import TemporaryDirectory
from pathlib import Path

import numpy as np
from scipy.stats import binom

from auslese import MessungOffen, flaeche, volumenintervall
from geometrie import DAUER, MODELLE, welt


ROOT = Path(__file__).resolve().parent
PLAN = "98dd2437115a1f00e87e093e375c8a002edfe410f6651e49b71ba4125116a02f"
MASSEN = (0.25, 1, 4)
BUDGETS = (1024, 16384, 262144)


def dateihash(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def markiertes_paket(token, tick, n, m):
    a, b = token + "r", token + "i"
    return dict(Zaehlschnitt=token, Radarschnitt=token, Vollkugel=True, Synchron=True,
                Materieller_Rand=True, Eichdichte_bestaetigt=True, Streifengrenzen=[a,b], Radarpfad=[a,b,a],
                Gebietszaehlung=int(n), Eichzaehlung=int(m), Dauertakte=tick)


def fehlerkontrollen(p):
    normal = flaeche(p)
    for art, wert in (("Eichdichte_bestaetigt", False), ("Vollkugel", False), ("Synchron", False), ("Materieller_Rand", False),
                      ("Radarschnitt", "anderer Schnitt"), ("Radarpfad", ["fremd"]*3),
                      ("Dauertakte", 16385), ("Dauertakte", 0), ("Eichzaehlung", 0),
                      ("Gebietszaehlung", -1)):
        try:
            flaeche({**p, art:wert})
        except MessungOffen:
            continue
        raise AssertionError(art)
    renamed = markiertes_paket("andere-Namen", p["Dauertakte"], p["Gebietszaehlung"],p["Eichzaehlung"])
    assert flaeche(renamed) == normal
    ohne_radar = deepcopy(p)
    del ohne_radar["Dauertakte"]
    try:
        flaeche(ohne_radar)
    except MessungOffen:
        pass
    else:
        raise AssertionError("Fehlendes Radar")
    assert flaeche({**p, "Gebietszaehlung":0})[0] == 0
    # Beta-Inversion separat durch die beiden Binomial-Schwänze kontrollieren.
    for x,y in ((1,90), (32,60), (800,1002), (260123,260147)):
        lo, hi = volumenintervall(x,y)
        target = .05/18
        assert abs(binom.sf(x - 1, x+y, lo/(1+lo)) - target) < 3e-9
        assert abs(binom.cdf(x, x+y, hi/(1+hi)) - target) < 3e-9


def simulieren(arbeit):
    assert dateihash(ROOT/"Pruefplan.md") == PLAN
    assert dateihash(ROOT/"quellen/PR427_Ergebnisse.json") == "a755bc54361a2e66f8f15680a767566457cffd09fbd44dbc66a918be155d70ca"
    quelle = json.loads((ROOT/"quellen/PR427_Ergebnisse.json").read_text())
    modelle = {(m,g):welt(m,g) for m in MASSEN for g in MODELLE}
    for m in MASSEN:
        basis, winkel, ersatz = (modelle[m,g] for g in MODELLE)
        assert basis["Radar"] == winkel["Radar"]
        assert basis["V4"] == ersatz["V4"] and ersatz["Radar"] > basis["Radar"]
        assert abs(winkel["Flaeche"]/basis["Flaeche"] - 16/25) < 1e-13
        assert winkel["Flaeche"] == ersatz["Flaeche"]
        for g in MODELLE:
            z = modelle[m,g]
            d = z["Radar"] / 2
            eps = math.exp(DAUER/8)
            assert DAUER*d/eps < z["Radiales_Zweivolumen"] < DAUER*d*eps
    for archived in quelle["Zielregister"].values():
        lo,hi = (float(Fraction(x)) for x in archived["Radius"])
        assert lo <= modelle[float(Fraction(archived["M"])),"Staub"]["Radius"] <= hi
    assert quelle["N23"]["physische_P3_Punkte"] == {"Status":"NOT_RUN","Anzahl":60}
    assert quelle["N23"]["physische_Pilotradien"] == {"Status":"NOT_RUN","Anzahl":8}
    fehlerkontrollen(markiertes_paket("test", 6500, 999, 1021))
    rng = np.random.Generator(np.random.PCG64(20261202))
    protokoll = {}
    beispiele = {}
    meldungen = arbeit/"Meldungen.jsonl"
    baender = arbeit/"Flaechenintervalle.jsonl"
    lose = []
    with meldungen.open("w") as prot:
        for budget in BUDGETS:
            for i in range(256):
                pruefziele = {}
                serie = []
                for m, faktor in zip(MASSEN,(.9,1.1,1)):
                    for g in MODELLE:
                        z = modelle[m,g]
                        x,y = rng.poisson([budget*faktor*z["V4"],budget*faktor])
                        token = rng.bytes(12).hex()
                        assert token not in pruefziele
                        serie.append(markiertes_paket(token,math.ceil(262144*z["Radar"]),x,y))
                        pruefziele[token] = (m,g)
                serie.sort(key=lambda p:p["Zaehlschnitt"])
                prot.write(json.dumps(serie,separators=(",",":"))+"\n")
                lose.append(pruefziele)
    # Eigenständiger Leser, im Arbeitsordner nur sein Quelltext und die anonymen Meldungen.
    copyfile(ROOT/"auslese.py",arbeit/"auslese.py")
    subprocess.run([sys.executable,"-I","-B","auslese.py",meldungen.name,baender.name],
                   cwd=arbeit,check=True)
    lesehash = dateihash(baender)
    eingaben = iter(meldungen.read_text().splitlines())
    ausgaben = iter(baender.read_text().splitlines())
    for index,budget in enumerate(BUDGETS):
        deckung = eng = trennung = 0
        breiten = []
        for i in range(256):
            serie = json.loads(next(eingaben))
            intervalldaten = json.loads(next(ausgaben))
            pruefziele = lose[index*256+i]
            assert set(intervalldaten)==pruefziele.keys()
            paare = {}
            ok = True
            breiteste = 0
            for p in sorted(serie,key=lambda q:q["Zaehlschnitt"]):
                intervals = intervalldaten[p["Zaehlschnitt"]]
                key = pruefziele[p["Zaehlschnitt"]]
                ziel = modelle[key]["Flaeche"]
                ok &= all(lo <= ziel <= hi for lo,hi in intervals)
                paare[key] = (min(lo for lo,hi in intervals),max(hi for lo,hi in intervals))
                breiteste = max(breiteste, max((hi-lo)/(hi+lo) for lo,hi in intervals))
                if i == 0:
                    beispiele.setdefault(str(budget),[]).append(dict(Meldung=p,Gruppe=list(key),
                        Intervall_ohne_Taktfehler=list(intervals[1]),Sollflaeche=ziel))
            breiten.append(breiteste)
            deckung += int(ok)
            eng += int(breiteste <= .05)
            trennung += int(all(paare[m,g][1] < paare[m,"Staub"][0] for m in MASSEN for g in MODELLE[1:]))
        protokoll[str(budget)] = dict(Serien=256, simultan_enthalten=deckung,
                alle_Flaechen_bis_5_Prozent=eng, beide_Gegenmodelle_bei_allen_Massen_getrennt=trennung,
                groesste_relative_Intervallhalbbreite=max(breiten),
                Median_der_groessten_relativen_Halbbreite=float(np.median(breiten)))
    assert not list(eingaben) and not list(ausgaben)
    # Ergänzende Kontrolle zur angenommenen Vollabdeckung. Ein fehlender Kappenanteil
    # in der Klassik ist in den Zählungen genau mit der vollen verformten Kugel verwechselbar.
    anteile = [modelle[m,"Winkel"]["V4"]/modelle[m,"Staub"]["V4"] for m in MASSEN]
    assert max(anteile)-min(anteile)<1e-14
    for m,e in zip(MASSEN,anteile):
        assert abs(e*modelle[m,"Staub"]["V4"]-modelle[m,"Winkel"]["V4"])<1e-14
    return dict(Plan_SHA256=PLAN,Meldungen_SHA256=dateihash(meldungen),Intervalle_SHA256=lesehash,
                Zusaetzliche_Abdeckungskontrolle={"beobachteter_Raumwinkelanteil":anteile[0],
                    "Minimaxfehler_der_Flaeche":"9/41"},PR427_SHA256=dateihash(ROOT/"quellen/PR427_Ergebnisse.json"),
                N23=quelle["N23"],Serien=protokoll,Referenz=[dict(M=m,Geometrie=g,**z)
                for (m,g),z in modelle.items()],Beispielserie_je_Budget=beispiele)


def vergleichen(a,b):
    if isinstance(a,dict):
        assert a.keys() == b.keys()
        for k in a: vergleichen(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b): vergleichen(x,y)
    elif isinstance(a,float):
        assert math.isclose(a,b,abs_tol=1e-10,rel_tol=2e-11),(a,b)
    else:
        assert a==b,(a,b)


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--ausgabe",type=Path)
    args=parser.parse_args()
    with TemporaryDirectory() as tmp:
        arbeit=Path(tmp)
        result=simulieren(arbeit)
        for name in ("Meldungen.jsonl","Flaechenintervalle.jsonl"):
            if args.ausgabe:
                copyfile(arbeit/name,args.ausgabe.parent/name)
            else:
                assert dateihash(arbeit/name)==dateihash(ROOT/name)
    if args.ausgabe:
        args.ausgabe.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    else:
        vergleichen(result,json.loads((ROOT/"Ergebnisse.json").read_text()))
    print(json.dumps(result["Serien"],indent=2))
