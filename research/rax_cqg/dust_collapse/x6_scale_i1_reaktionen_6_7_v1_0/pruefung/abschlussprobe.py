# SPDX-License-Identifier: Apache-2.0
"""I1.16. Hälftige Enden mit gleicher Uhr, zehn stationäre Ordnungen."""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne Optimierung ausführen.')
REF = Path(__file__).resolve().parent / 'ref'
sys.path[:0] = [str(REF/'ref'), str(REF.joinpath(*(['ref']*6)))]
from gegenprobe import beweis, pruefe_felder
from zeugen import ordnung
from einzel import (Q, N, INFO, S, HALB, OFFEN, Z, FIDS, JIDS, Poly,
                    sub, lo, hi, daten, referenz, direkt)
import sekanten as sk
from sekanten import I

ZUSATZ = ((), (11,), (13,), (11, 13))
T = N-1
H = 2*HALB
FEST = {0: Q(1, 8), 1: Q(1, 8), 2: Q(1, 8), 3: Q(1, 8),
        7: sk.w7, T: H, **dict.fromkeys(Z, 0)}
FREI = tuple(j for j in range(N) if j not in FEST)
AUS = (*OFFEN, T)


def spalten(c, a, b):
    """Zusammenfassung bei gleicher Zeit. Abgleich mit beiden I1.5-Endspalten."""
    p = {j: {i: v for (i, k), v in c.items() if k == j and v} for j in range(N+1)}
    for j, extra in ((T, a), (N, b)):
        g = sk.endgraph(N, ZUSATZ[extra])[0]
        assert p[j] == g[T] and all(p[i] == g[i] for i in range(T))
    p[T] = {i: (p[T].get(i, 0)+p[N].get(i, 0))/Q(2) for i in p[T].keys() | p[N].keys()}
    del p[N]
    alt = sk.graph(N)[1][T]
    assert {i for i in range(T) if p[T].get(i, 0) != alt.get(i, 0)} <= {4,5,6,11,13}
    assert all(p[j].get(20, 0)-p[j].get(17, 0) == (sk.EPS if j == 18 else 0)
               for j in p)
    assert all(not (set(p[j]) & set(AUS)) for j in JIDS)
    return p


def eindeutig(p, t, r):
    """I1.5, §§ 3–5. Die Sternzeiten stammen hier direkt aus dem Punktbeweis."""
    sk.vorgrenzen()
    assert sk.stern(N, t[:N], r)
    # times gibt in jeder Zelle dieselbe globale Sekantenhülle rho zurück.
    rho = sk.times(N, 0)[1]
    assert set(rho) == set(JIDS) and rho[7].l == rho[7].h == 0
    tv = {i: I(lo(t[i], r), hi(t[i], r)) for i in JIDS}
    d = INFO[1]/10**6
    assert sk.D.l < d < sk.D.h
    n = len(JIDS)
    assert n == 2+len(AUS)+len(FREI) == 22

    def zeile(y, rand):
        # y^T A mit normierter Differenz an Stelle von Zeile 20.
        y = dict(zip(JIDS, y, strict=True))
        m, y[20] = y[20], Q()
        u, v = I(-y[3]), I(-y[7])
        prod, gew = [], []
        for j in range(N):
            if j in Z:
                continue
            c = {i: z*(y[i]-y.get(j, 0)) for i, z in p[j].items() if i in y}
            if j in AUS:
                prod.append(I(sum(c.values())))
            # Koeffizienten von u_j - t_i, mit u_j=0 an Ausgängen.
            l = {i: -z for i, z in c.items()}
            if j not in AUS:
                l[j] = sum(c.values())
            if j in FREI:
                w = sum((a*tv[i] for i, a in l.items()), I(0))
                if j == 18:
                    w += m*(tv[18]-tv[17])
                gew.append(w-m*d/sk.K*p[j].get(20, 0))
            if rand:
                w = I(FEST[j]) if j in FEST else I(0, 1)
                u += w*sum((a*rho[i] for i, a in l.items()), I(0))/S
                v += w*l.get(7, 0)/S
        return [u, v, *prod, *gew]

    unit = [[Q(i == j) for j in range(n)] for i in range(n)]
    Y = sk.inverse([[sk.mid(z) for z in zeile(e, False)] for e in unit])
    # Positive Skalierung für die Maximumsnorm wie in I1.5.
    scale = [1000,30000,10,3200,6400,1,40,40,80,1,630,1260,1,12,80,1,1,1,1,1,1,1]
    def betrag(z):
        return max(abs(z.l), abs(z.h))
    return max(sum(betrag(z-a)*s for z, a, s in zip(zeile(y, True), e, scale, strict=True))/v
               for y, e, v in zip(Y, unit, scale, strict=True))


def fall(a, b, ref, P):
    basis, z, G, x, _, _ = ref
    eltern = tuple(ZUSATZ[j]+(23, 24) for j in (a,b))
    E = ordnung(G, P, eltern)
    t, w = z[:N]+[z[T]], z[N:-1]+[Poly(HALB)]*2
    h, c = direkt(E, t, w)
    assert set(c) == E and len(h) == 35 and h[:13] == basis[:13]
    assert (h == basis) == (a == b == 3)
    assert all(w[i] == Poly(v) for i, v in FEST.items() if i != T)
    assert all(k >= 0 for p in h for ij in p for k in ij)
    # Eingangs- und Ausgangssummen werden unabhängig aus den Kanten gebildet.
    summen = []
    for i in (6, 7):
        eingang = w[i]*sum(v*(t[i]-t[j]) for (j,k), v in c.items() if k == i)
        soll = S*(t[7]-7) if i == 7 else Poly()
        ausgang = sum(v*(t[j]-w[j]*t[i] if j in OFFEN else w[j]*(t[j]-t[i]))
                      for (k,j), v in c.items() if k == i)
        assert ausgang-eingang-soll == h[len(FIDS)+JIDS.index(i)]
        summen.append(eingang+soll)
    L, r, m, q = beweis(h, x, 35)
    t = [sub(p, L) for p in t]
    w = [sub(p, L) for p in w]
    d = [w[i] if i in OFFEN else Poly(1) for i in range(N+1)]
    pruefe_felder(c, t, w, d, ref[4], r)
    assert t[T] == t[N] and w[T] == w[N] == Poly(HALB)
    k = eindeutig(spalten(c, a, b), t, r)
    werte = [sub(p, L) for p in summen]+[w[16], w[19], t[3], t[7], t[T], w[6]]
    assert m < Q('1.53e-21') and q < Q('3.06e-21') and k < Q('.205')
    return E, [I(lo(p, r), hi(p, r)) for p in werte]


def main():
    assert N == 26 and INFO == ('L', 1941, 0, 1, 2049)
    assert H == Q(1, 2**20) and S == 2**21 and len(FIDS) == 13
    ref = referenz()
    _, P, _, _ = daten(N)
    E, V = {}, {}
    for a,b in combinations_with_replacement(range(4), 2):
        E[a,b], V[a,b] = fall(a,b,ref,P)
    assert len(E) == len({frozenset(A) for A in E.values()}) == 10
    assert E[1,3] == E[3,3]-{(13,T)} and E[2,3] == E[3,3]-{(11,T)}
    assert E[1,3] - E[2,3] == {(11,T)} and E[2,3] - E[1,3] == {(13,T)}
    assert all({i for i, j in A if j == 6} == set(range(4)) for A in E.values())
    assert all((3,7) in A and (6,7) in A for A in E.values())
    d = {k: [a-b for a,b in zip(v, V[3,3], strict=True)] for k,v in V.items()}
    # Intervallschranken in Einheiten der letzten angegebenen Stelle.
    def ab(z, skala):
        n = (z.l*skala)//1
        assert n < z.l*skala <= z.h*skala < n+1
        return n
    print('33 | Werte x 10^16 ab', *(ab(z, 10**16) for z in V[3,3][:4]))
    skalen = (10**10, 10**8, 10**15, 10**16)
    print('AB | Differenz zu 33 ab | A6 x 10^10 | A7 x 10^8 | w16 x 10^15 | w19 x 10^16')
    for k in d:
        if k != (3,3):
            print('%d%d'%k, *(ab(z,s) for z,s in zip(d[k][:4], skalen, strict=True)))
    for j, grenzen in ((0, ('-1.57216e-6','-1.57215e-6')), (2, ('4.2780e-21','4.2781e-21'))):
        x,y = d[1,3][j:j+2]
        u,v = d[2,3][j:j+2]
        det = x*v-y*u
        assert Q(grenzen[0]) < det.l <= det.h < Q(grenzen[1])
    print('PASS | je Rang 2 der Differenzen fuer A6, A7 und w16, w19.')
    # Gleiche Anzahlen der Anschlüsse an 11 und 13 genügen nicht.
    for i,h in enumerate(('4.61e-5','0.0262','4e-9','5.25e-11')):
        z = V[1,2][i]-V[0,3][i]
        assert max(z.l, -z.h) > Q(h)
    trennung = ('3.9533e-8','1.02909e-3','2.196e-10','4.699e-12',
                '3.841e-11','4.907e-10','4.129e-10','3.3899e-8')
    assert len(list(combinations(V, 2))) == 45
    for v,w in combinations(V.values(), 2):
        for a,b,h in zip(v,w,trennung,strict=True):
            assert max(a.l-b.h, b.l-a.h) > Q(h)
    print('PASS | 10 Ordnungen, 45 Paare. Mindestabstaende A6 A7 w16 w19 t3 t7 T w6 >', *trennung)
    # Gemeinsame Meldung für beide Gewichte mit I1.6-Fehlergrenzen.
    ex,ey = Q('2.2e-9'), Q('5.3e-11')
    for a,b in combinations(((0,0),(0,2),(2,2)),2):
        assert V[b][2].l-V[a][2].h > 2*ex
    for j in range(3):
        gruppe = [v for k,v in V.items() if k.count(2) == j]
        for i,e in ((2,ex),(3,ey)):
            assert max(v[i].h for v in gruppe)-min(v[i].l for v in gruppe) < 2*e
    assert V[2,2][3].l-V[0,0][3].h > 2*ey
    assert max(v[3].h for k,v in V.items() if k != (2,2))-min(v[3].l for v in V.values()) < 2*ey
    print('PASS | 10 Meldungen exakt. Mit I1.6-Fehlerzielen 3 fuer das Paar, 2 allein fuer w19.')


if __name__ == '__main__':
    main()
