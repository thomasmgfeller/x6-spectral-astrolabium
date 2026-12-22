# SPDX-License-Identifier: Apache-2.0
"""I1.13. Vorhersagegrenzen an den vereinigten strikten Vergangenheiten."""
from hashlib import sha256
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Ohne -O starten.")
ROOT = Path(__file__).resolve().parents[1] / "ref"
manifest = (ROOT / "SHA256SUMS").read_bytes()
assert sha256(manifest).hexdigest() == "ea71fae463160ff52716467f636af2ebd0e8ea06f22b628763a91f613010195a"
for line in manifest.decode().splitlines():
    digest, name = line.split("  ", 1)
    assert sha256((ROOT / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(ROOT / "ref/ref/ref"))
from zeugen import (INFO, N, HALB, S, OFFEN, RHO, Z, VOR, Q, Poly, sym, sub, lo, hi,
                    referenz, daten, vorgaben, ordnung, direkt, gleiche_uhren, fixpunkt)
from intervalle import I

P = VOR[3] | VOR[19]
U = P | {3, 19}
assert P == {0, 1, 2, 15, 16} and VOR[3] == {0, 1, 2}
assert INFO == ("L", 1941, 0, 1, 2049) and N == 26 and S == 2**21


def pruefe_ordnung(E, c, c0):
    assert all(i in U for i, j in E if j in U)
    assert all(i in P for i, j in E if j in P)
    assert {e: a for e, a in c.items() if e[1] in U} == {
        e: a for e, a in c0.items() if e[1] in U}
    gemeinsam = {j for i, j in E if i == 3} & {j for i, j in E if i == 19}
    assert gemeinsam == {7, 8, 9, 10, 23, 24, 25, 26}
    assert gemeinsam - {j for i, j in E if i in gemeinsam} == {7, 23, 24}


def felder(ref, E, c0):
    H, z, _, x, b, _ = ref
    t = z[:N] + [sym(35)]
    w = z[N:-1] + [Poly(HALB)]*2
    h, c = direkt(E, t, w)
    assert len(H) == len(h) == 35
    pruefe_ordnung(E, c, c0)
    # Einschluss des exakten, gemeinsamen w16 für den ganzen Hilfsbereich.
    shift, r = fixpunkt(h + [w[16] - b[N+16] - RHO*sym(-1)], x + [b[25]])
    t = [sub(p, shift) for p in t]
    w = [sub(p, shift) for p in w]
    gleiche_uhren(c, t, b, r)
    assert all(w[i] == Poly() for i in Z)
    assert min(min(lo(p, r), 1-hi(p, r)) for i, p in enumerate(w) if i not in Z) > Q("9.4e-8")
    den = [w[i] if i in OFFEN else Poly(1) for i in range(27)]
    assert min(lo(t[j]*den[i]-t[i]*den[j], r) for i, j in E) > Q("2.4e-5")

    def box(p):
        return I(lo(p, r), hi(p, r)).raster(10**50)

    return c, list(map(box, t)), list(map(box, w))


def faktor(c, j, t, g):
    return sum(u*(t[j]-t[i])*(g(t[j])-g(t[i])) for (i, k), u in c.items() if k == j)


def grenze(x, unter, faktor):
    assert unter < x.l*faktor <= x.h*faktor < unter+1
    return x.ints(faktor)


def main():
    ref = referenz()
    H, z, G, _, b, frei = ref
    vorgaben(z, b, frei, G)
    _, vor, _, Zalt = daten(N)
    paar = (11, 13, 23, 24)
    assert Zalt == frozenset(paar).union(*(vor[j] for j in paar))
    EE = [ordnung(G, vor, p) for p in ((paar, paar), ((12, 23, 24), (14, 23, 24)),
                                        ((12, 13, 23, 24), (14, 23, 24)))]
    assert EE[2] == EE[1] | {(13, 25)} and (13, 25) not in EE[1]
    h, c0 = direkt(EE[0], z[:N]+[z[25]], z[N:-1]+[Poly(HALB)]*2)
    assert h == H == direkt(G, z[:N], z[N:])[0]
    pruefe_ordnung(EE[0], c0, c0)
    t0 = [I(v-RHO, v+RHO) for v in b[:N]] + [I(b[25]-RHO, b[25]+RHO)]
    w0 = [I(v-RHO, v+RHO) for v in b[N:-1]] + [I(HALB)]*2
    b16, b19 = [faktor(c0, j, t0, lambda u: u*u) for j in (16, 19)]
    gamma, beta = -b16/19, b19-b16
    tau, y = Q(19, 6), t0[3]

    def g(v):
        return (v-tau)*(v+tau-gamma)

    dg = 2*y-gamma
    hp = (dg*(S*(y-tau)-1) + S*g(y)
          + sum(a*(g(y)-g(t0[i])+(y-t0[i])*dg) for (i,j), a in c0.items() if j == 3)/8)

    def schnitt(c, t, w):
        q, k = I(0), I(0)
        for (i, j), a in c.items():
            if i in U and j not in U:
                # Bei 8,9,10 steht im Vektor t die Koordinate w_j t_j.
                f = a*(t[j]-t[i]*w[j] if j in OFFEN else w[j]*(t[j]-t[i]))
                q += f
                k += g(t[i])*f
        h3 = g(t[3])*(S*(t[3]-tau)-1) + faktor(c, 3, t, g)/8
        return q, k, k-h3

    stern = schnitt(c0, t0, w0)
    anker = []
    for nr, E in enumerate(EE[1:]):
        c, t, w = felder(ref, E, c0)
        q, k, r = (v-u for v, u in zip(schnitt(c, t, w), stern, strict=True))
        for rest in (q-S*(t[3]-y), r-beta*(w[19]-w0[19])):
            assert -Q("1e-20") < rest.l <= 0 <= rest.h < Q("1e-20")
        anker.append((-q, k, r, k-q*hp/S))
        print(f"V{nr} | Änderungen Q, K, K-H, K-h*Q mal 10^20",
              *(v.ints(10**20) for v in (q, k, r, k-q*hp/S)))

    v0, v1 = anker
    for name, werte, unten in (
        ("V0 und V1", [b-a for a, b in zip(v0, v1, strict=True)],
         (31819288, 13290878, 28715703, 28734527)),
        ("Referenz und V1", v1, (65291877, 27271029, 58923448, 58948984)),
    ):
        print(name, "| Halbe Abstände für Q, K, K-H, K-h*Q mal 10^12, 10^17, 10^18, 10^18",
              *(grenze(x/2, n, 10**p) for x, n, p in zip(werte, unten, (12,17,18,18), strict=True)))
    a, b = v0[:2]
    u, v = v1[:2]
    l = a/u
    assert 0 < l.l <= l.h < 1
    print("Optimale Zentrierung mal 10^14", grenze(-v/u, -417678752, 10**14))
    print("Kleinster maximaler Fehler mal 10^22", grenze((l*v-b)/2, 63796984, 10**22))
    print("PASS | Exakte Bindung von w16, getrennte Antworten und universelle lineare Zentrierung.")


if __name__ == "__main__":
    main()
