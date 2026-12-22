# SPDX-License-Identifier: Apache-2.0
"""Drei getrennte Bindungen an eine stationäre I1.6-Referenz. Exakte Arithmetik."""
from hashlib import sha256
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Bitte ohne -O starten.")
ROOT = Path(__file__).resolve().parents[1] / "ref"
manifest = (ROOT / "SHA256SUMS").read_bytes()
assert sha256(manifest).hexdigest() == "7b671e2a757105ba2330331e5ed3efea319a82f0a80df9cea9274ee5505b56bf"
for line in manifest.decode().splitlines():
    digest, name = line.split("  ", 1)
    assert sha256((ROOT / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(ROOT / "ref/ref/ref"))
from einzel import (N, Q, Poly, S, Z, HALB, INFO, JIDS, FIDS, OFFEN, RHO, sym, sub,
                    daten, direkt, referenz, fixpunkt, lo, hi, normiere, quelle, schalte)

assert INFO == ("L", 1941, 0, 1, 2049) and N == 26 and HALB == Q(1, 2**21)
assert len(FIDS) == 13 and len(JIDS) == 22 and RHO == Q("1e-76")
assert S == 2**21 and set(Z) == {15, 17, 20, 22} and OFFEN == (8, 9, 10)
ANFANG = sum(schalte("L", 1941, 1, 0)[:3])
assert sum(quelle(i, Q(1941), Q()) for i in Z) == quelle(15, Q(1941), Q()) == 0
I = {0, 1, 2, 15}
K = I | {16, 19}


def groessen(h, E, c, t, w):
    """Interne Beiträge kürzen sich in der Summe über die offenen Orte."""
    ende = set(range(25, len(t)))
    offen = set(OFFEN) | ende
    innen = set(JIDS)
    assert offen | innen == set(range(len(t))) and not offen & innen
    assert not any(i in offen and (j in innen or j in ende) for i, j in E)
    assert not any(i not in K and j in K for i, j in E)
    assert all(i not in ende for i, j in E)
    # t[j] an 8, 9, 10 bezeichnet die Rechenkoordinate X_j=w_j t_j.
    f = {(i, j): u * (t[j] - w[j]*t[i] if j in OFFEN else w[j]*(t[j]-t[i]))
         for (i, j), u in c.items() if i in innen}

    def zwischen(A, B):
        return sum((v for (i, j), v in f.items() if i in A and j in B), Poly())

    rest = dict(zip(JIDS, h[len(FIDS):], strict=True))
    stell = S*(t[3]+t[7]-Q(19, 6)-7) - (INFO[-1]-2048)
    assert zwischen(K, (innen | offen) - K) == ANFANG + sum(rest[i] for i in K)
    assert zwischen(innen, offen) == ANFANG + stell + sum(rest.values())
    # Bei festen Eingaben ist die Summe der offenen J gleich -ANFANG-stell.
    return {
        "Alle": t[3] + t[7],
        "Enden": -zwischen(innen, ende) / HALB,
        "Zufluss": -zwischen(I, {16, 19}),
        "C19": -zwischen(I, {19}),
        "t3": t[3], "t7": t[7], "w19": w[19],
    }


def einschluss(p, r, faktor=1):
    a, b = faktor*lo(p, r), faktor*hi(p, r)
    assert a <= b
    return a, b


def altbereich(g, x):
    um = normiere([g], x)[0]
    return einschluss(um, [RHO]*len(x))


def zeuge(tag, eltern, ref, alt, P, sp, ziele, Zalt):
    H, z, G, x, b, _ = ref
    A, B = (frozenset(v).union(*(P[i] for i in v)) for v in eltern)
    for a, v in zip((A, B), eltern, strict=True):
        assert a - frozenset().union(*(P[i] for i in a)) == set(v)
    assert A != B and A != Zalt and B != Zalt
    if tag == "Enden":
        assert A | B == Zalt
    E = {(i, j) for i, j in G if j < 25} | {(i, 25) for i in A} | {(i, 26) for i in B}
    t, w = z[:N] + [sym(35)], z[N:-1] + [Poly(HALB)]*2
    h, c = direkt(E, t, w)
    # Gegenprüfung aller 35 Gleichungen durch Ersatz beider Endbeiträge.
    vergleich = list(H)
    for k, i in enumerate(JIDS, len(FIDS)):
        vergleich[k] += HALB*((sp[A][i]-2*sp[Zalt][i])*(t[25]-t[i])
                              + sp[B][i]*(t[26]-t[i]))
    assert h == vergleich
    neu = groessen(h, E, c, t, w)
    a, b0 = alt[tag]
    mitte = (a + b0)/2
    radius = (2 if tag == "Alle" else 1000)*RHO
    assert mitte-radius <= a <= b0 <= mitte+radius
    eq = neu[tag] - mitte - radius*sym(-1)
    shift, r = fixpunkt(h + [eq], x + [b[25]])
    tn = [sub(p, shift) for p in t]
    wn = [sub(p, shift) for p in w]
    assert all(wn[i] == Poly() for i in Z)
    assert min(min(lo(p, r), 1-hi(p, r)) for i, p in enumerate(wn) if i not in Z) > Q("9.4e-8")
    den = [wn[i] if i in OFFEN else Poly(1) for i in range(27)]
    assert min(lo(tn[j]*den[i]-tn[i]*den[j], r) for i, j in E) > Q("2.1e-5")
    assert lo(tn[25]-tn[26], r) > Q("1.5")

    def delta(k, faktor):
        a1, b1 = einschluss(sub(neu[k], shift), r)
        a0, b0 = alt[k]
        lower, upper = sorted((faktor*(a1-b0), faktor*(b1-a0)))
        return lower, upper

    print(tag, "Eltern", *eltern)
    for k, unten in zip(("t3", "w19"), ziele, strict=True):
        low, high = delta(k, 10**20)
        assert unten < low <= high < unten+1, (tag, k)
        print("  Änderung", k, "mal 10^20 in", (unten, unten+1))
    for k, faktor in (("Alle", -S), ("Enden", HALB), ("Zufluss", 1), ("C19", 1)):
        if k == tag:
            print("  Bindung", k, "exakt für den Referenzwert")
            continue
        low, high = delta(k, faktor*10**16)
        assert high < 0 or low > 0
        print("  Änderung", k, "mal 10^16 in", (low//1, -(-high//1)))
    for i in (25, 26):
        low, high = einschluss(tn[i], r, 10**6)
        print("  Uhr", i, "mal 10^6 in", (low//1, -(-high//1)))


def main():
    ref = referenz()
    H, z, G, x, b, _ = ref
    h0, c0 = direkt(G, z[:N], z[N:])
    assert H == h0 and len(H) == 35 and len(x) == 35
    _, P, sp, Zalt = daten(N)
    assert Zalt == {i for i, j in G if j == 25}
    assert Zalt - frozenset().union(*(P[i] for i in Zalt)) == {11, 13, 23, 24}
    assert b[-1] == 2*HALB
    alt = {k: altbereich(v, x) for k, v in groessen(h0, G, c0, z[:N], z[N:]).items()}
    ab = ((12, 23, 24), (14, 23, 24))
    for tag, paar, ziele in (
        ("Alle", ab, (-1667793712, -276730698)),
        ("Enden", ((11, 23, 24), (13, 23, 24)), (-17498571342, 1223820257)),
        ("Zufluss", ab, (-3233689173, -155734936)),
    ):
        zeuge(tag, paar, ref, alt, P, sp, ziele, Zalt)
    print("PASS | Drei getrennte stationäre Gegenbeispiele bei exakt gleicher jeweiliger Summe.")


if __name__ == "__main__":
    main()
