#!/usr/bin/env python3
"""Positives Erweiterungszertifikat im Fall S1, N26, d=2001/10^6.

python3 -IBS kompensation.py PFAD_ZU_QUELLEN
In PFAD_ZU_QUELLEN liegen die unveränderten Modell.json und Zeugen.json
aus dem S1-Kontrollweg, wie in S4 eingebettet. Die Zertifizierung der
alten Lösung mit Radius 10^-64 ist Voraussetzung (kontrollweg.py).
Hier wird über die ganze Zeitbox gerechnet, ohne die alten Gleichungen
erneut zu lösen. Die Startwerte in SUPPORT sind Suchhinweise.
"""
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

MODELL = "785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3"
ZEUGEN = "2047293cea1892d5f41bfb3bb67708f594993819d59d12d0f99ee2269cc78ce0"
BETA = (1, -9, 16, -8, 0)
U, RADIUS, GRID = 10**72, 10**8, 10**40

# Geordnete Liste der maximalen Vorgänger und Startwerte in Millionsteln.
SUPPORT = [
    ((15,), 4000259),
    ((4, 5), 4733721),
    ((16, 17), 6742589),
    ((16, 20), 6742589),
    ((4, 16), 4109241),
    ((5, 16), 4109241),
    ((5, 22), 13475059),
    ((4, 5, 6, 15, 20), 4997939),
    ((19, 22), 5177907),
    ((18, 21), 5337133),
    ((11, 17, 19, 20), 5716989),
    ((13, 17, 19, 20), 6190360),
    ((14, 19), 36191850),
    ((12, 16, 22), 6628097),
    ((4, 5, 6, 21), 6452683),
    ((11, 13, 23), 15478760),
    ((11, 13, 24), 15478760),
    ((12, 13, 18, 23), 7058524),
    ((10,), 32758066),
    ((7, 25), 8805140),
]


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def read(path, digest):
    data = Path(path).read_bytes()
    check(hashlib.sha256(data).hexdigest() == digest, "Eingabedatei verändert")
    return json.loads(data)


def order(model, n):
    V = set(range(n))
    I = sorted(V - {0, 1, 2, 8, 9, 10, n - 1})
    E = set(map(tuple, model[str(n)]["E"]))
    check(all(i in V and j in V and i != j for i, j in E), "Relation")
    past = {i: {j for j, k in E if k == i} for i in V}
    fut = {i: {j for k, j in E if k == i} for i in V}
    check(all(past[i] < past[j] for i, j in E), "Transitivität")
    return I, past, fut


def coefficients(S, fut):
    return {i: BETA[min(4, len(S & fut[i]))] for i in S}


def isolate(S, b, t, guess):
    """Einschluss einer Nullstelle in einem Rasterintervall von 10^-40."""
    step = U // GRID
    parent = max(t[i] for i in S) + RADIUS

    def sign(x):
        y = x * step
        check(y > parent, "Zeitordnung")
        lo = hi = 19 * U**2
        for i, a in b.items():
            v = a * (y - t[i] - RADIUS)**2
            w = a * (y - t[i] + RADIUS)**2
            lo += min(v, w)
            hi += max(v, w)
        check(lo > 0 or hi < 0, "Kein striktes Vorzeichen")
        return 1 if lo > 0 else -1

    left = (guess - 1) * (GRID // 10**6)
    right = (guess + 1) * (GRID // 10**6)
    s = sign(left)
    check(sign(right) == -s, "Keine Nullstellenklammer")
    while right - left > 1:
        mid = (left + right) // 2
        if sign(mid) == s:
            left = mid
        else:
            right = mid
    return Q(left + right, 2 * GRID)


def inverse(M):
    n = len(M)
    eye = [[Q(i == j) for j in range(n)] for i in range(n)]
    mat = [row + e for row, e in zip(M, eye)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if mat[i][j]), None)
        check(pivot is not None, "Singuläre Matrix")
        mat[j], mat[pivot] = mat[pivot], mat[j]
        a = mat[j][j]
        mat[j] = [x / a for x in mat[j]]
        for i in range(n):
            if i != j and mat[i][j]:
                a = mat[i][j]
                mat[i] = [x - a * y for x, y in zip(mat[i], mat[j])]
    A = [row[n:] for row in mat]
    check([[sum(x*y for x, y in zip(row, col)) for col in zip(*M)]
           for row in A] == eye, "Inversenprobe")
    return A


def basis(quellen):
    """Gibt rationale Mittelpunkte und Fehlergrenzen, intern Mengen und Q."""
    root = Path(quellen)
    model = read(root / "Modell.json", MODELL)[0]
    cases = read(root / "Zeugen.json", ZEUGEN)
    n = 26
    I, past, fut = order(model, n)
    rows = [row for row in cases if row["n"] == n and row["d"] == "2001/1000000"]
    check(len(rows) == 1 and len(I)+1 == len(SUPPORT) == 20, "Fallauswahl")
    ctr = rows[0]["center"][:n]
    t = [Q(v, U) for v in ctr]
    R, r = Q(RADIUS, U), Q(1, 2 * GRID)
    S, b, T = [], [], []
    for top, guess in SUPPORT:
        ideal = set(top).union(*(past[j] for j in top))
        check(set(top) == {j for j in ideal if not (fut[j] & ideal)}, "Erzeuger")
        check(all(past[j] <= ideal for j in ideal), "Ideal")
        check(ideal != past[18], "Zusätzlicher Leser mit gleicher Vergangenheit")
        S.append(ideal)
        b.append(coefficients(ideal, fut))
        T.append(isolate(ideal, b[-1], ctr, guess))
    M = [[a.get(i, 0) * (x - t[i]) for a, x in zip(b, T)] for i in I]
    M.append([Q(1)] * len(T))
    err = [(r + R)*sum(abs(a.get(i, 0)) for a in b) for i in I] + [Q(0)]
    A = inverse(M)
    q = max(sum(abs(y) * e for y, e in zip(row, err)) for row in A)
    check(q < 1, "Perturbation zu gross")
    w = [row[-1] for row in A]
    dw = q * max(map(abs, w)) / (1-q)
    check(min(w) > dw and max(w) + dw < 1, "Gewichte")
    h = [sum(a[i]*(x - t[i]) for i in a) for a, x in zip(b, T)]
    dh = [(r + R)*sum(abs(v) for v in a.values()) for a in b]
    check(all(abs(y) > e for y, e in zip(h, dh)), "Neue Reaktion")
    return dict(I=I, M=M, A=A, err=err, q=q, w=w, dw=dw, t=t, R=R,
                T=T, r=r, b=b, S=S, past=past, fut=fut, h=h, dh=dh)


def decimal_out(x, places, up):
    """Dezimale Darstellung mit gerichteter Rundung, ausschliesslich rational."""
    y = Q(x) * 10**places
    z = -((-y.numerator) // y.denominator) if up else y.numerator // y.denominator
    a, b = divmod(abs(z), 10**places)
    return ("-" if z < 0 else "") + str(a) + "." + str(b).zfill(places)


def bounds(x, e, places=24):
    return [decimal_out(x-e, places, False), decimal_out(x+e, places, True)]


def run(quellen):
    d = basis(quellen)
    T, w, b, S = (d[key] for key in ("T", "w", "b", "S"))
    t, R, r, dw = (d[key] for key in ("t", "R", "r", "dw"))
    check(d["q"] < Q(261, 10**38) and dw < Q(246, 10**38), "Fehlerschranken")
    check(min(w)-dw > Q(345, 10**11) and max(w)+dw < Q(942, 1000), "Gewichtsbereich")
    check(d["fut"][18] == {7, 8, 9, 10}, "Zukunft von 18")
    check([(i+1, b[i][18]) for i, ideal in enumerate(S) if 18 in ideal]
          == [(10, 1), (18, 1), (19, 0), (20, -9)], "Leser")
    check({i for i, ideal in enumerate(S) if 7 in ideal or 25 in ideal}
          == {18, 19}, "Randtypen")
    check(T[19]+r < t[10]-R, "Zeitgrenze")
    new = []
    for j, (m, g, h, dh) in enumerate(zip(T, w, d["h"], d["dh"])):
        J = -g*h
        eJ = abs(h)*dw + (g+dw)*dh
        check(abs(J)-eJ > Q(35, 10**10), "Reaktionsabstand")
        new.append({"spalte": j+1, "max": list(SUPPORT[j][0]),
                    "vergangenheit": sorted(S[j]), "beta_18": b[j].get(18, 0),
                    "zeit": bounds(m, r, 40), "gewicht": bounds(g, dw),
                    "F_halbe_ableitung": bounds(h, dh), "J_neu": bounds(J, eJ)})
    boundary = {}
    for i in sorted(set(range(26))-set(d["I"])):
        J = sum(g*a.get(i, 0)*(m-t[i]) for g, a, m in zip(w, b, T))
        eJ = sum(abs(a.get(i, 0)) * (dw*abs(m-t[i]) + (g+dw)*(r+R))
                 for g, a, m in zip(w, b, T))
        check(abs(J) > eJ, "Alte Randreaktion")
        boundary[str(i)] = bounds(J, eJ)
    return {"fall": "S1_26_2001/1000000", "zeitbox_alt_radius": "1e-64",
            "alte_innere_zeilen": d["I"], "letzte_zeile": "Summe der Gewichte = 1",
            "rang_ergaenzt": 20, "q_oben": decimal_out(d["q"], 42, True),
            "gewichtsfehler_oben": decimal_out(dw, 42, True),
            "delta_J_Rand_alt": boundary, "neu": new}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("quellen", type=Path)
    print(json.dumps(run(parser.parse_args().quellen), indent=2, ensure_ascii=False))
