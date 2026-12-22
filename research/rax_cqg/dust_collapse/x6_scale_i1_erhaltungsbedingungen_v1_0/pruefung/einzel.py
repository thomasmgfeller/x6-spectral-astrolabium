# SPDX-License-Identifier: Apache-2.0
"""I1.9 · Ein einzelner Feldwert im Stamm bei zwei freien Endzeiten."""
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Bitte ohne -O starten.')
sys.path.insert(0, str(Path(__file__).resolve().parent/'ref'))
from starre import daten
from teilung import (Poly, sym, sub, lo, hi, iteration, system, transform,
                     metriken, schalte, S, Z, FENSTER, normiere, spalten,
                     ausgabe, TOL)
from boxen import aufbau15
from wachstum import quelle

N = 26
INFO = ('L', Q(1941), Q(), 1, Q(2049))
OFFEN = (8, 9, 10)
FIDS = (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, 23, 24)
JIDS = tuple(i for i in range(25) if i not in OFFEN)
RHO = Q('1e-76')
HALB = Q(1, 2**21)


def referenz():
    m, D, a, s, W = INFO
    assert a == 0 and schalte(m, D, s, 0)[-1] == W == 2049
    l, h = FENSTER[m]
    par = {-1: (2*D-l-h)/(h-l), -2: Q(), -3: Q()}
    assert all(abs(v) <= 1 for v in par.values())
    T, r, q, H0, _, frei, G, _, _, ursprung, status = aufbau15(m, s, (11, 13))
    H, _, frei2, G2, z = system(m, (11, 11, 11))
    assert status == 'OK' and G == G2 and frei == frei2
    assert H0 == normiere(H, ursprung) and len(H) == len(frei) == 35
    assert all(z[k] - sym(i) == Poly(z[k].get((), 0)) for i, k in enumerate(frei))
    v, err = iteration(T, r, q, par, steps=155, digits=115)
    assert max(err) < RHO
    x = [sub(p, par).get((), 0) + u for p, u in zip(ursprung, v, strict=True)]
    z = [sub(p, par) for p in z]
    assert all(not (p.keys() - {()}) for k, p in enumerate(z) if k not in frei)
    b = [sub(p, dict(enumerate(x))).get((), Q()) for p in z]
    assert b[-1] == 2*HALB
    return [sub(p, par) for p in H], z, G, x, b, set(frei)


def direkt(G, t, w):
    """Unabhängiger Neuaufbau der 35 Gleichungen aus der ganzen Ordnung."""
    m, D, a, s, W = INFO
    c = spalten(len(t), G)
    for e in ((15, 16), (16, 18), (17, 18), (18, 7)):
        c[e] -= Q('1e-11')
    c[22, 7] -= Q(89, 8)
    c[22, 21] += Q(19969, 256)
    F = {i: Poly(19) for i in FIDS}
    J = {i: Poly() for i in JIDS}
    for (i, j), u in c.items():
        if j in F:
            assert i not in OFFEN
            F[j] += u*(t[j]-t[i])*(t[j]-t[i])
        if i not in J:
            assert j not in J
            continue
        f = u*(t[j]-w[j]*t[i]) if j in OFFEN else u*w[j]*(t[j]-t[i])
        J[i] += f
        if j in J:
            J[j] -= f
    for i, v in enumerate(schalte(m, D, s, 0)[:3]):
        J[i] -= v
    J[3] += W-2048-S*(t[3]-Q(19, 6))
    J[7] -= S*(t[7]-7)
    for i in Z:
        J[i] -= quelle(i, D, a)
    return list(F.values()) + list(J.values()), c


def fixpunkt(H, x):
    """Rationale Mittelpunktsvorschläge, dann uniforme Kontraktionsprobe."""
    assert len(H) == len(x) == 36
    for _ in range(8):
        T = transform(normiere(H, x))
        u = [Q(round(p.get((), Q())*10**82), 10**82) for p in T]
        if max(map(abs, u)) < Q('1e-42'):
            break
        x = [a+b for a, b in zip(x, u, strict=True)]
    else:
        raise AssertionError('Kein Mittelpunkt')
    r = [Q('1e-30')]*len(x)
    m, q = metriken(T, r)
    assert m < Q('1.1e-13') and q < Q('2.1e-13')
    return {i: sym(i)+a for i, a in enumerate(x)}, r


def gleiche_zeiten(c, t, b, r):
    """Induktion bei exakt gleicher Uhr 3. Die zweite Wurzel ist getrennt."""
    bekannt = {0, 1, 2, 3, *Z}
    for j in FIDS:
        eingang = [(i, u) for (i, k), u in c.items() if k == j and u]
        assert all(i in bekannt for i, _ in eingang)
        p = sum(u*(t[j]+b[j]-2*t[i]) for i, u in eingang)
        e = abs(sum(u for i, u in eingang))*RHO
        assert lo(p, r) > e or hi(p, r) < -e
        bekannt.add(j)
    return bekannt


def ideal(eltern, P):
    x = frozenset(eltern).union(*(P[i] for i in eltern))
    assert x - frozenset().union(*(P[i] for i in x)) == set(eltern)
    assert not x.intersection((*OFFEN, 7, 25)) and 13 not in eltern
    return x


def pruefe(k, ref):
    H, z, G, x, b, frei = ref
    _, P, sp, alt = daten(N)
    eltern = ((23, 24), (4, 5, 6, 15)) if k == N+14 else ((12, 23, 24), (14, 23, 24))
    A, B = (ideal(v, P) for v in eltern)
    assert 13 not in A and (13 in B) == (k != N+14)
    E = {(i, j) for i, j in G if j < 25} | {(i, 25) for i in A} | {(i, 26) for i in B}
    t = z[:N] + [sym(len(H))]
    w = z[N:-1] + [Poly(HALB)]*2
    h = list(H)
    for l, i in enumerate(JIDS, len(FIDS)):
        h[l] += HALB*((sp[A][i]-2*sp[alt][i])*(t[25]-t[i]) + sp[B][i]*(t[26]-t[i]))
    kontrolle, c = direkt(E, t, w)
    assert h == kontrolle and k in frei
    # Nach Einsetzen des Präparats ist -1 frei für den einzigen Hilfsparameter.
    assert all(i >= 0 for p in h for ij in p for i in ij)
    if k in OFFEN:
        assert b[N+k] > RHO
        u = b[k]/b[N+k]
        assert RHO*(1+abs(u))/(b[N+k]-RHO) < Q('1e-70')
        h.append(t[k]-(u+Q('1e-70')*sym(-1))*w[k])
    else:
        h.append(z[k]-b[k]-RHO*sym(-1))
    shift, r = fixpunkt(h, x+[b[25]])
    t = [sub(p, shift) for p in t]
    w = [sub(p, shift) for p in w]
    assert all(w[i] == Poly() for i in Z)
    assert min(min(lo(p, r), 1-hi(p, r)) for i, p in enumerate(w) if i not in Z) > Q('9.4e-8')
    d = [w[i] if i in OFFEN else Poly(1) for i in range(27)]
    assert min(lo(t[j]*d[i]-t[i]*d[j], r) for i, j in E) > Q('2.4e-5')
    assert max(lo(t[25]-t[26], r), lo(t[26]-t[25], r)) > Q('1.5')
    gedeckt = {k}
    if k == 3:
        gedeckt |= gleiche_zeiten(c, t, b, r)
    for i, tol in zip((16, 19), TOL[:2], strict=True):
        p = w[i]-ausgabe(INFO, 'w'+str(i))
        if k == N+14:
            assert lo(p, r) > tol or hi(p, r) < -tol
        else:
            assert max(hi(p, r), -lo(p, r)) < tol
    def intervall(p):
        return '[%d,%d]' % (lo(p, r)*10**8//1, -(-hi(p, r)*10**8//1))
    name = 't'+str(k) if k < N else 'w'+str(k-N)
    print(name, intervall(t[25]), intervall(t[26]), 'II' if k == N+14 else 'I')
    return gedeckt


def main():
    ref = referenz()
    H, z, G, _, _, frei = ref
    assert H == direkt(G, z[:N], z[N:])[0]
    stamm = {i+offset for i in range(25) for offset in (0, N)}
    innen = {i+offset for i in JIDS for offset in (0, N)}
    assert len(innen) == 44 and len(stamm) == 50
    assert not frei.intersection({0, 1, 2, *Z})
    gedeckt = stamm-frei
    print('Einzelwert  10^8 t_A  10^8 t_B  Elternpaar')
    for k in (3, 7, *(N+i for i in FIDS)):
        gedeckt |= pruefe(k, ref)
    assert innen <= gedeckt
    for k in (*OFFEN, *(N+i for i in OFFEN)):
        gedeckt |= pruefe(k, ref)
    assert gedeckt == stamm
    print('PASS 21 Fixpunktbeweise, 44 innere und 6 offene Einzelwerte, keine direkten Links von 13.')


if __name__ == '__main__':
    main()
