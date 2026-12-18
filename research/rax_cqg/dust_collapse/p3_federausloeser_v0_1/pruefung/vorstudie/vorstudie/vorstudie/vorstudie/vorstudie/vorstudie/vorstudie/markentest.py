# SPDX-License-Identifier: Apache-2.0
"""Erhaltung der passiven Farbe trotz einer Reaktion im Zeit- und Materialfeld.

Alle Wege enthalten dieselben drei letzten Kanten. Verändert man nur die
späten Feldgrössen, ergibt die Stromkopplung von #549 eine identische
Änderung c des Gradienten auf jedem Weg. Auf der Ebene Σy = 3/4 gilt
c Σδy = 0. Das lässt aktive und inaktive Wegbedingungen sowie die Mischung
an 16 bestehen. Eine Verschiebung des Hilfsmultiplikators um −c ist bloss
eine Darstellung dieser Identität. Kein altes Ereignis muss geändert werden.
Vorausgesetzt sind die unveränderte Wegmenge, ein ausgeschalteter Leser
und keine eigene Weg- oder Farbkraft der neuen Halterung. Die untere
Kapazitätsgrenze beruht auf den in #552 geprüften Gleichgewichtsboxen.
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parent
V = ROOT / "vorstudie"
K = V / "vorstudie" / "vorstudie"
sys.path[:0] = [str(K), str(V / "kern")]
from kausal import A, M, graph0, pred, prefix, process, seal
from intervall import I, num
from kraft import S

RAD = Q("1e-48")
TAIL = ((7,8), (8,9), (9,10))
ACTIVE = {0,1,2,3,5,6,7}


def load(path):
    return json.loads(path.read_bytes())


def paths(H, i=0):
    if i == 10:
        yield ()
        return
    for edge in sorted(H):
        if edge[0] == i:
            for tail in paths(H, edge[1]):
                yield (edge,) + tail


def common_cost(n, x, case, j, P):
    # Direkte Änderung des Weggradienten für die Störbox aus #552.
    d = [num(0)] * (3*(j-8)) + [I(*b) for b in case["dx"]]
    assert len(d) == 9
    def box(i):
        return num(x[i]) + I(-10**24, 10**24)
    dt = {7:num(0), 8:d[0], 9:d[3], 10:d[6]}
    cost = {}
    for a,b in TAIL:
        gap = box(b) - box(a)
        delta = dt[b] - dt[a]
        dw = S * d[3*(b-8)+1]
        cost[a,b] = -(box(n+b)*delta*(2*gap+delta) + dw*(gap+delta)*(gap+delta))/(2**39)
    c = sum(cost.values(), num(0))
    assert not c.zero()
    for path in P:
        s = sum((cost.get(e, num(0)) for e in path), num(0))
        assert (s.a, s.b) == (c.a, c.b)


def main():
    if not __debug__:
        raise SystemExit("Assertions erforderlich")
    base = load(V / "daten/Gesamt.json")
    checks = load(V / "daten/Abgleich.json")
    tags = {f"{n}_{w}" for n in (25,26) for w in (2042,2045,2051,2054)}
    assert set(base) == set(checks) == tags
    stored = load(K / "daten/Transport.json")
    net = load(K / "vorstudie/daten/Netz.json")["Pfade"]
    tested = shifted = edges = 0
    reserve = Q(1)
    for tag in sorted(tags):
        n = int(tag.split("_")[0])
        N,H,E,Z = graph0(n)
        parents = pred(N,H)
        assert [parents[i] for i in (16,7,8,9,10)] == [(15,), (14,18,19,22), (7,), (8,), (9,)]
        P = list(paths(H))
        assert len(P) == 13 and json.loads(json.dumps(P)) == net
        assert all(p[-3:] == TAIL and not any(a in (8,9,10) or b in (8,9,10) for a,b in p[:-3]) for p in P)
        assert P[6][2:6] == ((2,15),(15,16),(16,18),(18,7))
        assert P[7][2:6] == ((2,15),(15,16),(16,19),(19,7))
        ref = base[tag]["frei"]
        y = list(map(Q,ref["wege"]))
        x = list(map(Q,ref["x"]))
        assert len(y) == len(P) and abs(sum(y)-M) <= len(ACTIVE)*RAD
        assert all(y[k]>RAD if k in ACTIVE else y[k]==0 for k in range(13))
        assert Q(ref["grenze"]["reserve"]) > 0
        lower = [v-RAD if k in ACTIVE else Q(0) for k,v in enumerate(y)]
        for mode in ("Quelle", "Bilanz"):
            for j in (8,9,10):
                for sign in ("-","+"):
                    common_cost(n, x, checks[tag][mode][str(j)+sign], j, P)
                    shifted += 1
        for r in (Q(i,4) for i in range(5)):
            before = prefix(n,r)
            stamp = seal(before)
            assert stamp == stored[str(n)]["varianten"][f"{r}_0"]["sha16"]
            R,used,_ = process(N,H,Z,r=r)
            assert seal({i:R[i] for i in before}) == stamp
            # Nur die Farbe aus #550 wird auf die zertifizierten Wege gelegt.
            color = {(i,j):R[i].aus[k].marke for (i,k),j in used.items()}
            assert len(color) == len(used) and set(color) <= H
            z = [Q(0)] * len(P)
            z[6:8] = [A*r,A*(1-r)]
            assert all(0 <= u <= v for u,v in zip(z,lower,strict=True))
            reserve = min(reserve, lower[6]-z[6], lower[7]-z[7])
            for e in H:
                assert color.get(e,0) == sum(z[k] for k,p in enumerate(P) if e in p[2:])
                edges += 1
            for i in N:
                incoming = sum(color.get((a,i),0) for a in parents[i])
                outgoing = sum(u for (a,_),u in color.items() if a == i)
                assert outgoing-incoming == A*((i==2)-(i==10))
            assert all(color[e] == A for e in TAIL)
            tested += 1
    assert (tested, shifted, edges) == (40,96,1700) and reserve > Q("0.02354")
    print("PASS 8 Präparationen · 13 Wege je Ordnung · 96 gemeinsame Kostenänderungen")
    print("PASS 40 Farbprüfungen · 1700 Kantenvergleiche · Marke 1/16 · Reserve je Farbweg > 0,02354")


if __name__ == "__main__":
    main()
