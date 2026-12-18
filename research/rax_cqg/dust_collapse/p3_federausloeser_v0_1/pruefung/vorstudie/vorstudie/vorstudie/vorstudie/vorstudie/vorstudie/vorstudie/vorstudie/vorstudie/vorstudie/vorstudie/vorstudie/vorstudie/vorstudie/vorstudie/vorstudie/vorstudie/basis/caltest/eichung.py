# SPDX-License-Identifier: Apache-2.0
"""Interne aktive Modellsonde. Nur lesen() erhält die vier Gerätewerte.
Die übrigen Funktionen simulieren das Gerät oder prüfen seinen Fehler.
"""
import sys
import json
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
from functools import lru_cache

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "old"
sys.path.insert(0, str(OLD))
from modell import graph, K

h, d, W = Q(1,16), Q(1,128), Q(2042)
rho = Q("1e-70")    # Einschluss aus #541 bzw. pair/certify.py
u, e = Q("1e-10"), Q("5e-13")
w_max = Q("0.012")
eps = (2*w_max*u + (d/h+w_max)*e/d)/(1-u-e/d)
assert eps < Q("1.117e-11")

def lesen(y):
    """Kanal A+, A−, Referenz R+, R−. Unbekannter gemeinsamer Gewinn.
    Keine Zustandsvektoren, keine Fallkennung, keine Zielwerte.
    """
    ap, am, rp, rm = y
    if rp == rm:
        return None
    return d/h * (ap-am)/(rp-rm)

def raster(x, k):
    return round(x*10**k)

def rand(x, k):
    return (Q(1,2)-abs(x*10**k-raster(x,k)))/10**k

def untere_schranke(x):
    return str((x*10**20).__floor__())

@lru_cache(None)
def netz(n):
    E, C = graph(n)
    assert (3,4) in E and (4,7) in E and (7,8) in E
    kanten = [(i,j,c) for i,j,c in C if c and (i in (3,4) or j in (3,4))]
    assert (3,4,1) in kanten and (2,3,1) in kanten
    links = [(i,j) for i,j in E if (i in (2,3,4) or j in (2,3,4))
             and not any((i,k) in E and (k,j) in E for k in range(n))]
    idx = {z for i,j,c in kanten for z in (i,j)} | {z for edge in links for z in edge}
    assert not idx.intersection((8,9,10))
    return kanten, links, idx

def pruefen(item):
    n, x = item["n"], item["X"][1]
    kanten, links, idx = netz(n)
    t = {j:Q(x[j]) for j in idx}
    w = {j:Q(x[n+j]) for j in idx}
    assert w[3]==Q(1,8) and 0<w[4]-rho<w[4]+rho<w_max
    assert min(t[j]-t[i] for i,j in links)-2*rho > Q("0.70")
    def kraft(a, dt2=0, dt3=0, dt4=0, dw=0):
        tau = t.copy()
        tau[2] += dt2
        tau[3] += dt3
        tau[4] += dt4
        G = sum(((i==a)-(j==a))*c*w[j]*(tau[j]-tau[i]) for i,j,c in kanten)
        return G + (W+dw-2048-K*(tau[3]-Q(19,6)) if a==3 else 0)

    # Der vollständige, konstante Hintergrund kann im Simulator vorkommen.
    # Messungen an 8 bis 10 werden weder im Simulator noch im Leser abgerufen.
    assert max(abs(kraft(3)),abs(kraft(4))) < Q("1e-65")
    A = [kraft(3,dt4=z*h) for z in (1,-1)]
    B = [kraft(4,dt3=z*h) for z in (1,-1)]
    R = [kraft(3,dw=z*d) for z in (1,-1)]
    # Formale zweite Referenz. t2 ist in der Hauptstudie fest vorgegeben.
    R2 = [kraft(3,dt2=z*h) for z in (1,-1)]
    assert R == R2
    assert lesen(A+R)==lesen(B+R)==w[4]

    # Fest gewählte synthetische Anzeige mit anschliessender 12-stelliger
    # Rundung. Die Verstärkung und der Nullpunkt sind dem Leser unbekannt.
    gain, bias = Q(3,2), Q(-7,5)
    def messung(channel):
        return [raster(gain*z+bias,12) for z in channel+R]
    y, rev = messung(A), messung(B)
    wa, wb = lesen(y), lesen(rev)
    assert all(abs(v-w[4])<=eps for v in (wa,wb))

    # Kontrolle der Extrema des Fehlerbudgets in halben Differenzen.
    # Für das universelle Resultat gilt die algebraische Schranke im Text.
    for U,V,J,L in product((-1,1),repeat=4):
        a = h*(1+U*u)*w[4]+J*e
        r = d*(1+V*u)+L*e
        assert r>0 and abs(lesen([a,-a,r,-r])-w[4]) <= eps

    # Nur t3 darf relaxieren. Alle übrigen Koordinaten bleiben fixiert.
    lam = K + sum(c*w[j] for i,j,c in kanten if i==3 or j==3)
    assert lam>2_000_000
    delta = [z/lam for z in A+R]
    probe = [kraft(3,dt4=z*h,dt3=delta[k]) for k,z in enumerate((1,-1))]
    ref = [kraft(3,dw=z*d,dt3=delta[2+k]) for k,z in enumerate((1,-1))]
    assert probe+ref == [0]*4 and lesen(probe+ref) is None
    assert lesen(delta)==w[4]
    return dict(n=n, A_R_12=y, B_R_12=rev,
                w4_9=raster(w[4],9), w4_10=raster(w[4],10),
                readout_9=raster(wa,9), reciprocal_9=raster(wb,9),
                margin9_lower_units_1e_minus20=untere_schranke(rand(w[4],9)-rho),
                robust9=rand(w[4],9)>eps+rho,robust10=rand(w[4],10)>eps+rho,
                release_F3="0/0")

def run():
    if not __debug__:
        raise RuntimeError("Keine Python-Optimierung zulässig")
    records = {}
    for f in ("Referenz","Kollision","Zusatzreferenz"):
        cases = json.loads((OLD/"daten"/(f+".json")).read_bytes())
        assert not set(records).intersection(cases)
        records.update(cases)
    archive = {k:pruefen(v) for k,v in records.items()}
    assert len(archive)==31
    assert all(r["robust9"] and r["readout_9"]==r["reciprocal_9"]==r["w4_9"]
               and int(r["margin9_lower_units_1e_minus20"])>1822000000
               for r in archive.values())
    pairs = json.loads((HERE.parent/"pair"/"witness.json").read_bytes())
    other = {k:pruefen(v) for k,v in pairs.items()}
    assert len(other)==4
    for n in (25,26):
        x,y = [other[f"N{n}{s}"] for s in ("-","+")]
        assert x["w4_9"]==y["w4_9"] and x["w4_10"]!=y["w4_10"]
        assert all(v["robust10"] and not v["robust9"] for v in (x,y))
        # Konkreter zulässiger Störwert kann die 9er-Zelle wechseln.
        for s in (1,-1):
            key = f"N{n}"+("+" if s==1 else "-")
            w = Q(pairs[key]["X"][1][n+4])
            assert rand(w+s*e/h,9)>rho and rand(w,9)>rho
            assert raster(w+s*e/h,9)!=raster(w,9)
    return dict(archive=archive,pairs=other, bound=str(eps),
                h=str(h),d=str(d),relative_displacement_error=str(u),
                input_force_error=str(e),W=int(W))

if __name__=="__main__":
    data = json.dumps(run(),sort_keys=True,indent=2,ensure_ascii=False)+"\n"
    file = HERE/"eichung.json"
    if "--generate" in sys.argv:
        file.write_bytes(data.encode("utf-8"))
    else:
        assert file.read_bytes()==data.encode("utf-8")
    print("PASS 31 + 4 | w4, reziproke Sonde, Rundung und Freigabe von t3")
