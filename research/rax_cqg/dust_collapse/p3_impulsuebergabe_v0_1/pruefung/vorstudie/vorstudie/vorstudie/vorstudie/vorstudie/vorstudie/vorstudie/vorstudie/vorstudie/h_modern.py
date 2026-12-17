# SPDX-License-Identifier: Apache-2.0
"""Rohbilanzen und Fenster auf den Zuständen aus #547. Keine Massenannahme."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import floor, ceil
from multiprocessing import Pool
from pathlib import Path
import json, sys

if not __debug__:
    raise SystemExit("Assertions erforderlich")
ROOT = Path(__file__).resolve().parent / "vorstudie"
sys.path.insert(0, str(ROOT))
from modellversuch import inputs, Versuch, RAD
from raster import settings

DATA = json.loads((ROOT / "leser/struktur.json").read_text())
PICK = tuple(json.loads((ROOT / "daten/Kandidat.json").read_text())["L"])
SCALE = 10**15
LOADS = (2048, 2042, 2054, 2051)

@lru_cache(None)
def model(n):
    edges = [(i,j,F(c)) for i,j,c in DATA[str(n)]]
    order = {(i,j) for i,j,c in edges}
    for k in range(n):
        order |= {(i,j) for i,v in order for w,j in order if v == w == k}
    assert len(order) == {25:190, 26:205}[n] and not any((i,i) in order for i in range(n))
    def cut(future):
        assert all(j in future for i,j in order if i in future)
        return [(i,j,-c) for i,j,c in edges if j in future and i not in future]
    positive = sorted(set(range(n)) - set(DATA['Z']))
    assert (18,19) not in order and (19,18) not in order
    assert all((i,j) in order for i in (18,19) for j in range(7,11))
    assert all((21,j) not in order for j in range(7,11))
    return positive, order, cut({9,10}), cut({10})

def measure(n,x,r):
    positive, order, U, V = model(n)
    assert all(x[n+i] > r for i in positive)
    assert all(x[n+i] == 0 for i in DATA['Z'])
    den = x[7] - x[3]
    assert den > 2*r
    locations = []
    for i in positive:
        # 32(ti−t3)−m(t7−t3) hat Fehlerradius höchstens 64r.
        q = 32*(x[i]-x[3])
        if q-15*den >= 64*r and q-17*den <= -64*r:
            locations.append(i)
        else:
            assert q-15*den < -64*r or q-17*den > 64*r
    assert locations == [18,19]
    reach = [i for i in locations if all((i,j) in order for j in range(7,11))]
    # Für eine Zukunftsmenge ist die Summe der Rohbilanzen minus der
    # einlaufende rohe Strom. Interne Terme fallen exakt weg.
    def flux(edges):
        low = high = F(0)
        for i,j,c in edges:
            d = x[j]-x[i]
            w = x[n+j]
            assert d > 2*r and w > r
            a = c*(d-2*r)*(w-r)
            b = c*(d+2*r)*(w+r)
            low += min(a,b)
            high += max(a,b)
        return low, high
    bounds = {"b9_plus_b10": flux(U), "b10": flux(V)}
    assert bounds["b9_plus_b10"][1] < 0 < bounds["b10"][0]
    for i in (18,19,21):
        d = x[i]-x[3]
        assert d > 2*r
        bounds["x"+str(i)] = ((d-2*r)/(den+2*r), (d+2*r)/(den-2*r))
    return (n, locations, reach,
            {k:(floor(a*SCALE),ceil(b*SCALE)) for k,(a,b) in bounds.items()})

def spring(job):
    key,W = job
    q = Versuch(key,W)
    grid = settings(W)
    assert len(grid) == len(set(grid)) == 104 and PICK in grid
    rows = []
    for pair in grid:
        x,_,_ = q.state(pair)
        row = measure(q.n,x,RAD)
        rows.append(row)
        if pair == PICK:
            selected = row
    return selected, rows

def summarize(rows):
    bounds = {k:[min(r[3][k][0] for r in rows),max(r[3][k][1] for r in rows)]
              for k in rows[0][3]}
    return dict(anzahl=len(rows), nach_ordnung=Counter(str(r[0]) for r in rows),
                fenster_21=sum(21 in r[1] for r in rows),
                positive_im_fenster=Counter(str(i) for r in rows for i in r[1]),
                mit_weg_zu_7_bis_10=sum(bool(r[2]) for r in rows),
                erreicht_7_bis_10=Counter(str(i) for r in rows for i in r[2]),
                grenzen=bounds)

def run(jobs=4):
    rigid = [measure(n,list(map(F,x)),r)
             for n,X,_,r,_,_ in inputs().values() for _,x in zip(LOADS,X,strict=True)]
    with Pool(jobs) as pool:
        result = pool.map(spring,[(k,W) for W in (2042,2054) for k in sorted(inputs())],chunksize=2)
    chosen = [r for r,_ in result]
    springs = [r for _,rows in result for r in rows]
    assert (len(rigid),len(chosen),len(springs)) == (252,126,13104)
    return dict(grenzen_faktor="1e-15",fenster=["15/32","17/32"],
                eingespannt=summarize(rigid), auswahl=summarize(chosen),
                alle_federn_inkl_auswahl=summarize(springs), auswahl_federn=PICK)

if __name__ == "__main__":
    print(json.dumps(run(int(sys.argv[1]) if len(sys.argv)>1 else 4),indent=2,sort_keys=True))
