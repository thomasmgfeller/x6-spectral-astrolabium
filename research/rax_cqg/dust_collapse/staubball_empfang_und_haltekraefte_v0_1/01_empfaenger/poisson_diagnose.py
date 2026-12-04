"""Fixed-size diagnostic of the cell selected after the first two runs."""
import csv
import json
from math import pi, sqrt
from pathlib import Path
import sys

import numpy as np
from poisson_uhr import sprenkeln, offene_intervalle, schichtgewicht
from poisson_kontrolle import mittelwert

ROOT=Path(__file__).resolve().parent
PLAN=json.loads((ROOT/"Diagnoseplan.json").read_bytes())


def rechnen(ziel):
    lam, rho = PLAN["lambda"], PLAN["rho"]
    p = lam/rho
    ref, _ = mittelwert(lam)
    daten = []
    with (ziel/"Diagnose-Einzellaeufe.csv").open("w", newline="") as datei:
        writer=csv.writer(datei)
        writer.writerow(["replikat","ereigniszahl","gamma","palm_summe","paarzahl_rest_durch_EN"])
        for i in range(PLAN["K"]):
            rng=np.random.Generator(np.random.Philox([PLAN["startseed"],i]))
            t, xyz=sprenkeln(rng,rho)
            lagen=offene_intervalle(t,xyz)
            v4=pi/24*(t*t-np.einsum("ij,ij->i",xyz,xyz))**2
            z=lam*v4
            kern=p*np.exp(-z)*(1-9*z+8*z*z-4*z*z*z/3)
            gamma=2*sqrt(lam/6)*np.dot(schichtgewicht(lagen,p),t*t)
            palm=2*sqrt(lam/6)*np.dot(kern,t*t)
            rest=(lagen-rho*v4).sum()/(rho*2*pi/3)
            daten.append([gamma,palm,gamma-palm,rest])
            writer.writerow([i,len(t),*(format(v,".15g") for v in (gamma,palm,rest))])
    a=np.array(daten)
    def bericht(reihe):
        return dict(K=len(reihe), mittel=float(reihe.mean()), sd=float(reihe.std(ddof=1)),
                    sem=float(reihe.std(ddof=1)/sqrt(len(reihe))))
    werte=dict(endlicher_sollwert=ref, gamma=bericht(a[:,0]), palm=bericht(a[:,1]),
               gamma_minus_palm=bericht(a[:,2]), paarzahl_rest_durch_EN=bericht(a[:,3]),
               bloecke=[bericht(block) for block in a[:,0].reshape(-1,PLAN["block"])])
    (ziel/"Diagnose-Ergebnisse.json").write_text(json.dumps(werte,indent=2)+"\n")


if __name__=="__main__":
    rechnen(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT)
