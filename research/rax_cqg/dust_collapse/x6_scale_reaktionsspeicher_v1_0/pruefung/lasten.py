#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Intervallzertifikat für eine neue Spalte mit Vergangenheit J^-[18].

python3 -IBS lasten.py PFAD_ZU_QUELLEN [--zentren PFAD_ZU_ZENTREN_NEU]
Die alte Zertifizierung der 22 S1- und 30 A7-Zeitboxen ist Voraussetzung.
Das Programm liest ausschliesslich drei über SHA-256 gebundene Dateien.
Alle Intervallgrenzen werden ohne Gleitkommarechnung nach aussen gerundet.
"""
import argparse
import hashlib
import json
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

MODELL = "785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3"
ZEUGEN = "2047293cea1892d5f41bfb3bb67708f594993819d59d12d0f99ee2269cc78ce0"
NEU = "928e00471b51c38eb6644fe4f589e4fcda4a1a069703512084767b12fcd7ea84"
L = 10**78
STEP = L // 10**53
ACTIVE = (2, 15, 16, 17, 18, 20, "z")
ZERO = (F(0), F(0))
EXAMPLES = (F(1, 64), F(1, 32))


def check(value, msg):
    if not value:
        raise ValueError(msg)


def read(path, digest):
    data = Path(path).read_bytes()
    check(hashlib.sha256(data).hexdigest() == digest, "Eingabedatei verändert")
    return json.loads(data)


def scaled(x):
    m = F(x)*L
    check(m.denominator == 1, "Zeitgitter")
    return m.numerator


def boxes(root, zentren):
    old = read(root / "Zeugen.json", ZEUGEN)
    newer = read(zentren or root.parent / "Zentren_neu.json", NEU)
    for row in old:
        n = row["n"]
        t = [x*(L // 10**72) for x in row["center"][:n]]
        yield "S1_" + str(n) + "_" + row["d"], n, t, L // 10**64
    for name, row in sorted(newer.items()):
        n = int(name.split("_")[0])
        if name == "26_8.45_4_+1":
            check(F(row[n+6]) < -F(1, 10**58), "Negativkontrolle")
            continue
        yield "A7_" + name, n, [scaled(x) for x in row[:n]], L // 10**58


def kernel(model, n):
    E = set(map(tuple, model[str(n)]["E"]))
    past = {i: {a for a, b in E if b == i} for i in range(n)}
    check(all(a != b and past[a] < past[b] for a, b in E), "Strikte Ordnung")
    S = past[18] | {18}
    check(S == {0, 1, 2, 15, 16, 17, 18, 20}, "Vergangenheit")
    k = {i: sum((i, j) in E for j in S) for i in S}
    b = {i: (1, -9, 16, -8, 0)[min(v, 4)] for i, v in k.items()}
    check(b == {0: 0, 1: 0, 2: -8, 15: 16, 16: -9, 17: -9, 18: 1, 20: -9},
          "Koeffizienten")
    check(sum(b.values()) == -18, "Leitkoeffizient")
    links = {(i, j) for i, j in E if i in ACTIVE and j in ACTIVE and
             not any((i, k) in E for k in past[j])}
    check(links == {(2, 15), (15, 16), (16, 18), (17, 18), (20, 18)},
          "Direkte alte Verbindungen auf den aktiven Orten")
    check({i for i, v in k.items() if not v} == {18}, "Einziger Elternort")
    return E, b


def column(n, t, R, E, b):
    """t und R in Einheiten 1/L. Neues Ziel z mit T = t_18 + u."""
    check(all(t[j]-t[i] > 2*R for i, j in E), "Alte Zeitordnung")
    # Für i=18 ist der Abstand zu sich selbst exakt null.
    m = {i: t[18]-t[i] for i in b}
    e = {i: 0 if i == 18 else 2*R for i in b}
    B = sum(v*m[i] for i, v in b.items())
    eB = sum(abs(v)*e[i] for i, v in b.items())
    check(B+eB < 0, "Monotonie für u >= 0")
    check(all(m[i] >= e[i] for i in b), "Abstand")

    def poly(x):
        lo = hi = 19*L**2
        for i, v in b.items():
            a, c = v*(x+m[i]-e[i])**2, v*(x+m[i]+e[i])**2
            lo += min(a, c)
            hi += max(a, c)
        return lo, hi

    check(poly(0)[0] > 0 and poly(L)[1] < 0, "Existenz der Zielzeit")
    left, right = 0, L // STEP
    while right-left > 1:
        mid = (left+right)//2
        if poly(mid*STEP)[0] > 0:
            left = mid
        else:
            right = mid
    lo, hi = left*STEP, (right+1)*STEP
    check(0 < lo < hi and poly(lo)[0] > 0 and poly(hi)[1] < 0, "Wurzelklammer")
    r = {i: ZERO for i in range(n)}
    for i, v in b.items():
        vals = (F(v*(lo+m[i]-e[i]), L), F(v*(hi+m[i]+e[i]), L))
        r[i] = min(vals), max(vals)
    r["z"] = -sum(y for x, y in r.values()), -sum(x for x, y in r.values())
    check(tuple(i for i, (x, y) in r.items() if x*y > 0) == ACTIVE, "Träger")
    check(all(x*y > 0 or x == y == 0 for x, y in r.values()), "Vorzeichen")
    check(r["z"][0] > 0, "Reaktion am Ziel")
    Q = (sum(min(x*x, y*y) for x, y in r.values()),
         sum(max(x*x, y*y) for x, y in r.values()))

    # Gegenrechnung an rationalen Mittelpunkten, einschliesslich Gewichtszeile.
    # Am wahren Nullpunkt folgt das Zeitmoment 19 aus derselben Identität.
    T = t[18] + (lo+hi)//2
    a = {i: v*(T-t[i]) for i, v in b.items()}
    az = -sum(a.values())
    F0 = 19*L**2 + sum(v*(T-t[i])**2 for i, v in b.items())
    check(sum(t[i]*v for i, v in a.items())+T*az == 19*L**2-F0, "Zeitmoment")
    check(az**2 + 18*F0 == B**2+18*(19*L**2+sum(v*m[i]**2 for i, v in b.items())),
          "Diskriminante")
    return {"n": n, "t": [F(x, L) for x in t], "R": F(R, L),
            "T": (F(t[18]-R+lo, L), F(t[18]+R+hi, L)), "u": (F(lo, L), F(hi, L)),
            "r": r, "Q": Q}


def intervalle(quellen, zentren=None):
    root = Path(quellen)
    model = read(root / "Modell.json", MODELL)[0]
    graphs = {n: kernel(model, n) for n in (25, 26)}
    out = {name: column(n, t, R, *graphs[n]) for name, n, t, R in boxes(root, zentren)}
    check(len(out) == 52 and sum(k.startswith("S1_") for k in out) == 22,
          "Fallzahl")
    return out


def inverse(M):
    n = len(M)
    eye = [[F(i == j) for j in range(n)] for i in range(n)]
    rows = [row+e for row, e in zip(M, eye)]
    for j in range(n):
        k = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[k] = rows[k], rows[j]
        rows[j] = [x/rows[j][j] for x in rows[j]]
        for i in range(n):
            if i != j:
                rows[i] = [x-rows[i][j]*y for x, y in zip(rows[i], rows[j])]
    A = [row[n:] for row in rows]
    check([[sum(a*b for a, b in zip(row, col)) for col in zip(*M)]
           for row in A] == eye, "Inversenprobe")
    return A


def rank(data):
    keys = sorted(k for k in data if k.startswith("A7_25_") and k.endswith("_+1"))
    check(len(keys) == 6, "Rangzeugen")
    rows = [[data[k]["r"][i] for i in ACTIVE[1:]] for k in keys]
    M = [[(x+y)/2 for x, y in row] for row in rows]
    err = [sum((y-x)/2 for x, y in row) for row in rows]
    A = inverse(M)
    q = max(sum(abs(a)*e for a, e in zip(row, err)) for row in A)
    check(q < 1, "Rang der Pflichtzeilen")
    return keys, q


def hull(pairs):
    vals = list(pairs)
    return min(x for x, _ in vals), max(y for _, y in vals)


def decimal_out(x, up, places):
    y = F(x)*10**places
    z = -((-y.numerator)//y.denominator) if up else y.numerator//y.denominator
    a, b = divmod(abs(z), 10**places)
    return ("-" if z < 0 else "") + str(a) + "." + str(b).zfill(places)


def fmt(pair, factor=F(1), places=27):
    x, y = pair
    check(x <= y and factor > 0, "Ausgabeintervall")
    return [decimal_out(factor*x, False, places), decimal_out(factor*y, True, places)]


def network(r):
    """Teilbilanzen und rein rechnerische Darstellung auf dem Linkbaum."""
    def subtotal(S):
        return sum(r[i][0] for i in S), sum(r[i][1] for i in S)

    cuts = []
    for n in range(1, len(ACTIVE)):
        for S in combinations(ACTIVE, n):
            lo, hi = subtotal(S)
            check(lo*hi > 0, "Teilmenge mit möglicher Nullsumme")
            cuts.append(min(abs(lo), abs(hi)))
    check(len(cuts) == 126 and min(cuts) > F("0.1567876"), "Schnittschranke")
    edges = {2: 15, 15: 16, 16: 18, 17: 18, 20: 18, 18: "z"}
    flows = {}
    for i, j in edges.items():
        S = {i}
        for _ in range(len(edges)):
            S |= {a for a, b in edges.items() if b in S}
        flows[str(i)+"->"+str(j)] = fmt(subtotal(S))
    gap = r[15][0]*abs(EXAMPLES[1]-EXAMPLES[0])/2
    check(gap > F("0.27214945"), "Interventionsabstand")
    return {"Schnitte_gerichtet": len(cuts),
            "Teilbetrag_unten": decimal_out(min(cuts), False, 27),
            "Linkbeitraege_fuer_Last_pro_w": flows,
            "Fester_Ausgleich_Fehler_15_unten": decimal_out(gap, False, 27)}


def run(quellen, zentren=None):
    data = intervalle(quellen, zentren)
    keys, q = rank(data)
    r = {i: hull(v["r"][i] for v in data.values()) for i in ACTIVE}
    Q = hull(v["Q"] for v in data.values())
    width = max(y-x for x, y in r.values())
    check(width < F(62, 10**16), "Streuung")
    check(F("2028.2675016698008") < Q[0] < Q[1] < F("2028.2675016698016"), "Quadratsumme")
    summaries = {}
    for w in (F(1), *EXAMPLES):
        summaries[str(w)] = {
            "Last": {str(i): fmt(r[i], w) for i in ACTIVE},
            "Quadratsumme": fmt(Q, w*w),
            "Halbe_Quadratsumme": fmt(Q, w*w/2),
            "Zeitmoment": str(19*w)}
    return {
        "Boxen": len(data), "Normierung": "Spalte pro w. Der Faktor 1 ist kein neues Gewicht.",
        "Huelle": summaries,
        "Paarbilanz": network(r),
        "Maximale_Streuung_oben": decimal_out(width, True, 30),
        "Uebrige_Zeitzeilen_exakt_null":
            {str(n): sorted(set(range(n))-set(ACTIVE[:-1])) for n in (25, 26)},
        "Rang": {"Spalten": [str(i) for i in ACTIVE[1:]], "Zeilen": keys,
                 "q_oben": decimal_out(q, True, 25), "Wert": 6},
        "Einzelfaelle": {name: {"u": fmt(d["u"], places=53), "T": fmt(d["T"], places=53),
                               "Last_pro_w": {str(i): fmt(d["r"][i], places=53) for i in ACTIVE},
                               "Quadratsumme_pro_w2": fmt(d["Q"], places=53)}
                          for name, d in data.items()}}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("quellen", type=Path)
    p.add_argument("--zentren", type=Path)
    args = p.parse_args()
    print(json.dumps(run(args.quellen, args.zentren), indent=2, ensure_ascii=False))
