# SPDX-License-Identifier: Apache-2.0
"""I1.14 · Vollständige stationäre Gegenproben bei freier Wahl der Endeltern."""
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne -O ausführen.')
sys.path.insert(0, str(Path(__file__).resolve().parent.joinpath(*(['ref']*6))))
from einzel import (N, INFO, Q, HALB, RHO, Poly, sym, lo, hi, sub, Z, FIDS, JIDS,
                    OFFEN, daten, direkt, normiere, transform, metriken, referenz)

H = 2*HALB
K = {0, 1, 2, 15, 16, 17, 19, 20, 22}


def ordnung(G, P, eltern):
    E = {(i, j) for i, j in G if j < 25}
    for j, gruppe in enumerate(eltern, 25):
        U = frozenset(gruppe).union(*(P[i] for i in gruppe))
        assert U - frozenset().union(*(P[i] for i in U)) == set(gruppe)
        assert not U.intersection((*OFFEN, 7, 25, 26))
        E.update((i, j) for i in U)
    assert {i for i, j in E if j == 21} == K
    return E


def beweis(h, x, grad):
    """Mittelpunkt vorschlagen und die vollständige Box exakt einschliessen."""
    assert len(h) == len(x) == grad
    for _ in range(10):
        T = transform(normiere(h, x))
        u = [Q(round(p.get((), Q())*10**82), 10**82) for p in T]
        if max(map(abs, u)) < Q('1e-50'):
            break
        x = [a+k for a, k in zip(x, u, strict=True)]
    else:
        raise AssertionError('Kein Mittelpunkt')
    r = [Q('1e-30')]*grad
    m, q = metriken(T, r)
    assert m < Q('1e-17') and q < Q('2e-17')
    return {i: sym(i)+a for i, a in enumerate(x)}, r, m, q


def einschluss(p, r, links, rechts):
    assert Q(links) < lo(p, r) <= hi(p, r) < Q(rechts)


def pruefe_felder(c, t, w, d, b, r):
    """t[i]/d[i] ist die physische Modelluhr. d ist überall positiv."""
    assert all(w[i] == Poly() for i in Z)
    assert all(lo(v, r) > 0 for v in d)
    assert min(min(lo(v, r), 1-hi(v, r)) for i, v in enumerate(w)
               if i not in Z) > Q('1e-8')
    assert min(lo(t[j]*d[i]-t[i]*d[j], r) for i, j in c) > Q('1e-6')
    # Exakte Zeitgleichheit durch Faktorisieren der Differenz beider F-Zeilen.
    bekannt = {0, 1, 2, *Z}
    for i in bekannt:
        assert t[i] == Poly(b[i]) and w[i] == Poly(b[N+i])
    for j in (16, 19, 21):
        eingaenge = [(i, v) for (i, k), v in c.items() if k == j and v]
        assert all(i in bekannt for i, v in eingaenge)
        p = sum(v*(t[j]+b[j]-2*t[i]) for i, v in eingaenge)
        err = abs(sum(v for i, v in eingaenge))*RHO
        assert lo(p, r) > err + Q('.007') or hi(p, r) < -err - Q('.007')
        bekannt.add(j)
    assert bekannt == K | {21}


def anteile(ref):
    basis, z, G, x, b, frei = ref
    _, P, sp, alt = daten(N)
    E = ordnung(G, P, ((13, 23, 24), (19, 22)))
    E0 = ordnung(G, P, ((11, 13, 23, 24), (11, 13, 23, 24)))
    # Die bisherige Koordinate für t_T dient jetzt als X_A = lambda*t_A.
    # Die beiden weiteren Variablen sind X_B = (1-lambda)*t_B und lambda.
    lam = sym(36)
    X = [z[25], sym(35)]
    w = z[N:-1]+[H*lam, H*(1-lam)]
    # Beide Referenzenden tragen exakt dieselben Anteile wie der Gegenzeuge.
    assert direkt(E0, z[:25]+[z[25]]*2, w)[0] == basis
    # Die Zeitanteile werden erst nach Bildung von -c_ij w_j t_i addiert.
    h, c = direkt(E, z[:25]+[Poly()]*2, w)
    for l, i in enumerate(JIDS, len(FIDS)):
        h[l] += H*sum(c.get((i, j), 0)*X[j-25] for j in (25, 26))
        assert h[l] == basis[l]+H*(
            c.get((i, 25), 0)*(X[0]-lam*z[i])
            + c.get((i, 26), 0)*(X[1]-(1-lam)*z[i])
            - sp[alt][i]*(z[25]-z[i]))
    assert h[:len(FIDS)] == basis[:len(FIDS)]
    assert N+16 in frei and N+19 in frei and all(k >= 0 for p in h for ij in p for k in ij)
    for par, i in ((-1, 16), (-2, 19)):
        h.append(z[N+i]-b[N+i]-RHO*sym(par))
    start = x+[b[25]/2, Q(1, 2)]
    (idx,) = (k[0] for k in z[25] if k)
    start[idx] -= b[25]/2
    shift, r, m, q = beweis(h, start, 37)
    assert m < Q('4e-20') and q < Q('7e-20')
    t = [sub(p, shift) for p in z[:25]+X]
    w = [sub(p, shift) for p in w]
    d = [w[i] if i in OFFEN else Poly(1) for i in range(25)] + [w[i]/H for i in (25, 26)]
    pruefe_felder(c, t, w, d, b, r)
    assert d[25]+d[26] == Poly(1)
    einschluss(d[25], r, '.97627219007179', '.97627219007180')
    for i, l, u in ((25, '8.487228488232', '8.487228488233'),
                    (26, '7.371599993664', '7.371599993665')):
        assert lo(t[i]-Q(l)*d[i], r) > 0 and hi(t[i]-Q(u)*d[i], r) < 0
    delta = b[N+21]-w[21]
    assert lo(delta, r)-RHO > Q('4.22678865453e-8')
    assert hi(delta, r)+RHO < Q('4.22678865455e-8')
    print('PASS 37 Gleichungen | gemeinsamer Anteil 0.97627219007179... | '
          '4.22678865453e-8 < w21* - w21 < 4.22678865455e-8')


def haelften(ref):
    _, z, G, x, b, _ = ref
    _, P, sp, alt = daten(N)
    h, paare = [], []
    for k, eltern in enumerate((((14, 23, 24), (12, 23, 24)),
                                ((13, 23, 24), (13, 15, 17, 20)))):
        E = ordnung(G, P, eltern)
        # Getrennte Koordinaten 0 bis 35 bzw. 36 bis 71, gleiche Präparation.
        L = {i: sym(i+36*k) for i in range(36)}
        t = [sub(p, L) for p in z[:N]+[sym(35)]]
        w = [sub(p, L) for p in z[N:-1]+[Poly(HALB)]*2]
        g, c = direkt(E, t, w)
        assert len(g) == 35 and set(c) == E
        for j in (25,26):
            delta={i:(sp[alt][i],c.get((i,j),0)) for i in K|{18,21,23,24}
                   if sp[alt][i]!=c.get((i,j),0)}
            assert delta==({15:(0,1),17:(0,1),19:(-8,0),20:(0,1),21:(16,0),
                            22:(-8,0),23:(1,0),24:(1,0)} if k==1 and j==26 else {})
        h.extend(g)
        paare.append((t, w, c))
    h.extend(paare[0][1][i]-paare[1][1][i] for i in (16, 19))
    assert {i for p in h for ij in p for i in ij} == set(range(72))
    shift, r, m, q = beweis(h, 2*(x+[b[25]]), 72)
    assert m < Q('4e-19') and q < Q('8e-19')
    w21 = []
    eingaben=[]
    uhren = (('7.663162786907', '9.157056929122'),
             ('11.583553916109', '10.376420917774'))
    for k, (t, w, c) in enumerate(paare):
        t = [sub(p, shift) for p in t]
        w = [sub(p, shift) for p in w]
        d = [w[i] if i in OFFEN else Poly(1) for i in range(27)]
        pruefe_felder(c, t, w, d, b, r)
        assert w[25] == w[26] == Poly(HALB)
        for j, l in enumerate(uhren[k], 25):
            einschluss(t[j], r, l, Q(l)+Q('1e-12'))
        einschluss(w[16], r, '.04095346602300', '.04095346602301')
        einschluss(w[19], r, '.00653591078522', '.00653591078523')
        assert hi(w[16], r) < b[N+16]-RHO and hi(w[19], r) < b[N+19]-RHO
        w21.append(w[21])
        eingaben.append(tuple((hi(w[i],r)+lo(w[i],r))/2 for i in (16,19)))
    einschluss(w21[0], r, '.012492056437206', '.012492056437207')
    einschluss(w21[1], r, '.012492003025664', '.012492003025665')
    einschluss(w21[0]-w21[1], r, '5.34115428294e-8', '5.34115428295e-8')
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    from ort21 import lese
    q=lese({i:b[i] for i in K},*eingaben[0],Q('-.187'),Q('3.465'),1)['w21']
    assert max(abs(hi(w21[0],r)-q),abs(lo(w21[0],r)-q))<Q('1e-26')
    assert q-hi(w21[1],r)>Q('5.34115428294e-8')
    print('PASS 72 Gleichungen | je H/2 | '
          '5.34115428294e-8 < w21(X) - w21(Y) < 5.34115428295e-8')


if __name__ == '__main__':
    assert N == 26 and INFO == ('L', 1941, 0, 1, 2049)
    assert H == Q(1, 2**20) and RHO == Q('1e-76')
    assert len(FIDS) == 13 and len(JIDS) == 22
    ref = referenz()
    anteile(ref)
    haelften(ref)
