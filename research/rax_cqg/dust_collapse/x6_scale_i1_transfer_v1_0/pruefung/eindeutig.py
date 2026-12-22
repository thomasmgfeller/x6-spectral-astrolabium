# SPDX-License-Identifier: Apache-2.0
"""I1.7 A. Globaler Ausschluss für alle echten Kontakte. Siehe eindeutig.md.

Python 3.12, nur Standardbibliothek. Die rationale Prüfung benötigt keine
berechneten Kandidaten und keine Eingangswerte aus der Prognosetabelle.
"""
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Ohne Optimierung starten.')
sys.path.insert(0, str(Path(__file__).resolve().parent))
from kontakt import muster, delta, size, FENSTER, A, schalte
from sekanten import S, Z, w7, EPS, I, graph, broad, early, solve_inner, Q, mid
from basis import B, vorschlag
from intervalle import roots

K = 2*S
WT = Q(1, 2**20)
D0 = Q('.001941')
DALL = I('.001901', '.002050')
R = 10**36
U = 10**62
EINS = (R, R)
NULL = (0, 0)
PAARE = tuple(product(range(2), repeat=2))


@lru_cache(None)
def ordnung(g):
    """Neuer transitiver Abschluss und alle Kopplungen aus den Intervallgrössen."""
    n = size(g)
    T = n-1
    src, basis, _ = graph(n)
    neu = {j: set(v) for j, v in src.items()}
    for i, k in zip((21, *range(23, T)), g, strict=True):
        for j in range(k, 11):
            neu[j].add(i)
    if n == 26:
        neu[T].update((11, 13))
    assert all(neu[i] < neu[j] for j in neu for i in neu[j])
    extra = {(i, j): -EPS for i, j in [(15,16), (16,18), (17,18), (18,7)]}
    extra.update({(22,7): Q(-89, 8), (22,21): Q(19969, 256)})

    def spalte(p, j):
        c = {}
        for i in sorted(p[j]):
            r = sum(i in p[k] for k in p[j])
            b = (1, -9, 16, -8, 0)[min(4, r)] + extra.get((i, j), Q())
            if b:
                c[i] = b
        return c

    assert all(spalte(src, j) == basis[j] for j in src)
    c = {j: spalte(neu, j) for j in neu}
    d, rel = delta(g)
    assert {(i, j) for j, r in neu.items() for i in r} == rel
    assert all(c[j].get(i, 0) == basis[j].get(i, 0) + d.get((i, j), 0)
               for j in range(T) for i in neu[j])
    assert all(neu[j] == src[j] and c[j] == basis[j]
               for j in range(T) if j not in (7, 8, 9, 10))
    assert all(c[j].get(3, 0) == basis[j].get(3, 0) for j in range(n))
    assert all(c[j].get(20, 0)-c[j].get(17, 0) == (EPS if j == 18 else 0)
               for j in range(n))
    return c


@lru_cache(None)
def zeiten(n, z):
    """Zeiten am Entwicklungspunkt und Steigungen auf der ganzen t3-Hülle."""
    src, c, _ = graph(n)
    t = early('H', 32)[0].copy()
    rho = broad('H').copy()
    assert 1050+3+Q('1.01') < 1100
    assert Q('3.165') < Q(19, 6)-Q(3, S) < Q('3.169')
    p = (I(0), (I(-A, A)-EPS*DALL)/2, (I(-A, A)+EPS*DALL)/2, I(-A, A))
    assert mid(t[17]) == mid(t[20])
    for j, u in zip(Z, p, strict=True):
        a = mid(t[j])+u/K
        assert t[j].l <= a.l <= a.h <= t[j].h
        t[j] = a
    for j in (16, 18, 19, 21):
        rr = roots(c[j], t)
        moeglich = [v for v in rr if v.h > max(t[i].l for i in src[j])]
        assert len(moeglich) == (2 if j in (18, 21) else 1)
        if len(moeglich) == 2:
            assert moeglich[0].h < moeglich[1].l
        t[j] = moeglich[{18: z[0], 21: z[1]}.get(j, 0)]
    t = solve_inner(t | {3: I(Q(19, 6)-Q(3, S)), 7: I(7)})
    rho[7] = I(0)
    if n == 26:
        t[24], rho[24] = t[23], rho[23]
    assert t.keys() == rho.keys() == set(range(n))-{8, 9, 10, n-1}
    assert all(rho[j].l == rho[j].h == 0 for j in (17, 18, 20, 21))
    return t, rho


def mal(v, u):
    """Intervallprodukt. Beide Eingaben und das Ergebnis auf dem Raster 1/R."""
    a, b = v
    c, d = u
    r = (a*c, a*d, b*c, b*d)
    return min(r)//R, -(-max(r)//R)


def plus(v, u):
    return v[0]+u[0], v[1]+u[1]


def bet(v):
    return max(abs(v[0]), abs(v[1]))


def fix(x):
    return tuple(x.ints(R))


def skalar(spalte, y):
    """Rationale Zeile y/B mal dünn besetzte Intervallspalte."""
    a = b = 0
    for i, (l, h) in spalte:
        q = y[i]
        if q >= 0:
            a += l*q
            b += h*q
        else:
            a += h*q
            b += l*q
    return a//B, -(-b//B)


@lru_cache(None)
def fluss(n, z, i, j, v):
    t, rho = zeiten(n, z)
    return (v*(t.get(j, I(0))-t[i]), v*(rho.get(j, I(0))-rho[i])/S)


def vorbereiten(g, z):
    """Schreibe M u = b und berechne die Intervallmatrix [Id,0] - Y M."""
    n = size(g)
    T = n-1
    O = (8, 9, 10, T)
    c = ordnung(g)
    t, _ = zeiten(n, z)
    fest = {**dict.fromkeys(range(4), Q(1, 8)), 7: w7, T: WT, **dict.fromkeys(Z, Q())}
    frei = [i for i in range(n) if i not in fest]
    zeilen = [i for i in range(n) if i not in O]
    namen = ['u3', 'u7', *(f'X{i}' for i in O), *(f'w{i}' for i in frei)]
    L = len(namen)
    assert len(zeilen) == L
    # Zusätzliche Spalten für 1, (d-d0)v_j, u3 v_j, u7 w8, u7 w9, u7 w10.
    # Für festes w_j steht der Zahlenwert bereits in M, dort ist v_j = 1.
    M = {i: {} for i in zeilen}

    def addiere(i, k, v):
        M[i][k] = M[i][k]+v if k in M[i] else v

    M[3][0] = I(-1)
    M[7][1] = I(-1)
    # Ersetze J20 durch (J20-J17)/EPS.
    M[20][6+frei.index(18)] = t[18]-t[17]
    for j in range(n):
        if j in Z:
            continue
        k = L if j in fest else 6+frei.index(j)
        w = fest.get(j, 1)
        if 20 in c[j]:
            addiere(20, k, -I(w)*D0/K*c[j][20])
            addiere(20, L+1+j, -I(w)/K*c[j][20])
        for i, b in c[j].items():
            if i in O:
                assert j in O
                continue
            for h, vorzeichen in ((i, 1), (j, -1)):
                if h in O or h == 20:
                    continue
                v = b*vorzeichen
                if j in O:
                    addiere(h, 2+O.index(j), I(v))
                konst, anstieg = fluss(n, z, i, j, v*w)
                addiere(h, k, konst)
                addiere(h, L+1+n+j, anstieg)
                if j == 7:
                    addiere(h, 1, I(v*w/S))
                if i == 7:
                    assert j in (8, 9, 10)
                    addiere(h, L+1+2*n+j-8, I(-v/S))

    # Die Rundung des Vorschlags ist für die Gültigkeit ohne Bedeutung.
    start = [[0]*L for i in zeilen]
    spalten = [[] for _ in range(L+1+2*n+3)]
    for r, i in enumerate(zeilen):
        for k, x in M[i].items():
            if k < L:
                start[r][k] = round(mid(x)*U)
            if x.l or x.h:
                spalten[k].append((r, fix(x)))
    Y = vorschlag(start, U)
    C = []
    for r, y in enumerate(Y):
        zeile = []
        for k, spalte in enumerate(spalten):
            lo, hi = skalar(spalte, y)
            e = R*int(k == r)
            if lo != e or hi != e:
                zeile.append((k, (e-hi, e-lo)))
        C.append(zeile)
    return g, n, frei, zeilen, namen, Y, C


@lru_cache(None)
def rechts(n, m, D):
    d = D/10**6
    assert DALL.l <= d <= DALL.h
    return dict(enumerate(schalte(m, D, 2*n-51, 0)[:3])) | {3: Q(-4), 17: -EPS*d/2, 20: d}


def ausschluss(daten, enden):
    g, n, frei, zeilen, namen, Y, C = daten
    L = len(namen)
    werte = [rechts(n, m, D) for m, D in enden]
    dd = fix(I(min(v[20] for v in werte), max(v[20] for v in werte))-D0)
    rhs = []
    for y in Y:
        # Erst zu einer affinen Funktion von D zusammenfassen, dann einschliessen.
        v = [sum(y[zeilen.index(i)]*h for i, h in a.items())/B for a in werte]
        e = (Q('.01')*abs(y[zeilen.index(3)])
             + A*abs(Q(y[zeilen.index(17)], 2)-y[zeilen.index(22)]))/B
        rhs.append(fix(I(min(v)-e, max(v)+e)))

    X = [(-1100*R, 1100*R), *[NULL]*5, *[(0, R)]*len(frei)]

    def bild():
        w = [EINS]*n
        for j, a in zip(frei, X[6:], strict=True):
            w[j] = a
        u = (X+[EINS]+[mal(dd, a) for a in w]+[mal(X[0], a) for a in w]
             +[mal(X[1], w[j]) for j in (8, 9, 10)])
        out = []
        for v, zeile in zip(rhs, C, strict=True):
            for k, b in zeile:
                v = plus(v, mal(b, u[k]))
            out.append(v)
        return out

    # Keine angenommene Obergrenze für u7 oder die vier Ausgangsprodukte.
    # Für ihre Maximumsnorm H folgt H <= h + q H, alle Grössen skaliert.
    q = max(sum(bet(v) for k, v in zeile if 1 <= k <= 5 or k >= L+1+2*n)
            for zeile in C[1:6])
    h = max(bet(v) for v in bild()[1:6])
    assert q*10**6 < 27*R and h < 11434000*R
    grenze = -(-h*R//(R-q))
    assert grenze < 12_000_000*R
    X[1:6] = [(-grenze, grenze)]*5
    for schritt in (1, 2):
        V = bild()
        if schritt == 1 and g == (10,)+(11,)*(n-24):
            # Einzige zusätzliche Relation 21 ≺ 10.
            assert V[namen.index('w12')][1]*100000 < -246*R
        X = [(max(y[0], x[0]), min(y[1], x[1])) for x, y in zip(X, V, strict=True)]
        for k, (l, h) in enumerate(X):
            if l > h:
                return schritt, namen[k]
        for k in range(2, 6):
            if X[k][1] <= 0:
                return schritt, namen[k]+'<=0'
        # Auch mit unbeschränkten Ausgangszeiten muss X_j > t7 w_j gelten.
        t7 = (7*R+X[1][0]//S, 7*R-(-X[1][1]//S))
        for j in (8, 9, 10):
            if X[2+j-8][1] <= mal(t7, X[6+frei.index(j)])[0]:
                return schritt, f't{j}<=t7'
    return None


def zellen(g, z):
    if g == (7, 9, 9) and z[0] == 0:
        for m in 'LBU':
            l, h = FENSTER[m]
            k = 4 if m == 'B' else 1
            for i in range(k):
                yield [(m, l+(h-l)*u/k) for u in (i, i+1)]
    else:
        yield [(m, D) for m in 'LBU' for D in FENSTER[m]]


def pruefe():
    assert set(FENSTER) == set('LBU') and A == Q('1.5e-9')
    assert S == 2**21 and Z == (15, 17, 20, 22) and EPS == Q('1e-11')
    anzahl = gesamt = sofort = 0
    for n in (25, 26):
        muster_n = list(muster(n))
        assert len(muster_n) == {25: 15, 26: 35}[n]
        kontrolle = muster_n[-1]
        assert kontrolle == (11,)*(n-23)
        for z in PAARE:
            enden, = zellen(kontrolle, z)
            rest = ausschluss(vorbereiten(kontrolle, z), enden)
            assert (rest is None) == (z == (0, n-25))
        for g in muster_n[:-1]:
            anzahl += 1
            belege = []
            for z in PAARE:
                daten = vorbereiten(g, z)
                ergebnisse = [ausschluss(daten, enden) for enden in zellen(g, z)]
                assert all(e is not None for e in ergebnisse), (g, z)
                gesamt += len(ergebnisse)
                sofort += sum(k == 1 for k, _ in ergebnisse)
                belege.append('/'.join(f'{k}.{v}' for k, v in ergebnisse))
            print(f'N{n}', g, *belege)
    assert (anzahl, gesamt) == (48, 202)
    print(f'PASS A. {anzahl} Kontaktmuster, je vier Wurzelpaare. '
          f'{sofort} von {gesamt} Ausschlüssen im ersten Schritt, übrige im zweiten.')


if __name__ == '__main__':
    pruefe()
