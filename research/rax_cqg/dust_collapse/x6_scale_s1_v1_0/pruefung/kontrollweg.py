# SPDX-License-Identifier: Apache-2.0
"""S1. Unabhängige rationale Kontrolle der 22 stationären A7-Beispiele.

Aufruf mit python3 -IBS kontrollweg.py X6_Autonomie_7
Liest nur Zeugen.json und Modell.json aus dem eingebetteten Archiv.
Die Argumente des Polynoms sind der Reihe nach alle t, alle w und die vier π.
"""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from math import gcd, lcm, prod
import json
from pathlib import Path
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Für die Prüfung müssen assert-Anweisungen aktiv sein.")

ZEUGEN = "2047293cea1892d5f41bfb3bb67708f594993819d59d12d0f99ee2269cc78ce0"
MODELL = "785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3"
A, Z = (0, 1, 2), (15, 17, 20, 22)
S, EPS, R = 2**21, Q(1, 10**11), Q(1, 10**64)


def lade(ordner):
    root = Path(ordner)
    raw = (root / "Zeugen.json").read_bytes()
    assert sha256(raw).hexdigest() == ZEUGEN
    with ZipFile(root / "X6_Anfangsreaktionen_Pruefpaket.zip") as z:
        m = z.read("X6_Anfangsreaktionen/Modell.json")
    assert sha256(m).hexdigest() == MODELL
    modelle, tabelle = json.loads(m)
    faelle = json.loads(raw)
    soll = {1901: 36, 2099: 63, **{k: 48 for k in range(1941, 2022, 10)}}
    assert len(faelle) == 22
    assert {(a["n"], Q(a["d"]), Q(a["x"])) for a in faelle} == {
        (n, Q(k, 10**6), Q(v, 1000)) for k, v in soll.items() for n in (25, 26)}
    tau = list(map(Q, tabelle["H"]["32"]))
    assert len(tau) == 4 and tau[1] == tau[2]
    return faelle, modelle, tau


def kopplungen(n, paare):
    vor = [set() for _ in range(n)]
    nach = [set() for _ in range(n)]
    for i, j in paare:
        assert 0 <= i < n and 0 <= j < n and i != j and i not in vor[j]
        vor[j].add(i)
        nach[i].add(j)
    assert len(paare) == {25: 190, 26: 205}[n]
    c = {}
    for i, j in paare:
        assert vor[i] < vor[j] and nach[j] < nach[i]  # Transitivität
        r = len(nach[i] & vor[j])
        c[i, j] = Q((1, -9, 16, -8, 0)[min(4, r)])
    for e in [(15, 16), (16, 18), (17, 18), (18, 7)]:
        c[e] -= EPS
    c[22, 7] -= Q(89, 8)
    c[22, 21] += Q(19969, 256)
    return c


def wirkung(n, c, tau, W, K):
    """Polynom in t, w und π ohne die feldunabhängige Geometriekonstante."""
    poly = defaultdict(Q)

    def plus(a, *indizes):
        poly[tuple(sorted(indizes))] += a

    for j in range(n):
        plus(Q(-19, 2), n+j)
    for (i, j), a in c.items():
        plus(-a/2, i, i, n+j)
        plus(a, i, j, n+j)
        plus(-a/2, j, j, n+j)
    for i, h in [(3, Q(19, 6)), (7, Q(7))]:
        plus(Q(-S, 2), i, i)
        plus(S*h, i)
        plus(-S*h*h/2)
    plus(W-2048, 3)
    for j, z in enumerate(Z, 2*n):
        plus(-1, j, z)
        plus(tau[j-2*n], j)
        plus(Q(1, 2*K), j, j)
        for k in range(2*n, 2*n+4):
            plus(Q(1, 2*K), j, k)
    return poly


def ableiten(poly, x):
    """Wert, Gradient, Hesse-Matrix und absolute Zeilensummen der dritten Ableitung."""
    m = len(x)
    wert = Q(0)
    g, L = [Q(0)]*m, [Q(0)]*m
    H = [[Q(0)]*m for _ in x]
    for ids, a in poly.items():
        assert len(ids) <= 3
        wert += a*prod(x[i] for i in ids)
        for k, i in enumerate(ids):
            rest = ids[:k] + ids[k+1:]
            g[i] += a*prod(x[j] for j in rest)
            for h, j in enumerate(rest):
                if len(rest) == 1:
                    H[i][j] += a
                else:
                    H[i][j] += a*x[rest[1-h]]
                    L[i] += abs(a)
    assert H == list(map(list, zip(*H)))
    return wert, g, H, L


def direkt(n, x, tau, W, K, c, wert, g):
    """Andere Rechnung über unentwickelte Differenzen und Kantensummen."""
    t, w, pi = x[:n], x[n:2*n], x[2*n:]
    F, J = [Q(19)]*n, [Q(0)]*n
    for (i, j), a in c.items():
        delta = t[j]-t[i]
        assert delta > 2*R
        F[j] += a*delta**2
        fluss = w[j]*a*delta
        J[i] += fluss
        J[j] -= fluss
    arbeit = sum(y*f for y, f in zip(w, F))
    assert sum(J) == 0
    assert sum(z*b for z, b in zip(t, J)) == 19*sum(w)-arbeit
    u, v = t[3]-Q(19, 6), t[7]-7
    steller = -S*(u*u+v*v)/2+(W-2048)*t[3]
    dz = [t[z]-a for z, a in zip(Z, tau)]
    quelle = -sum(b*a for b, a in zip(pi, dz))
    quelle += (sum(b*b for b in pi)+sum(pi)**2)/(2*K)
    assert wert == -arbeit/2+steller+quelle
    soll = [Q(0)]*n
    soll[3], soll[7] = S*u-(W-2048), S*v
    for z, b in zip(Z, pi):
        soll[z] = b
    assert g[:n] == [J[i]-soll[i] for i in range(n)]
    assert g[n:2*n] == [-f/2 for f in F]
    assert g[2*n:] == [(b+sum(pi))/K-a for b, a in zip(pi, dz)]
    return F, J


def inverse_zeilen(matrix):
    """Exakte Gauss-Jordan-Elimination, jeder Zeilennenner separat."""
    m = len(matrix)
    rows = []
    for i, zeile in enumerate(matrix):
        d = lcm(*(u.denominator for u in zeile))
        rows.append([u.numerator*(d//u.denominator) for u in zeile]
                    + [d*int(j == i) for j in range(m)])
    for j in range(m):
        k = next(i for i in range(j, m) if rows[i][j])
        rows[j], rows[k] = rows[k], rows[j]
        pivot = rows[j]
        for i, row in enumerate(rows):
            if i == j or not row[j]:
                continue
            h = gcd(pivot[j], row[j])
            a, b = pivot[j]//h, row[j]//h
            tmp = [a*r-b*s for r, s in zip(row, pivot)]
            h = gcd(*tmp)
            rows[i] = [u//h for u in tmp]
    for i, row in enumerate(rows):
        assert row[i] and all(j == i or not row[j] for j in range(m))
        yield row[m:], row[i]


def nullstelle(g, H, L, pflicht, frei):
    """Beweist eine Lösung im Würfel über die exakte Hesse-Teilmatrix."""
    assert len(pflicht) == len(frei) and len(set(frei)) == len(frei)
    matrix = [[H[i][j] for j in frei] for i in pflicht]
    e, lipschitz = Q(0), Q(0)
    for row, d in inverse_zeilen(matrix):
        e = max(e, abs(sum(a*g[i] for a, i in zip(row, pflicht))/d))
        lipschitz = max(lipschitz, sum(abs(a)*L[i] for a, i in zip(row, pflicht))/abs(d))
    q = R*lipschitz
    assert q < 1 and e+q*R < R
    return e, q


def fall(a, c, tau):
    n, W, K = a["n"], a["W"], a["K"]
    assert (a["g"], a["k"], W, K) == ("H", 32, 2049, 2**22)
    T = n-1
    B = (8, 9, 10, T)
    d = Q(a["d"])
    p = [Q(0), -EPS*d/2, EPS*d/2, Q(0)]
    assert len(a["center"]) == 2*n and all(type(b) is int for b in a["center"])
    x = [Q(b, 10**72) for b in a["center"]] + p
    w = x[n:2*n]
    assert x[:3] == [0, 1, 2+Q(32, S)]
    fest = {**dict.fromkeys(range(4), Q(1, 8)), **dict.fromkeys(Z, Q(0)),
            7: Q(786361718748578919257229775609, 2*10**32), T: Q(1, 2**20)}
    assert all(w[j] == b for j, b in fest.items()) and w[16] == Q(a["x"])
    assert all(R < w[i] < 1-R for i in range(n) if i not in Z)
    wert, g, H, L = ableiten(wirkung(n, c, tau, W, K), x)
    F, J = direkt(n, x, tau, W, K, c, wert, g)
    # Bei allen 22 Beispielen summieren sich die p auf null. Deshalb den
    # gemeinsamen Anteil des π-Blocks auch an der zweiten Ableitung prüfen.
    for i, z in enumerate(Z, 2*n):
        assert H[i][:2*n] == [-int(j == z) for j in range(2*n)]
        assert H[i][2*n:] == [Q(1+int(i == j), K) for j in range(2*n, 2*n+4)]

    # π ist auf p fixiert. Die vier π-Ableitungen sind die vier Zeitvorgaben.
    innen = [j for j in range(n) if j not in A+B]
    # Der dreieckige Teil steht zuerst, um die Ganzzahlen klein zu halten.
    dichte = [4, 5, 6, 11, 12, 13, 14, 16, 19, 18, 21, *range(23, T)]
    pflicht = list(range(2*n, 2*n+4)) + [n+j for j in dichte] + innen
    # Für die einzelne Existenzprüfung werden zusätzlich t9, t10, w16 fixiert.
    frei = list(Z) + dichte + [3, 7, 8, T]
    assert set(frei) == set(range(n)) - set(A+(9, 10))
    frei += [n+i for i in range(n) if i not in fest and i != 16]
    assert len(pflicht) == {25: 34, 26: 36}[n]
    assert all(abs(g[i]) < Q(1, 10**60) for i in pflicht)
    e, q = nullstelle(g, H, L, pflicht, frei)
    assert e < Q(5, 10**73) and q < Q(8, 10**47)

    # Taylor-Schranke für jede Gradientenkomponente in der gesamten Box.
    fehler = [R*sum(map(abs, row)) + R*R*l/2 for row, l in zip(H, L)]
    wertfehler = R*sum(abs(g[i])+fehler[i] for i in frei)
    assert wertfehler < Q(1, 10**58)
    reaktion = list(A+B) + [n+i for i in sorted(set(fest) | set(B))]
    assert len(reaktion) == 20 and sorted(reaktion+pflicht) == list(range(2*n+4))
    abstand = min(abs(g[i])-fehler[i] for i in reaktion)
    assert abstand > Q(1, 10000)
    vorzeichen = 1 if n == 25 else -1
    assert vorzeichen*J[T] > fehler[T] and -vorzeichen*F[T] > 2*fehler[n+T]
    assert J[9] < -fehler[9] and J[10] > fehler[10]
    assert sum(J[:3]) > Q(26, 10)+sum(fehler[:3])
    return {"n": n, "d": d, "e": e, "q": q, "abstand": abstand,
            "wirkung_mitte": wert, "wirkung_fehler": wertfehler,
            "gradient_mitte": g, "fehler": fehler,
            "F_mitte": F, "J_mitte": J}


def check(ordner):
    faelle, modelle, tau = lade(ordner)
    c = {n: kopplungen(n, modelle[str(n)]["E"]) for n in (25, 26)}
    return [fall(a, c[a["n"]], tau) for a in faelle]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ordner", type=Path)
    daten = check(parser.parse_args().ordner)
    print("PASS | 22 Lösungen von N25 und N26 im Radius 10^-64, einschliesslich aller vier t_Z und J_Z.")
    print("PASS | Wirkung, sämtliche Ableitungen erster Ordnung, Gesamtbilanz und Virialidentität.")
    print("PASS | Je 20 Reaktionskomponenten des Gradienten mit Betrag > 10^-4.")
    print("PASS | J9 < 0 < J10, Summe J_A > 2,6. J_T positiv bei N25 und negativ bei N26.")
