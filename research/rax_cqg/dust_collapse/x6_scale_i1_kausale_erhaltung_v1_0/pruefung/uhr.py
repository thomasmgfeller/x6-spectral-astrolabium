# SPDX-License-Identifier: Apache-2.0
"""I1.10 · Lokale Quellen, Genauigkeit der Uhr 3 und Abhängigkeit vom Endrand."""
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Bitte ohne -O aufrufen.')
sys.path.insert(0, str(Path(__file__).resolve().parent/'ref'))
from vorlauf import baue, feld, Operator, R, tabelle, spalte, norm
from teilung import dbox, teilen, spalten
from ordnung import S, A, DW, schalte, GRENZEN, Poly, lo
from nachweis import diff, tangente
from intervalle import I

TAU = Q('1e-22')
T2 = 2 + Q(32, S)
# Kleinstes Alphabet bei W=2049 bzw. beliebigem, mitgeteiltem W.
ANZAHL = {
    ('L', -1): (23127602934, 23127610542),
    ('L',  1): (24345113563, 24345121445),
    ('B', -1): (23124722481, 23124730087),
    ('B',  1): (24344702508, 24344710390),
    ('U', -1): (3687806975644, 3687807774256),
    ('U',  1): (3735632529130, 3735633339661),
}


def profil(box):
    """Polynom in u,v,z als Tupelindex und rigorose Fehlerschranke für t3."""
    T, r, q, _, b, frei, _, _, _, ursprung, status = box[:11]
    assert status == 'OK' and 0 <= q < Q('.06')
    op = Operator(T)
    p = op.loese(4)
    assert all(Q(norm(v), R) < l for v, l in zip(p, r, strict=True))
    eta = max(x/l for x, l in zip(op.normen(p), r, strict=True))/(1-q)
    fehler = eta*r[frei.index(3)]
    a = spalte(tabelle(p, b, frei, ursprung)['t3'])
    return {(k % 32, k//32 % 32, k//1024): v for k, v in a.items()}, fehler


def lokal(m, s, box):
    T, r, _, _, b, frei, G, t, w, _, _ = box
    n = len(b)//2
    assert n == (51+s)//2 and S == 2**21
    assert t[:3] == [Poly(0), Poly(1), Poly(T2)]
    assert w[:4] == [Poly(Q(1, 8))]*4
    assert all({i for i, k in G if k == j} == {0, 1, 2} for j in (3, 15))
    assert all((i, 3) not in G and (3, i) not in G for i in (15, 16, 17, 19, 20, 22))
    c = spalten(n, G)  # Keine der sechs Sonderkopplungen berührt 0 bis 3.
    assert [c[i, 3] for i in range(3)] == [16, -9, 1]
    assert [c[0, j] for j in (1, 2, 3)] == [1, -9, 16]
    for i, j in enumerate((6, 18, 21, 13)):
        assert n+j in frei and c[i, j] == -8 and lo(t[j]-t[i], r) > 0
        assert all(not c.get((k, j), 0) for k in range(i))
    l, h = GRENZEN[m]
    a, z = [schalte(m, d, s, 0) for d in (l, h)]
    assert all(v[-1] == 2049 and s*(v[2]-v[3]) > 0 for v in (a, z))
    assert (a == z) == (m == 'U') and (a[2] == z[2]) == (m == 'U')
    assert (1+7*T2)/8-max(a[0], z[0]) > Q('2.062')
    # T enthält Korrekturen zum affinen Ursprung der Felder, einschliesslich t3.
    dx = [[diff(v, i) for i in range(len(T))] for v in T]
    limits = {'L': ('-4.179e-9', '-4.126e-9'),
              'B': ('-1.727e-10', '-1.692e-10'),
              'U': ('-2.970e-7', '-2.931e-7')}
    for key, scale, (a, b) in ((-1, (h-l)/2, limits[m]),
                               (-2, A, ('.001541', '.001624')),
                               (-3, DW, ('4.7753e-7', '4.7758e-7'))):
        v = tangente(T, r, key, scale, dx)[frei.index(3)]
        g = I(*v)+t[3].get((key,), Q())/scale
        assert Q(a) < g.l <= g.h < Q(b)
        if key == -3:
            assert Q(1, S+1) < g.l
            assert 2**45*2*TAU < 2*DW*g.l <= 2*DW*g.h < 2**46*2*TAU
        if key == -2:
            assert 2*A*g.l > Q('4.62e-12')
        if key == -1 and m == 'U':
            assert -(h-l)*g.h > Q('7.32e-10')


def wert(p, u, v, z):
    return sum(c*u**i*v**j*z**k for (i, j, k), c in p.items())


def takt(p, e):
    # Die Differenz zwischen stationärer Uhr und leerer Uhr wächst mit W.
    def leer(z):
        return (S*Q(19, 6)+1+DW*z-(9-T2)/8)/(S+1)
    h = I(wert(p, 1, -1, -1)-e, wert(p, -1, 1, 1)+e)
    tick = h*S-6640978
    assert Q('.335') < tick.l <= tick.h < Q('.545')
    assert Q('2.55e-8') < h.l-leer(-1) <= h.h-leer(1) < Q('1.16e-7')
    # Nettoausgang B3, berechnet aus der exakten Uhr oder dem I1.6-Polynom.
    toleranz = (S+1)*TAU
    assert toleranz == Q('2.097153e-16')
    assert (S+1)*(Q('1.16e-7')+e) < 1
    for basis, stellen in ((10, 16), (2, 52)):
        assert Q(1, 2*basis**stellen)+(S+1)*e < toleranz
        raster = Q(1, basis**(stellen-1))
        assert raster/2 > toleranz
        assert (S+1)*Q('4.62e-12') > raster


def zahlen(m, s, p, e):
    # Breite des Bildintervalls bei bekannten Schalterdaten und bekanntem W.
    # In U gehen die beiden D-Ränder ein. In L und B ist D bereits bekannt.
    q = {}
    for (i, j, k), c in p.items():
        if m == 'U':
            key, faktor = (0, k), (-1)**i-(-1)**j
        else:
            key, faktor = (i, k), 1-(-1)**j
        q[key] = q.get(key, Q())+c*faktor
    # Die Extremstelle des Polynoms gibt für das Maximum der exakten Breite
    # eine untere und obere Schranke mit demselben Fehler 2e.
    for d, sign in ((0, s), (1, 1)):
        if d == 0 and m == 'U':
            continue
        basis = (1-d, d)
        assert sign*q[basis] > sum(a[d]*abs(c) for a, c in q.items() if a != basis)
    for z, k in enumerate(ANZAHL[m, s]):
        breite = sum(c*s**i*z**j for (i, j), c in q.items())
        assert 2*(k-1)*TAU < breite-2*e <= breite+2*e < 2*k*TAU
        assert (k-1).bit_length() == (42 if m == 'U' else 35)


def differenz(a, b):
    p, e = a
    r, f = b
    y = p[0, 0, 0]-r[0, 0, 0]
    rad = e+f+sum(abs(p.get(k, 0)-r.get(k, 0)) for k in p.keys() | r.keys() if any(k))
    return I(y-rad, y+rad)


def endvergleich(m, ref):
    # D1 verdoppelt mit halbem Gewicht die ursprüngliche Endspalte.
    _, g1 = teilen(26, 1)
    assert {i for i, j in g1 if j == 25} == {i for i, j in g1 if j == 26}
    for j, weg, unten, oben in ((2, {11, 13}, '-9.40e-11', '-9.18e-11'),
                                (3, {13}, '3.83e-11', '3.88e-11')):
        if m == 'U' and j == 3:
            continue  # D3 ist in U nur auf einem Teil des Eingabebereichs zulässig.
        _, g = teilen(26, j)
        assert g1 == g | {(i, 26) for i in weg} and not any((i, 26) in g for i in weg)
        u = differenz(profil(dbox(m, 1, j)), ref)
        assert Q(unten) < u.l <= u.h < Q(oben)
        print('PASS', m, 'N26 D%d−D1' % j, unten, '< Δt3 <', oben, flush=True)


def main():
    vergleich = {}
    for m in 'LBU':
        refs = {}
        for s in (-1, 1):
            box = baue(m, s)
            lokal(m, s, box)
            p, e = refs[s] = profil(box)
            assert e < Q('1.71e-24')
            assert {i+32*j+1024*k: v for (i, j, k), v in p.items()} == feld(m, s)['t3']
            takt(p, e)
            zahlen(m, s, p, e)
            l, h = GRENZEN[m]
            d = Q('1941.001')
            assert l < d < h
            x = wert(p, (2*d-l-h)/(h-l), 0, 0)
            vergleich[m, s] = I(x-e, x+e)
            print('PASS', m, 'N%d' % ((51+s)//2), 'Alphabet', *ANZAHL[m, s], flush=True)
        u = differenz(refs[-1], refs[1])
        assert Q('3.85e-8') < u.l <= u.h < Q('3.92e-8')
        endvergleich(m, refs[1])
    for s in (-1, 1):
        assert (vergleich['L', s]-vergleich['U', s]).l > Q('2.89e-10')
        assert (vergleich['U', s]-vergleich['B', s]).l > Q('2.33e-8')
    print('PASS Uhr 3, sechs Quader, fünf Endvergleiche.')


if __name__ == '__main__':
    main()
