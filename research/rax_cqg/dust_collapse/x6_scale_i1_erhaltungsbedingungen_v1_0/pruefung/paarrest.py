# SPDX-License-Identifier: Apache-2.0
"""I1.9 · Gemeinsame Bindung von t3 und w19 bei endlichem Gleichungsrest."""
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Bitte ohne -O starten.')
sys.path.insert(0, str(Path(__file__).resolve().parent))
from einzel import (N, Q, Z, INFO, HALB, FIDS, JIDS, OFFEN, RHO, TOL,
                    Poly, sym, sub, lo, hi, daten, ausgabe, referenz,
                    direkt, fixpunkt, gleiche_zeiten)

# Eltern, Vergleichbarkeit mit 13, Endzeiten in 10^-6, R17 in 10^-28.
FAELLE = (
    ((12, 23, 24), (14, 23, 24), (False, True), (9221241, 7598978), (9146, 9149)),
    ((12, 13, 23, 24), (14, 23, 24), (True, True), (9238817, 7581402), (17803, 17806)),
    ((23, 24), (11, 23, 24), (False, False), (7283193, 9537025), (54588, 54592)),
)


def pruefe(ref, fall, polynom):
    H, z, G, x, b, frei = ref
    assert {3, N+19} <= frei
    elternA, elternB, erreichbar, zeiten, rest = fall
    _, P, sp, alt = daten(N)

    def ideal(eltern):
        U = frozenset(eltern).union(*(P[i] for i in eltern))
        assert U - frozenset().union(*(P[i] for i in U)) == set(eltern)
        assert not U.intersection((7, *OFFEN, 25))
        return U

    A, B = ideal(elternA), ideal(elternB)
    assert (13 in A, 13 in B) == erreichbar
    assert 13 in alt and 13 not in elternB
    E = {(i, j) for i, j in G if j < 25} | {(i, 25) for i in A} | {(i, 26) for i in B}
    t = z[:N] + [sym(len(H))]
    w = z[N:-1] + [Poly(HALB)]*2
    h, c = direkt(E, t, w)
    assert h[:len(FIDS)] == H[:len(FIDS)]
    for l, i in enumerate(JIDS, len(FIDS)):
        assert h[l] == H[l] + HALB*((sp[A][i]-2*sp[alt][i])*(t[25]-t[i])
                                     + sp[B][i]*(t[26]-t[i]))
    assert all(i >= 0 for p in h for ij in p for i in ij)
    u, v = (len(FIDS)+JIDS.index(i) for i in (17, 20))
    # Die Originalzeilen h[u], h[v] bleiben zur Kontrolle erhalten.
    M = h.copy()
    M[u] = h[u]+h[v]
    if polynom:
        uhr, gewicht = ausgabe(INFO, 't3'), ausgabe(INFO, 'w19')
    else:
        uhr, gewicht = b[3]+RHO*sym(-1), b[N+19]+RHO*sym(-2)
    M[v] = t[3]-uhr
    M.append(w[19]-gewicht)
    shift, r = fixpunkt(M, x+[b[25]])
    t = [sub(p, shift) for p in t]
    w = [sub(p, shift) for p in w]
    assert all(w[i] == Poly() for i in Z)
    assert min(min(lo(p, r), 1-hi(p, r)) for i, p in enumerate(w) if i not in Z) > Q('9.4e-8')
    d = [w[i] if i in OFFEN else Poly(1) for i in range(27)]
    assert min(lo(t[j]*d[i]-t[i]*d[j], r) for i, j in E) > Q('2.4e-5')
    assert max(lo(t[25]-t[26], r), lo(t[26]-t[25], r)) > Q('1.5')
    for p, a in zip(t[25:], zeiten, strict=True):
        assert a < lo(p, r)*10**6 <= hi(p, r)*10**6 < a+1
    for i, tol in zip((16, 19), TOL[:2], strict=True):
        p = w[i]-ausgabe(INFO, 'w'+str(i))
        assert -tol < lo(p, r) <= hi(p, r) < tol
    if not polynom:
        assert gleiche_zeiten(c, t, b, r) == set(range(25))-{7, *OFFEN}
    # Beide Reste einzeln an den ursprünglichen Gleichungen einschliessen.
    for p in (h[u], -h[v]):
        a = sub(p, shift)
        assert rest[0] < lo(a, r)*10**28 <= hi(a, r)*10**28 < rest[1] < 7*10**7
    print('I1.6' if polynom else 'stationär', elternA, elternB,
          '10^6 t_A,t_B ab', *zeiten, '10^28 R17 und -10^28 R20 in', rest)


def main():
    assert INFO == ('L', Q(1941), Q(), 1, Q(2049)) and N == 26
    ref = referenz()
    H, z, G, _, _, _ = ref
    assert H == direkt(G, z[:N], z[N:])[0]
    for fall in FAELLE:
        for polynom in (False, True):
            pruefe(ref, fall, polynom)
    print('PASS t3 und w19 gemeinsam, sechs Fixpunktbeweise. Nur R17 und R20 ungleich null.')


if __name__ == '__main__':
    main()
