#!/usr/bin/env python3
"""Klassenentscheid über 22 alte S1- und 30 neuere A7-Zeitboxen.

python3 -IBS klassifikation.py PFAD_ZU_QUELLEN
PFAD_ZU_QUELLEN enthält Modell.json, Zeugen.json, kontrollweg.py.
Zentren_neu.json liegt standardmässig eine Ebene höher.
"""
import argparse
import json
import runpy
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path

BASE = runpy.run_path(str(Path(__file__).with_name("kompensation.py")))
read, check, order = (BASE[x] for x in ("read", "check", "order"))
NEU = "928e00471b51c38eb6644fe4f589e4fcda4a1a069703512084767b12fcd7ea84"
KONTROLLE = "0b35b9d5c96f305adfa9c87b3e847d5807546da6c6f96394d0759ac12afa6f85"
L = 10**78


def s1_kontrolle(root, cases, model, table):
    """Originale S1-Routinen, Eingaben direkt statt aus einem Unterarchiv."""
    path = root / "kontrollweg.py"
    check(sha256(path.read_bytes()).hexdigest() == KONTROLLE, "S1-Prüfer verändert")
    k = runpy.run_path(str(path))
    check(k["R"] == Q(1, 10**64), "Radius")
    tau = list(map(Q, table["H"]["32"]))
    c = {n: k["kopplungen"](n, model[str(n)]["E"]) for n in (25, 26)}
    certs = [k["fall"](row, c[row["n"]], tau) for row in cases]
    check(len(certs) == 22, "Anzahl S1")
    for d in certs:
        check(d["e"] < Q(5, 10**73) and d["q"] < Q(8, 10**47), "S1-Kontraktion")
    return {"anzahl": len(certs), "radius": "1e-64",
            "e_kleiner": "5e-73", "q_kleiner": "8e-47"}


def boxes(cases, newer):
    for row in cases:
        n = row["n"]
        yield "S1_" + str(n) + "_" + row["d"], n, [
            x * (L // BASE["U"]) for x in row["center"][:n]
        ], L // 10**64
    for name, ctr in sorted(newer.items()):
        if name == "26_8.45_4_+1":
            check(Q(ctr[26+6]) < -Q(1, 10**58), "Negativkontrolle")
            continue
        n = int(name.split("_")[0])
        times = [Q(s)*L for s in ctr[:n]]
        check(all(x.denominator == 1 for x in times), "Raster")
        yield "A7_" + name, n, [x.numerator for x in times], L // 10**58


def ideals(model, n):
    I, past, fut = order(model, n)
    J = {frozenset()}
    for i in sorted(past, key=lambda j: len(past[j])):
        J |= {S | {i} for S in J if S >= past[i]}
    check(len(J) == {25: 470, 26: 506}[n], "Ideale")
    check(fut[7] == {8, 9, 10}, "Zukunft von 7")
    out = []
    for S in sorted(J, key=lambda s: (len(s), sorted(s))):
        if not S:
            continue
        check(all(past[i] <= S for i in S), "Kein Ideal")
        mx = tuple(sorted(i for i in S if not (fut[i] & S)))
        b = {i: a for i, a in BASE["coefficients"](S, fut).items() if a}
        if 7 in S or n-1 in S:
            check(7 not in S or b[7] != 0, "Tiefe von 7")
        else:
            check(all(fut[i] & S <= set(I) for i in S & set(I)), "Maximalität")
            if not S & set(I):
                check(S in [{0}, {0, 1}, {0, 1, 2}], "Anfangsbereich")
        out.append((S, mx, b))
    return out


def roots(t, R, S, b):
    """Taylor-Koeffizienten um das Maximum, in Einheiten 1/L.

    D ist ein Viertel der Diskriminante. Rückgabe n_pos = Anzahl der
    Nullstellen strikt oberhalb des maximalen Vorgängers, ggf. unbekannt.
    """
    m = max(t[i] for i in S)
    A = sum(b.values())
    B = sum(v*(m-t[i]) for i, v in b.items())
    C = 19*L**2 + sum(v*(m-t[i])**2 for i, v in b.items())
    eB = 2*R * sum(abs(v) for v in b.values())
    eC = 4*R * sum(abs(v)*(m-t[i]+R) for i, v in b.items())
    D = B**2 - A*C
    eD = eB*(2*abs(B)+eB) + abs(A)*eC
    check(abs(D) > eD, "Keine Trennung von D und Null")
    if D < 0:
        count = 0
    elif abs(C) <= eC:
        count = None
    elif not A:
        check(abs(B) > eB, "Lineare Wurzel")
        count = int(B*C < 0)
    elif A*C < 0:
        count = 1
    else:
        check(abs(B) > eB, "Vorzeichen B")
        count = 2 * int(A*B < 0)
    return count, abs(D)-eD


def run(quellen, zentren=None, pruefe_s1=True):
    root = Path(quellen)
    cases = read(root / "Zeugen.json", BASE["ZEUGEN"])
    model, table = read(root / "Modell.json", BASE["MODELL"])
    newer = read(zentren or root.parent / "Zentren_neu.json", NEU)
    old = s1_kontrolle(root, cases, model, table) if pruefe_s1 else None
    panels = {n: ideals(model, n) for n in (25, 26)}
    data = {}
    details = []
    exception = "S1_26_2001/1000000"
    count_D, border = 0, 0
    dmin = None
    for name, n, t, R in boxes(cases, newer):
        hits = []
        for S, mx, b in panels[n]:
            count, sep = roots(t, R, S, b)
            dmin = sep if dmin is None else min(dmin, sep)
            count_D += 1
            check(count is not None, "Wurzel am Rand unklar")
            if name == exception:
                details.append({"max": list(mx), "anzahl": count,
                                "beta7": b.get(7, 0), "beta25": b.get(25, 0)})
            if 7 in S or n-1 in S:
                border += 1
                if count:
                    hits.append({"max": list(mx), "anzahl": count, "beta7": b.get(7, 0)})
            if mx in [(0,), (1,), (2,)]:
                check(count == int(mx == (1,)), "Anfangswurzel")
        data[name] = hits
    check(len(data) == 52 and count_D == 25216, "Fallzahl")
    check(Q(dmin, L**2) > Q(397, 1000), "Diskriminantenabstand")
    check(sum(x["anzahl"] == 1 for x in details) == 112
          and sum(x["anzahl"] == 2 for x in details) == 3, "Spaltenzahl")
    for name, hits in data.items():
        expected = []
        if name == exception:
            expected.append({"max": [10], "anzahl": 1, "beta7": -8})
        if "_26_" in name:
            expected.append({"max": [7, 25], "anzahl": 1, "beta7": 1})
        if name in ("S1_25_2099/1000000", "S1_25_1971/1000000"):
            expected.append({"max": [9, 24], "anzahl": 1, "beta7": 16})
        check(hits == expected, "Sondertypen")
    exceptions = [k for k, Ls in data.items() if any(h["beta7"] <= 0 for h in Ls)]
    check(exceptions == [exception], "Ausnahmen")
    return {"S1_kontrolle": old, "boxen": len(data), "nichtleere_ideale_mit_D_ungleich_null": count_D,
            "untergrenze_abs_D": BASE["decimal_out"](Q(dmin, L**2), 24, False),
            "ausnahmefall_ideale_mit_einer_oder_zwei_Wurzeln": [112, 3],
            "ausnahmefall_7_oder_25": [x for x in details if x["beta7"] or x["beta25"]],
            "untersuchte_Ideale_mit_7_oder_Endort": border,
            "ausnahmen_vom_Ausschluss": exceptions,
            "zulaessige_Wurzeltypen_mit_7_oder_Endort": data}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("quellen", type=Path)
    ap.add_argument("--zentren", type=Path)
    args = ap.parse_args()
    print(json.dumps(run(args.quellen, args.zentren), indent=2, ensure_ascii=False))
