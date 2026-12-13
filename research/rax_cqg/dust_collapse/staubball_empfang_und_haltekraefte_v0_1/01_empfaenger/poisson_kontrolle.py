"""Independent sampler, causal pair counts, layer weights and reduced 1D integral."""
import csv
from functools import lru_cache
import json
from math import comb, exp, log, pi, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import quad
from scipy.spatial.distance import pdist

ROOT = Path(__file__).resolve().parent
PLAN = json.loads((ROOT/"Pruefplan.json").read_bytes())["poisson"]
KONTROLLE = json.loads((ROOT/"Kontrollplan.json").read_bytes())


def mittelwert(lam):
    def terme(s):
        z = lam*pi*s*s/24
        dichte = pi/8 * (4-s**4/64 - s*s*log(4/s)) if s else pi/2
        return dichte * exp(-z) * (1-9*z+8*z*z-4*z**3/3)
    wert, fehler = quad(terme, 0, 4, epsabs=1.e-13, epsrel=1.e-12)
    return 2*lam**1.5/sqrt(6)*wert, 2*lam**1.5/sqrt(6)*fehler


@lru_cache(None)
def gewicht(n, faktor):
    p = 1/faktor
    return p*sum(b*comb(n,k)*p**k*(1-p)**(n-k)
                 for k,b in enumerate([1,-9,16,-8]) if k<=n)


def messung(rng, rho, faktor):
    n = rng.poisson(rho*2*pi/3)
    v = 2*rng.random(n)**0.25
    u = v*(1-rng.random(n)**(1/3))
    t = -(v+u)/2
    r = (v-u)/2
    phi = 2*pi*rng.random(n)
    z = 2*rng.random(n)-1
    quer = np.sqrt(1-z*z)
    xyz = np.column_stack((quer*np.cos(phi), quer*np.sin(phi), z))*r[:,None]
    folge = np.argsort(t)
    t, xyz = t[folge], xyz[folge]
    if n < 2:
        lagen = np.zeros(n, dtype=int)
    else:
        # In scipy condensed order, row i contributes n-i-1 distances to its future.
        maske = pdist(t[:,None], "sqeuclidean") > pdist(xyz, "sqeuclidean")
        starts = np.r_[0, np.cumsum(np.arange(n-1,0,-1))[:-1]]
        lagen = np.r_[np.add.reduceat(maske, starts, dtype=np.int64), 0]
    gewichte = np.array([gewicht(int(i),faktor) for i in lagen])
    return n, float(2*sqrt(rho/faktor/6)*np.dot(gewichte,t*t))


def rechnen(ziel):
    assert __debug__, "Python ohne -O ausführen"
    ergebnisse = []
    with (ziel/"Kontrolle-Einzellaeufe.csv").open("w",newline="") as datei:
        csvdatei=csv.writer(datei)
        csvdatei.writerow(["lambda","rho","replikat","ereigniszahl","gamma"])
        for lam in PLAN["lambda"]:
            ref, quadraturfehler = mittelwert(lam)
            for faktor in PLAN["rho_durch_lambda"]:
                werte=[]
                for rep in range(KONTROLLE["K"]):
                    rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence(
                        [KONTROLLE["startseed"],lam,faktor,rep])))
                    n, g=messung(rng, lam*faktor, faktor)
                    csvdatei.writerow([lam,lam*faktor,rep,n,format(g,".15g")])
                    werte.append(g)
                sd=float(np.std(werte, ddof=1))
                ergebnisse.append(dict(lambda_eff=lam,rho=lam*faktor,K=len(werte),mittel=float(np.mean(werte)),
                                       standardabweichung=sd,standardfehler=sd/sqrt(len(werte)),
                                       endlicher_sollwert=ref,geschaetzter_quadraturfehler=quadraturfehler))
    (ziel/"Kontrolle-Ergebnisse.json").write_text(json.dumps(ergebnisse,indent=2)+"\n")


if __name__=="__main__":
    rechnen(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT)
