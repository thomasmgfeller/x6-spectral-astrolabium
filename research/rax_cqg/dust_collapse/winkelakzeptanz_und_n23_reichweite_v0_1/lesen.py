"""Flächenschätzung mit unabhängigen, vorab registrierten Winkelproben."""
import argparse
import base64
from functools import lru_cache
import json
import math
from pathlib import Path

from scipy.special import betaincinv

TAIL = .05/(2*12)
FREQ = 262144
WINDOW = 1/16


class Offen(ValueError):
    pass


@lru_cache(maxsize=65536)
def binomial(k,n):
    if type(n) is not int or type(k) is not int or not 0 <= k <= n or n <= 0:
        raise Offen("Ungültiges Versuchsregister")
    low = betaincinv(k, n-k+1, TAIL) if k else 0.
    high = betaincinv(k+1, n-k, 1-TAIL) if k<n else 1.
    return max(0.,low-1e-13),min(1., high+1e-13)


def messung(p):
    a,b = p["Randpaar"]
    if not a or not b or a==b or p["Radarweg"] != [a,b,a]:
        raise Offen("Radarpfad unpassend")
    if not p["Schnitt"] or p["Schnitt"] != p["Testregister"]["Schnitt"]:
        raise Offen("Fremder Schnitt")
    t=p["Testregister"]
    if t["Randpaar"] != [a,b] or not t["Register"] or t["Register"] != p["Empfangsregister"]:
        raise Offen("Fremde Material- oder Registerkennung")
    if any(p[k] is not True for k in ("Materiell","Synchron","Dichteeichung","Gleicher_Kanal")):
        raise Offen("Messmodell unbestätigt")
    if any(t[k] is not True for k in ("Alle_Ausloesungen_bestaetigt","Frische_unabhaengige_Richtungen","Empfang_abgeschlossen")):
        raise Offen("Testregister offen")
    n=t["Anzahl_ausgeloester_Proben"]
    if type(n) is not int or not 1 <= n <= 1000000:
        raise Offen("Zahl der unabhängigen Auslösungen fehlt")
    bits=base64.b64decode(p["Trefferbits"],validate=True)
    if len(bits)!=(n+7)//8 or (n%8 and bits[-1]>> (n%8)):
        raise Offen("Unerwartete oder abgeschnittene Pulsplätze")
    k=sum(x.bit_count() for x in bits)
    x,y=p["Gebietszaehlung"],p["Eichzaehlung"]
    if type(x) is not int or type(y) is not int or x<0 or y<=0:
        raise Offen("Fehlende kalibrierte Volumenzählung")
    lo,hi=binomial(x,x+y)
    if hi>=1: raise Offen("Volumen unbeschränkt")
    return k, n, (lo/(1-lo),hi/(1-hi))


def grenzen(ticks, eff, p_lo, p_hi):
    if type(ticks) is not int or not (0 < ticks-2 and ticks+1 <= WINDOW*FREQ):
        raise Offen("Unvollständiger Radarumlauf")
    if p_lo <= 0: return None
    drift=math.exp(WINDOW/8)
    wlo=(ticks-2)/(2*FREQ*drift)
    whi=(ticks+1)*drift/(2*FREQ)
    rlo=max(0.,math.sqrt(eff[0]/(p_hi*4*math.pi*WINDOW*whi))-WINDOW)
    rhi=math.sqrt(eff[1]/(p_lo*4*math.pi*WINDOW*wlo))+whi
    return [max(0,math.floor((4*math.pi*rlo*rlo-1e-9)*1e8))/1e8,
            math.ceil((4*math.pi*rhi*rhi+1e-9)*1e8)/1e8]


def lesen(p):
    k,n,eff=messung(p)
    qlo,qhi=binomial(k,n)
    out={}
    for eps in (0,.01,.03):
        lo,hi=max(0.,qlo-eps),min(1.,qhi+eps)
        out[str(eps)] = [grenzen(p["Dauertakte"]+j,eff,lo,hi) for j in (-1,0,1)]
    return {"Treffer":k,"Akzeptanzintervall":[qlo,qhi],"Flaechen":out}


def datei(quelle,ziel):
    with quelle.open() as daten,ziel.open("w") as out:
        for zeile in daten:
            serie=json.loads(zeile)
            if len(serie)!=6 or len({p["Testregister"]["Register"] for p in serie}) !=6:
                raise Offen("Keine sechs getrennten Testregister")
            rows={p["Testregister"]["Register"]:lesen(p) for p in serie}
            out.write(json.dumps(rows,sort_keys=True,separators=(",",":"))+"\n")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("meldungen",type=Path);ap.add_argument("intervalle",type=Path)
    args=ap.parse_args()
    datei(args.meldungen,args.intervalle)
