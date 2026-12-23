# SPDX-License-Identifier: Apache-2.0
"""I1.17 · Unterscheidung von 4 und 5 und zwei unabhängige Teilungsrichtungen."""
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne -O starten.')
sys.path.insert(0, str(Path(__file__).resolve().parent/'ref'))
from sechs import (N, INFO, Q, H, RHO, Poly, sym, sub, lo, hi, Z, FIDS, JIDS,
                   OFFEN, daten, referenz, direkt, ordnung, beweis, einschluss,
                   gleiche_zeiten, EPS)
from gegenprobe import pruefe_felder, normiere, transform, metriken
from arithmetik import propose

ZWEI = ((4, 6, 15, 17, 20), (13, 23, 24))
GLEICH = ((4, 15), (5, 15), (12, 23, 24), (11, 23, 24), (11, 13, 23, 24))
DREI = ((4, 15), (5, 15), (6, 15), (11, 23, 24), (12, 23, 24))
GESCHWISTER = (4, 5, 6)


def aufbau(ref, eltern, teile):
    basis, z, G, x, b, _ = ref
    K, P, sp, alt = daten(N)
    E = ordnung(G, P, eltern)
    assert len(teile) == len(eltern) and min(teile) > 0 and sum(teile) == 1
    assert all(any((i, j) in E for j in range(25, 25+len(teile))) for i in K)
    t = z[:26]+[sym(35+k) for k in range(len(teile)-1)]
    w = z[N:-1]+[Poly(H*v) for v in teile]
    h, c = direkt(E, t, w)
    assert len(h) == 35 and h[:len(FIDS)] == basis[:len(FIDS)]
    for k, i in enumerate(JIDS, len(FIDS)):
        enden = sum(c.get((i, j), 0)*w[j]*(t[j]-t[i]) for j in range(25, len(t)))
        assert h[k] == basis[k]+enden-H*sp[alt][i]*(z[25]-z[i])
    assert all(v >= 0 for p in h for key in p for v in key)
    assert all({i:a for (i,k),a in c.items() if k == j}
               == {0:-8, 1:16, 2:-9, 3:1} for j in GESCHWISTER)
    assert all(c.get((4, j), 0) == c.get((5, j), 0) for j in range(25))
    return t, w, c, h, x+[b[25]]*(len(teile)-1)


def kontrolliere(t, w, c, verschiebung, r, b):
    t, w = ([sub(p, verschiebung) for p in v] for v in (t, w))
    d = [w[j] if j in OFFEN else Poly(1) for j in range(len(t))]
    pruefe_felder(c, t, w, d, b, r)
    assert min(lo(t[j]*d[i]-t[i]*d[j], r) for i, j in c) > Q('2e-5')
    assert set(FIDS) <= gleiche_zeiten(c, t, b, r)
    assert all(w[i] == Poly(Q(1, 8)) for i in range(4))
    einschluss(16-9*t[2]+t[3], r, '1.16652', '1.16654')
    einschluss(t[4], r, '3.86926', '3.86928')
    return t, w


def spiegel(ref):
    b = ref[4]
    t, w, c, h, x = aufbau(ref, ZWEI, [Q(1, 2)]*2)
    assert c[4, 25] == 1 and (5, 25) not in c and c[4, 26] == c[5, 26]
    # Die Permutation tauscht exakt die F- und J-Zeilen 4 und 5.
    pi = {i: {4:5, 5:4}.get(i, i) for i in range(27)}
    perm = lambda v: [v[pi[i]] for i in range(27)]
    E = ordnung(ref[2], daten(N)[1], ((5, 6, 15, 17, 20), ZWEI[1]))
    hp, cp = direkt(E, perm(t), perm(w))
    assert set(c)-E == {(4, 25)} and E-set(c) == {(5, 25)}
    assert cp == {(pi[i], pi[j]):v for (i, j),v in c.items()}
    assert hp == [h[FIDS.index(pi[j])] for j in FIDS]+[
        h[len(FIDS)+JIDS.index(pi[j])] for j in JIDS]
    L, r, m, q = beweis(h+[t[3]-b[3]-RHO*sym(-1)], x, 36)
    assert m < Q('1e-17') and q < Q('2e-17')
    t, w = kontrolliere(t, w, c, L, r, b)
    for j, a in enumerate(('0.0342360119235384','0.0342391592643856','0.0311811062899533'),4):
        einschluss(w[j], r, a, Q(a)+Q('1e-16'))
    einschluss(w[5]-w[4], r, '3.14734084719e-6', '3.14734084720e-6')
    einschluss(t[25], r, '11.56888043753', '11.56888043754')
    einschluss(t[26], r, '11.58356367362', '11.58356367363')
    print('PASS | Zwei Enden H/2, eine umgelegte Verbindung, 35 Zeilen permutiert.')
    print('Gleiche Summe und w6 | 3.14734084719e-6 < w5-w4 < 3.14734084720e-6.')


def bindung(t, w, c, b, r):
    # Die Differenzzeilen aus I1.16 gelten unverändert für die fünf Enden.
    def aus(i):
        return {j:a for (k,j),a in c.items() if k == i and a and j not in Z}
    assert aus(0) == {1:1, 2:-9, 3:16, 4:-8, 5:-8, 6:-8, 16:-8}
    assert aus(1) == {2:1, 3:-9, 4:16, 5:16, 6:16, 16:16, 18:-8, 19:-8}
    assert 19 not in aus(17) and aus(16) == {**aus(17), 19:1}
    assert aus(20) == {**aus(17), 18:1} and aus(17)[18] == 1-EPS
    alpha = (b[20]-b[17])/EPS
    assert 0 < alpha < Q('5e-10')
    a, u, v = (lo(p,r) for p in (t[17]-t[16], t[18]-t[20], t[19]-1))
    assert min(a,u,v) > 0
    assert a*u*v-alpha*hi((t[19]-t[16])*(t[18]-1), r) > Q('.50')
    # Die Sternlösung hat dieselben Ausgangsmuster in diesen fünf Zeilen.
    assert all(w[j] == Poly() for j in Z)


def vorgaben(t, w, b):
    return [t[3]-b[3], w[16]-b[N+16], w[6]-b[N+6], w[5]-w[4]]


def flaeche(ref):
    b = ref[4]
    t, w, c, h, x = aufbau(ref, GLEICH, [Q(1, 5)]*5)
    zusatz = vorgaben(t, w, b)
    L, _, _, _ = beweis(h+zusatz, x, 39)
    y = [L[i].get((), Q()) for i in range(39)]
    # Drei unabhängige Referenzeinschlüsse und zwei unabhängige Zielkoordinaten.
    arg = h+[p-RHO*sym(-i-1) for i,p in enumerate(zusatz[:3])]+[zusatz[3]]
    arg[-2] -= Q('8e-6')*sym(-4)
    arg[-1] -= Q('2e-6')*sym(-5)
    U = transform(normiere(arg, y))
    center = [Poly(v)+Poly({k:a for k,a in p.items() if len(k)==1 and k[0]<0})
              for v,p in zip(y,U,strict=True)]
    F = transform(normiere(arg, center))
    r = propose(F)
    m, q = metriken(F, r)
    assert min(r)>0 and max(r)<Q('2e-15') and m<Q('.801') and q<Q('2.4e-6')
    L = {i:v+sym(i) for i,v in enumerate(center)}
    t, w = kontrolliere(t, w, c, L, r, b)
    bindung(t, w, c, b, r)
    assert all(lo(v, r)>4 and hi(v, r)<17 for v in t[25:])
    print('PASS | Fünf feste Enden H/5, Referenzsumme, 39 Gleichungen.')
    print('|w6-w6*| <= 8e-6 und |w5-w4| <= 2e-6, Bild < 0.801, q < 2.4e-6.')


def verschiebe(ref):
    b = ref[4]
    teile = [Q(k,60) for k in (13,13,13,12,9)]
    t, w, c, h, x = aufbau(ref, DREI, teile)
    zusatz = vorgaben(t, w, b)
    arg = h+[p-RHO*sym(-i-1) for i,p in enumerate(zusatz[:3])]+[zusatz[3]]
    for _ in range(9):
        T = transform(normiere(arg, x))
        diff = [Q(round(p.get((), Q())*10**82), 10**82) for p in T]
        if max(map(abs, diff)) < Q('1e-50'):
            break
        x = [v+u for v,u in zip(x,diff,strict=True)]
    else:
        raise AssertionError('Kein Mittelpunkt')
    r = [Q('1e-30')]*39
    m, q = metriken(T, r)
    assert m < Q('1.2e-17') and q < Q('2.4e-17')
    L = {i:v+sym(i) for i,v in enumerate(x)}
    t0, w0 = kontrolliere(t, w, c, L, r, b)
    bindung(t0, w0, c, b, r)
    # Freie Änderung zweier Geschwistergewichte, die dritte kompensiert beide.
    B, g = 16-9*t[2]+t[3], H*teile[0]
    u, v = sym(-4), sym(-5)
    d = [u,v,-u-v]
    tp, wp = t[:], w[:]
    tp[5] = tp[6] = tp[4]
    vorher = direkt(set(c), tp, wp)[0]
    for i, delta in enumerate(d):
        wp[i+4] += delta
        tp[i+25] -= B*delta/g
    # Die Produktform B*delta ist quadratisch, die Endgewichte sind konstant.
    assert direkt(set(c), tp, wp)[0] == vorher
    for i in range(3):
        einschluss(t0[i+25], r, '10.34', '10.40')
        assert lo(w0[i+4], r)>Q('.03') and hi(w0[i+4], r)<Q('.04')
        assert {k for k,j in c if j==i+25} == {0,1,2,3,4+i,15}
        assert all(hi(t0[k], r) < 4 for k,j in c if j==i+25)
    assert Q('10.34')-Q('1.16654')*Q('1.1e-6')/g > 4
    print('PASS | Fünf Enden (13,13,13,12,9)/60, 35 Polynomidentitäten.')
    print('Alle übrigen inneren Felder fest, Summe fest, max |delta_i| <= 1.1e-6.')


if __name__=='__main__':
    assert INFO == ('L',1941,0,1,2049) and N == 26
    ref = referenz()
    from sechs import differenzen
    differenzen(direkt(ref[2],ref[1][:N],ref[1][N:])[1])
    spiegel(ref)
    flaeche(ref)
    verschiebe(ref)
