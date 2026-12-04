"""4D reference clock on a bounded Minkowski diamond. Python, NumPy and SciPy."""
import csv
from itertools import combinations
import json
from math import comb, factorial, pi, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.spatial.distance import cdist
from scipy.special import roots_legendre

ROOT = Path(__file__).resolve().parent
PLAN = json.loads((ROOT / "Pruefplan.json").read_bytes())["poisson"]
SCHICHTEN = np.array([1, -9, 16, -8])
VOLUMEN = 2*pi/3  # Tip separation 2, V = pi*2^4/24.


def sprenkeln(zufall, rho):
    n = zufall.poisson(rho * VOLUMEN)
    # Slice volume grows as the cube of its radius. Inverse cumulative law.
    breite = zufall.random(n)**0.25
    zeit = np.where(zufall.random(n) < 0.5, -2 + breite, -breite)
    achse = zufall.normal(size=(n, 3))
    achse /= np.linalg.norm(achse, axis=1)[:, None]
    xyz = achse * (breite * zufall.random(n)**(1/3))[:, None]
    return zeit, xyz


def offene_intervalle(zeiten, ort):
    # All sampled points precede the inserted upper tip. Count successors of
    # each y inside the diamond, with strict inequalities excluding y itself.
    dt = zeiten[None, :] - zeiten[:, None]
    abstand2 = cdist(ort, ort, metric="sqeuclidean")
    return ((dt > 0) & (abstand2 < dt*dt)).sum(axis=1)


def schichtgewicht(n, p):
    if p == 1:
        return np.where(n < 4, SCHICHTEN[np.minimum(n, 3)], 0)
    wert = np.zeros(n.shape, dtype=float)
    for k, b in enumerate(SCHICHTEN):
        ok = n >= k
        nk = n[ok]
        binomial = np.ones(nk.shape)
        for j in range(k):
            binomial *= (nk-j)/(j+1)
        wert[ok] += b * binomial * p**k * (1-p)**(nk-k)
    return p * wert


def integral(lam, ordnung):
    # Null radii u=-t-r, v=-t+r. With the upper tip fixed, V(y,x)=pi*(uv)^2/24.
    knoten, gewichte = roots_legendre(ordnung)
    v = knoten[:, None] + 1
    u = (knoten[None, :]+1) * v/2
    quadratur = gewichte[:, None]*gewichte[None, :]*v/2
    mass = quadratur * pi/2 * (v-u)**2
    assert abs(mass.sum()-VOLUMEN) < 2.e-12
    z = lam * pi * (u*v)**2 / 24
    polynom = sum(b*z**k/factorial(k) for k, b in enumerate(SCHICHTEN))
    zeit2 = ((v+u)/2)**2
    return float(2/sqrt(6)*sqrt(lam)*lam * (mass * zeit2 * np.exp(-z) * polynom).sum())


def kontrollen():
    for p in (1, 0.25, 0.125):
        # Direct sum over retained subsets of seven points independently checks the kernel.
        for n in range(8):
            direkt = 0.
            for k in range(min(n,3)+1):
                direkt += sum(p**(k+1) * (1-p)**(n-k) * SCHICHTEN[k]
                              for _ in combinations(range(n), k))
            assert abs(direkt-schichtgewicht(np.array([n]),p)[0]) < 1.e-12
    t = np.array([-1.0, -0.6, -0.6, -0.2])
    xyz = np.array([[0.,0.,0.],[0.1,0.,0.],[-0.1,0.,0.],[0.,0.,0.]])
    assert offene_intervalle(t, xyz).tolist() == [3,1,1,0]
    perm = [2,0,3,1]
    assert np.array_equal(offene_intervalle(t[perm],xyz[perm]), offene_intervalle(t,xyz)[perm])


def rechnen(ziel):
    assert __debug__, "Python ohne -O ausführen"
    kontrollen()
    ausgaben = []
    with (ziel / "Poisson-Einzellaeufe.csv").open("w", newline="", encoding="utf-8") as f:
        csvdatei = csv.writer(f)
        csvdatei.writerow(["lambda","rho","replikat","ereigniszahl","gamma"])
        for lam in PLAN["lambda"]:
            ref = integral(lam, 96)
            assert abs(ref - integral(lam, 64)) < 1.e-10
            for faktor in PLAN["rho_durch_lambda"]:
                rho = lam*faktor
                daten = []
                for repl in range(PLAN["K"]):
                    samen = np.random.SeedSequence([PLAN["startseed"],lam,rho,repl])
                    zufall = np.random.Generator(np.random.PCG64(samen))
                    t, xyz = sprenkeln(zufall, rho)
                    distanz = np.einsum("ij,ij->i", xyz, xyz)
                    assert np.all(distanz < np.minimum(t*t,(2+t)**2))
                    n = offene_intervalle(t, xyz)
                    gamma = (2/sqrt(6)*sqrt(lam) *
                             np.dot(schichtgewicht(n, 1/faktor), t*t))
                    csvdatei.writerow([lam,rho,repl,len(t),format(gamma,".15g")])
                    daten.append(gamma)
                mittel = float(np.mean(daten))
                sd = float(np.std(daten, ddof=1))
                ausgaben.append(dict(lambda_eff=lam, rho=rho, K=len(daten),
                                     mittel=mittel, standardabweichung=sd,
                                     standardfehler=sd/sqrt(len(daten)), endlicher_sollwert=ref,
                                     mc_minus_endlicher_sollwert=mittel-ref,
                                     endlicher_sollwert_minus_lokaler_gradient=ref+1))
    (ziel/"Poisson-Ergebnisse.json").write_text(json.dumps(ausgaben, indent=2)+"\n")


if __name__ == "__main__":
    rechnen(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT)
