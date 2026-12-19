# SPDX-License-Identifier: Apache-2.0
"""Lokale Vorwärtsgesetze und die 30 zertifizierten A7-Boxen.

Die Existenz der Lösungen ist die Aussage des mitgelieferten Basisprüfers.
Hier werden die Feldprojektionen mit exakten Brüchen getrennt. Die zehn
Randaufgaben sind keine Stichprobe aus einer Wahrscheinlichkeitsverteilung.

Für jede Klasse identischer exogener Eingaben sei Q das gemeinsame Gesetz
des vor einer unabhängigen Randwahl gebildeten Feldes. Bei m paarweise
disjunkten Trefferbereichen S_i gilt Summe Q(S_i) <= 1. Daher ist der
schlechteste Erfolg höchstens 1/m. Ist jede Sollverteilung auf ihrem S_i
konzentriert, ist der grösste TV-Fehler mindestens 1-1/m. Für den einzelnen
projizierten Wert sind beide Grenzen durch gleichmässige Mischung erreichbar.
Das konstruiert keine stationäre Lösung durch lokale Dynamik.
"""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Ohne -O starten.")

BASE = Path(__file__).resolve().parent / "basis"
R = Q("1e-58")
HASHES = {
    "Zentren_neu.json": "928e00471b51c38eb6644fe4f589e4fcda4a1a069703512084767b12fcd7ea84",
    "Zweige.json": "7d83a1017329efb3e611a4f76e2b59d2f89b91bb7153cbd5f8569e72a2517c7d",
    "quellen/Modell.json": "785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3",
}


def read(name):
    raw = (BASE / name).read_bytes()
    assert sha256(raw).hexdigest() == HASHES[name]
    return json.loads(raw)


def rounded(v, up=False, digits=14):
    """Gerichtete Rundung zum Anzeigen. Alle Entscheidungen erfolgen vorher."""
    if not v:
        return "0"
    if v < 0:
        return "-" + rounded(-v, not up, digits)
    order = len(str(v.numerator)) - len(str(v.denominator))
    if v < Q(10)**order:
        order -= 1
    unit = Q(10)**(order-digits+1)
    z = -((-v)//unit) if up else v//unit
    assert (z*unit >= v) if up else (z*unit <= v)
    if z == 10**digits:
        z //= 10
        order += 1
    s = str(z)
    return s[0] + "." + s[1:] + "e" + str(order)


def shown(interval, digits=14):
    low, high = interval
    assert low <= high
    return [rounded(low, digits=digits), rounded(high, True, digits)]


def orders(graphs):
    for n in (25, 26):
        e = set(map(tuple, graphs[str(n)]["E"]))
        past = {j: {a for a, b in e if b == j} for j in range(n)}
        assert all(i != j and past[i] < past[j] for i, j in e)
        assert past[3] == past[15] == {0, 1, 2}
        assert past[16] == {0, 1, 2, 15}
        assert past[17] == past[20] == {0}
        assert past[18] == {0, 1, 2, 15, 16, 17, 20}
        assert {j for j in range(n) if past[j] == past[16]} == {16}
        assert all({3, 15, 16, 17, 20} <= past[j] for j in (8, 9, 10, n-1))
        assert 18 not in past[n-1] and n-1 not in past[18]
        assert (3, 18) not in e and (18, 3) not in e


def inputs():
    graphs, table = read("quellen/Modell.json")
    orders(graphs)
    tau = list(map(Q, table["H"]["32"]))
    assert tau[1] == tau[2] == Q(39, 8)
    centers, cases = read("Zentren_neu.json"), read("Zweige.json")
    assert set(centers) == {a["id"] for a in cases} and len(cases) == len(centers) == 31
    groups = {}
    for a in cases:
        n, mode, s = a["N"], a["mode"], a["s"]
        assert n in (25, 26) and s in (-1, 0, 1) and mode in (4, 7)
        v = list(map(Q, centers[a["id"]]))
        t, w, p = v[:n], v[n:2*n], v[2*n:]
        assert len(v) == 2*n+4
        if not a["valid"]:
            assert a["id"] == "26_8.45_4_+1" and w[6]+R < 0
            continue
        assert Q(a["q_max"]) < 1 and Q(a["e_max"])+Q(a["q_max"])*R < R
        edge = tuple(map(Q, a["edge"]))
        assert mode == len(edge) and edge[:4] == (t[8], t[9], t[10], t[-1])
        assert edge[:3] == (Q("8.55"), 12, Q("22.5"))
        assert t[:3] == [0, 1, 2+Q(32, 2**21)] and w[:4] == [Q(1, 8)]*4
        assert all(w[j] == 0 for j in (15, 17, 20, 22))
        if mode == 4:
            assert p[0] == p[3] == p[1]+p[2] == 0
            assert t[15] == tau[0] and t[17]+t[20] == 2*tau[1]
        else:
            assert edge[4:] == tuple(w[8:11])
        if s:
            assert s*(p[2]-p[1]) > Q("1.99e-14")+2*R
        else:
            assert p[2] == p[1] and t[20] == t[17]
        key = (n, mode, edge[3])
        br = groups.setdefault(key, {})
        assert s not in br
        br[s] = (a["id"], edge, dict(
            w16=w[16], t3=t[3], P_abs=abs(p[2]-p[1]),
            Paarmittel=(t[17]+t[20])/2, t15=t[15]))
    assert len(groups) == 10
    assert len({br[0][1][4:] for (n, k, te), br in groups.items() if k == 7}) == 5
    return groups


def projections(groups):
    proofs, boxes = [], {}
    for key, br in sorted(groups.items()):
        n, mode, te = key
        assert set(br) == {-1, 0, 1} and len({val[1] for val in br.values()}) == 1
        neutral, split = br[0][2], br[1][2]
        assert split == br[-1][2]
        # Äussere Hülle beider Klassen. Sie erlaubt beliebige Mischungen.
        bounds = {f: (min(val, split[f])-R, max(val, split[f])+R)
                  for f, val in neutral.items() if f != "P_abs"}
        # Nur für eine ausdrücklich verlangte Aufspaltung verwenden.
        bounds["P_abs_aktiv"] = (split["P_abs"]-2*R, split["P_abs"]+2*R)
        boxes[key] = bounds
        dw = neutral["w16"]-split["w16"]
        dt = neutral["t3"]-split["t3"]
        assert dw-2*R > Q("1.62e-34") and dw+2*R < Q("1.19e-33")
        assert abs(dt)-2*R > Q("7e-49") and (dt < 0) == (mode == 4)
        proofs.append(dict(
            N=n, Modus=mode, t_T=br[0][0].split("_")[1],
            Boxen=[br[s][0] for s in (0, 1, -1)],
            w16_neutral_minus_aktiv=shown((dw-2*R, dw+2*R)),
            t3_neutral_minus_aktiv=shown((dt-2*R, dt+2*R)),
            Intervalle={k: shown(x, 24) for k, x in bounds.items()}))
    return boxes, proofs


def check_class(boxes, keys, tolerance):
    """Sicherer Mindestabstand zwischen Randaufgaben vor Anzeigerundung."""
    assert len(keys) > 1
    fields = ["w16", "t3", "P_abs_aktiv"]
    if all(k[1] == 7 for k in keys):
        fields += ["Paarmittel", "t15"]
    gaps, radius = {}, {}
    for f in fields:
        intervals = sorted(boxes[k][f] for k in keys)
        d = min(c-b for (_, b), (c, _) in combinations(intervals, 2))
        assert d > 0
        gaps[f] = rounded(d)
        # Dreiecksungleichung für die äussersten Intervalle. Gilt auch
        # für den grössten erwarteten Fehler einer Zufallsvorhersage.
        radius[f] = rounded((intervals[-1][0]-intervals[0][1])/2)
        if f == "w16":
            assert d > 2*tolerance
    m = len(keys)
    return dict(
        Randaufgaben=m, N=sorted({k[0] for k in keys}),
        Modus=sorted({k[1] for k in keys}),
        Abstand_mindestens=gaps, Worst_Case_Erwartungsfehler_mindestens=radius,
        w16_zusaetzliche_Toleranz=rounded(tolerance),
        kleinster_Erfolg_hoechstens=str(Q(1, m)),
        groesster_TV_Fehler_mindestens=str(1-Q(1, m)))


def run():
    boxes, facts = projections(inputs())
    tests = {}
    for name, indices, tol in (
            ("N_und_Modus", (0, 1), "1e-4"),
            ("nur_Modus", (1,), "1e-5"),
            ("nur_N", (0,), "1e-12"),
            ("weder_N_noch_Modus", (), "1e-12")):
        partitions = {}
        for key in sorted(boxes):
            partitions.setdefault(tuple(key[i] for i in indices), []).append(key)
        tests[name] = [check_class(boxes, keys, Q(tol)) for keys in partitions.values()]
    assert [c["Randaufgaben"] for c in tests["N_und_Modus"]] == [3, 3, 2, 2]
    return {
        "Quelle": HASHES, "Boxradius": "1e-58", "zulaessige_Boxen": 30,
        "Annahme": "Gleiches Gesetz des frühen Feldes innerhalb jeder Eingabeklasse. "
                   "Die spätere Randwahl ist unabhängig von den Zufallsquellen.",
        "Ziel": "Eine der drei zertifizierten Boxen der jeweiligen Randaufgabe. "
                "Die Projektion P_abs_aktiv betrifft nur die zwei äusseren Boxen. "
                "Bei freier Neutralwahl lässt allein der Impulsbetrag immer null zu.",
        "Koordinaten": "16 liegt vor Leser und Endereignis. 3 liegt vor dem Endereignis. "
                       "18 und Endereignis sind unvergleichbar.",
        "Grenzen": "Modus 4 ändert nur die Endzeit, Modus 7 zusätzlich drei Ausgangsgewichte. "
                   "Vorab mitgeteilte Randdaten oder früh verfügbare Randreaktionen "
                   "können die Eingabeklassen unterscheiden. Andere Lösungen bleiben offen.",
        "Tests": tests, "Projektionen": facts,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False, sort_keys=True))
