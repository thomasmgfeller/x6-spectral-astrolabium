# SPDX-License-Identifier: Apache-2.0
"""I1.9 · Probe D für ein bei der Geburt festgehaltenes Feld."""
from fractions import Fraction as Q
from math import lcm, prod
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Bitte ohne -O starten.')
sys.path.insert(0, str(ROOT/'ref'/'ref'))
from teilung import (RATEN, Operator, SKAL, dbox, dsystem, teilen, spalten,
                     sub, iteration, schalte, S, Z, FENSTER, A, band)
from wachstum import quelle, wachse
from basis import vorschlag, B

OFFEN = (8, 9, 10)
INFO = ('U', Q('1941.002'), Q(), 1, Q(2049))
REST = Q('7e-21')


def direkt(j, t, w):
    """Kontrolle im vollständigen Graphen mit T und T' ohne Mittelung."""
    m, D, a, s, W = INFO
    assert len(t) == len(w) == 26 and w[25] == Q(1, 2**20)
    t = t + [t[25]]
    w = w[:25] + [w[25]/2]*2
    _, G = teilen(26, j)
    assert ((13, 26) in G) == (j == 1)
    c = spalten(27, G)
    for k in ((15, 16), (16, 18), (17, 18), (18, 7)):
        c[k] -= Q('1e-11')
    c[22, 7] -= Q(89, 8)
    c[22, 21] += Q(19969, 256)
    assert min(t) >= 0 and max(t) < 1000 and max(map(abs, c.values())) < 100
    assert all(w[i] == 0 if i in Z else Q('9.4e-8') < w[i] < Q(1, 2) for i in range(27))
    assert min(t[k]-t[i] for i, k in G) > Q('.0929')
    F = [Q(19)]*27
    J = [Q()]*27
    for (i, k), b in c.items():
        d = t[k] - t[i]
        F[k] += b*d*d
        J[i] += b*w[k]*d
        J[k] -= b*w[k]*d
    for i, soll in enumerate(schalte(m, D, s, 0)[:3]):
        J[i] -= soll
    J[3] -= S*(t[3]-Q(19, 6))-(W-2048)
    J[7] -= S*(t[7]-7)
    for i in Z:
        J[i] -= quelle(i, D, a)
    f = [F[i] for i in (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, 23, 24)]
    r = [J[i] for i in range(25) if i not in OFFEN]
    assert len(f+r) == 35 and max(map(abs, f+r)) < REST
    return f+r


def wert(p, x):
    return sum((b*prod(x[i] for i in ij) for ij, b in p.items()), Q())


def vorschritt(H, x):
    """Gerundeter Newton-Schritt als Vorschlag. Geprüft wird erst der fertige Vektor."""
    M = [[Q()]*len(x) for h in H]
    for row, h in zip(M, H, strict=True):
        for ij, b in h.items():
            if len(ij) == 1:
                row[ij[0]] += b
            elif len(ij) == 2:
                i, j = ij
                row[i] += b*x[j]
                row[j] += b*x[i]
            else:
                assert not ij
    den = lcm(*(a.denominator for row in M for a in row))
    P = vorschlag([[int(a*den) for a in row] for row in M], den)
    r = [wert(h, x) for h in H]
    L = 10**65
    return [u - Q(round(sum(a*b for a, b in zip(row, r, strict=True))*L/B), L)
            for u, row in zip(x, P, strict=True)]


def kontrollaufloesung(par, t0, w0):
    """Am Kollisionspunkt auch den Abstand zum exakten D1-Zustand einschliessen."""
    m, D, a, s, W = INFO
    T, r, q, _, b, frei, _, _, _, origin, status, _ = dbox(m, s, 1)
    assert status == 'OK' and par == {-1: 1, -2: 0, -3: 0}
    v, e = iteration(T, r, q, par, steps=35, digits=96)
    mitte = t0+w0
    rad = [Q()]*52
    for l, i in enumerate(frei):
        mitte[i] = b[i] + wert(origin[l], par) + v[l]
        rad[i] = e[l]
    for i in OFFEN:
        w = mitte[26+i]
        assert w > rad[26+i]
        mitte[i] /= w
        rad[i] = (rad[i]+abs(mitte[i])*rad[26+i])/(w-rad[26+i])
    err = [abs(x-y)+z for x, y, z in zip(mitte, t0+w0, rad, strict=True)]
    assert max(err[:26]) < Q('1e-29') and max(err[26:]) < Q('1e-33')
    assert max(err[3], err[7]) < Q('1e-37')
    # |c| < 100, höchstens 26 inzidente Kanten, |t_k-t_i| < 1000.
    assert 2600*Q('2e-29')*(2000+Q('2e-29')) < Q('2e-22')
    assert 2600*(1000*Q('1e-33')+Q('2e-29')) + S*Q('1e-37') < Q('6e-26')


def kollisionen():
    # Ein einziges Präparat. D1 und D3 unterscheiden sich genau in 13 < T'.
    m, D, a, s, W = INFO
    assert teilen(26, 1)[1] == teilen(26, 3)[1] | {(13, 26)}
    _, feld, _ = wachse(*INFO)
    t0, w0 = (list(u) for u in zip(*(feld[i] for i in (*range(25), 'T')), strict=True))
    direkt(1, t0, w0)
    H, b, frei, _, z = dsystem(m, s, 3)
    l, h = FENSTER[m]
    par = {-1: (2*D-l-h)/(h-l), -2: a/A, -3: 100*(W-2049)}
    kontrollaufloesung(par, t0, w0)
    H = [sub(p, par) for p in H]
    z = [sub(p, par) for p in z]
    ids = [i for i in range(25) if i not in OFFEN]
    u, v = (len(H)-len(ids)+ids.index(i) for i in (17, 20))
    bedeckt = set()
    for k in [3, 7, *OFFEN, 25] + [i for i in frei if i >= 26]:
        M = H.copy()
        M[u] = H[u] + H[v]
        # Für k aus 8,9,10 ist die freie Koordinate X_k = w_k t_k.
        fix = (t0+w0)[k]
        M[v] = z[k] - fix*(z[k+26] if k in OFFEN else 1)
        x = [Q()]*len(frei)
        for _ in range(5):
            x = vorschritt(M, x)
            x[frei.index(k)] = fix*(wert(z[k+26], x) if k in OFFEN else 1) - b[k]
        # Die Uhren dieser Gruppe dürfen gleichzeitig exakt festbleiben.
        if k == 3:
            for i in (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, 23, 24):
                x[frei.index(i)] = t0[i]-b[i]
        t = [wert(p, x) for p in z[:26]]
        w = [wert(p, x) for p in z[26:]]
        for i in OFFEN:
            t[i] /= w[i]
        gleich = {i for i in range(52) if (t+w)[i] == (t0+w0)[i]}
        assert k in gleich and set(range(52))-set(frei) <= gleich
        if k == 3:
            assert set(range(25))-{7, *OFFEN} <= gleich
        if k in (30, 31):
            assert {30, 31} <= gleich
        if k in (49, 50):
            assert {49, 50} <= gleich
        bedeckt.update(gleich)
        r = direkt(3, t, w)
        assert r == [wert(p, x) for p in H]
        rest = max(map(abs, r))
        assert max(abs(a) for i, a in enumerate(r) if i not in (u, v)) < Q('1e-27')
        assert abs(r[u]+r[v]) < Q('1e-27')
        assert rest + Q('6e-26') < Q('4.02e-21')
        if k in (42, 45):
            assert rest < (Q('2.9e-24') if k == 42 else Q('1.57e-24'))
        print('N26 U D3', ('t' if k < 26 else 'w')+str(k % 26),
              'R17 %.9g, R20 %.9g, Maximum %.9g' % (r[u], r[v], rest), flush=True)
    assert bedeckt == set(range(52))
    print('PASS N26 U D1/D3, alle 52 Zeiten und Gewichte einzeln, 22 Prüfungen.')


def differenzen(m, s, j):
    """Koordinaten der stationären Lösung minus I1.6, mit zertifiziertem Rest."""
    T, r, q, _, b, frei, _, _, w, origin, status, _ = dbox(m, s, j)
    assert q < Q('.06') and status in ('OK', '?')
    if s == 1 and j in (2, 3) and m == 'L':
        assert status == 'OK'
    op = Operator(T)
    p = op.loese(4)
    assert all(sum(map(abs, a.values())) < rad*SKAL for a, rad in zip(p, r, strict=True))
    rem = max(d/rad for d, rad in zip(op.normen(p), r, strict=True))/(1-q)
    result = {}
    n = len(w)
    for i, h in enumerate(frei):
        a = {l: Q(v, SKAL) for l, v in p[i].items()}
        assert set(origin[i]) <= {(), (-1,)}
        a[0] = a.get(0, Q()) + b[h] + origin[i].get((), 0)
        a[1] = a.get(1, Q()) + origin[i].get((-1,), 0)
        key = ('w' if h >= n else 'X' if h in OFFEN else 't')+str(h % n)
        for l, d, g, u in RATEN[m, s][key]:
            k = l + d*32 + g*1024
            a[k] = a.get(k, Q()) - u
        assert all(k % 32 + k//32 % 32 + k//1024 <= 4 for k in a)
        result[key] = a, r[i]*rem
    return result


def abstand(p):
    l, h = band(p)
    return max(l, -h)


def ecke(k, p):
    """Globale Klammer für den kleinsten Abstand zur festen Vorhersage."""
    a, e = p
    assert band(p)[1] < 0
    for t, sign in ((1, -1), (32, 1), (1024, -1)):
        assert sign*a[t] > sum(abs(v)*(i//t % 32) for i, v in a.items() if i != t)
    q = -sum(v*(-1)**(i % 32 + i//1024) for i, v in a.items())
    l, h = ({16: ('5.1941121641431e-10', '5.1941121641437e-10'),
             19: ('6.8791819600108e-12', '6.8791819600119e-12')}[k])
    assert Q(l) < q-e < q+e < Q(h)
    print('N26 L D3 w'+str(k), 'Minimalabstand in', l, 'bis', h)


def minus(a, b):
    p, e = a
    q, d = b
    return {i: p.get(i, 0)-q.get(i, 0) for i in p.keys()|q.keys()}, e+d


def mal(a, b):
    p, e = a
    q, d = b
    err = sum(map(abs, p.values()))*d + sum(map(abs, q.values()))*e + e*d
    t = {}
    for i, f in p.items():
        for j, g in q.items():
            t[i+j] = t.get(i+j, Q()) + f*g
    return t, err


def zeitvergleich(m, s, p, q, k):
    # Die Differenzen beziehen sich jeweils auf die I1.6-Polynome.
    def feld(r, name):
        old = {i + 32*j + 1024*l: a for i, j, l, a in RATEN[m, s][name]}
        d, err = r.get(name, ({}, Q()))
        return minus((old, Q()), ({i: -x for i, x in d.items()}, err))
    x = 'X'+str(k)
    w = 'w'+str(k)
    return abstand(minus(mal(feld(p, x), feld(q, w)), mal(feld(p, w), feld(q, x))))


def stationaer():
    # I1.7 klassifiziert alle übrigen D als identisch oder unzulässig.
    grenzen = dict(zip(
        (4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 16, 18, 19, 21, 23, 24),
        map(Q, ('2.55e-8', '2.55e-8', '4.37e-8', '8.92e-11', '1.09e-5',
                '2.18e-5', '1.69e-11', '5.74e-10', '6.1e-6', '2.2e-11',
                '5.19e-10', '1.91e-18', '6.87e-12', '1.25e-11', '1.52e-16',
                '1.52e-16')), strict=True))
    for s, m in [(1, m) for m in 'LBU'] + [(-1, 'U')]:
        daten = {}
        for j in ((2, 3, 4) if s == 1 else (4,)):
            p = daten[j] = differenzen(m, s, j)
            for i in (3, 4, 5, 6, 7, 11, 12, 13, 14, *range(23, (s+51)//2)):
                assert abstand(p['t'+str(i)]) > Q('2e-11')
            for k in grenzen.keys() - ({24} if s == -1 else set()):
                assert abstand(p['w'+str(k)]) > grenzen[k] > Q('1e-18')
            for k, limit in ((16, Q('5.21e-10')), (19, Q('6.91e-12'))):
                val = p['w'+str(k)]
                if (s, m, j) == (1, 'L', 3):
                    ecke(k, val)
                else:
                    assert abstand(val) > limit
                if s == 1:
                    assert band(val)[0] > 0 if j == 4 else band(val)[1] < 0
                    if j in (2, 3):
                        assert -band(val)[0] < (Q('2.2e-9') if k == 16 else Q('5.3e-11'))
            print('PASS stationär', 26 if s == 1 else 25, m, 'D'+str(j), flush=True)
        for j in daten:
            for q in ([{}, daten[4]] if j in (2, 3) else [{}]):
                for i in OFFEN:
                    assert zeitvergleich(m, s, daten[j], q, i) > Q('1.09e-12')
            if j in (2, 3):
                for name in daten[j]:
                    if name not in ('t16', 't18', 't19', 't21'):
                        assert abstand(minus(daten[j][name], daten[4][name])) > Q('1e-18')


def main():
    kollisionen()
    stationaer()
    print('PASS D. Einzelne Felder bei exakter Stationarität und Rohresten getrennt geprüft.')


if __name__ == '__main__':
    main()
