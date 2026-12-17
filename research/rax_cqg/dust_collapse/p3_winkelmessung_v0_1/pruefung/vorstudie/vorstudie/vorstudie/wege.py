# SPDX-License-Identifier: Apache-2.0
"""Weltlinien und passive Marke bei einem neuen maximalen Ort X.

Die alte Senke 10 übergibt ihren Bestand ein einziges Mal. Es gibt keine
weiteren Quellen, Senken oder Seitenreserven. Getrennte Gegenprobe zur
globalen Neuminimierung des quadratischen Stromanteils aus #549, γ=1,
g=2⁻³⁸, Leser aus. Alle Feldwerte werden in der Vergleichsvariation fest
gehalten. Sie ist nur im nachträglich geöffneten Wegraum zulässig.
Der Feldtest auf kausale Zulässigkeit von X ist separat. Für die Kosten
genügen 0<w_X<1 und 0<t_X−t₁₀<16. Es werden keine neuen Feldwerte gewählt.
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parent
V = ROOT / "vorstudie"                   # #555
B = V / "vorstudie"                      # #554
C = B / "vorstudie" / "vorstudie"        # #552
K = C / "vorstudie" / "vorstudie"        # #550
sys.path.insert(0, str(K))
from kausal import graph0, closure, hasse, past, prefix, process, seal

M, A = Q(3,4), Q(1,16)
G, EPS, RAD = Q(1,2**38), Q(1,100), Q("1e-48")
S = Q(786361718748578919257229775609, 2*10**32)
ACTIVE = {0,1,2,3,5,6,7}


def load(f):
    return json.loads(f.read_bytes())


def paths(H, i, target):
    if i == target:
        yield ()
        return
    for a,b in sorted(H):
        if a == i:
            for tail in paths(H,b,target):
                yield ((a,b),) + tail


def divergence(flow, a):
    return sum(z*((i == a)-(j == a)) for (i,j),z in flow.items())


def check_fields(n, base, boxes):
    # Die vier alten Kanten des verdrängten Wegstücks. Das Intervall
    # von #554 ist in 10⁻⁷² angegeben, die Zentren aus #552 in Brüchen.
    x = list(map(Q,base["x"]))
    assert 0 < x[n+7]-RAD and x[n+7]+RAD < 1
    assert 0 < x[7]-x[19]-2*RAD and x[7]-x[19]+2*RAD < 16
    assert len(boxes) == 7
    for case in boxes.values():
        lo,hi = x[7]-RAD,x[7]+RAD
        assert len(case["Reihe"]) == 3
        for row in case["Reihe"]:
            t,v,_ = row["x"]
            left,right = (Q(a,10**72) for a in t)
            assert 0 < left-hi and right-lo < 16
            assert 0 < S*(1+Q(v[0],10**72)) <= S*(1+Q(v[1],10**72)) < 1
            lo,hi = left,right


def witness(old, new, y7):
    # Beide Wege sind bis einschliesslich 19 gleich. Die Mischterme an
    # 16 bleiben daher exakt gleich. Auch die passive Farbe bleibt liegen.
    old_tail = set(old)-set(new)
    new_tail = set(new)-set(old)
    m = len(new_tail)-2
    assert m in (0,1,2) and len(old_tail) == 5 and (19,21) in new_tail
    assert (16,19) in old and (16,19) in new
    delta = {e:-EPS for e in old_tail} | {e:EPS for e in new_tail}
    assert all(divergence(delta,i)==0 for i in {v for e in delta for v in e})
    # Ableitung neu minus alt. Die alte Route trägt y7 und viermal M.
    d0 = -len(new_tail) - ((y7-1)+4*(M-1))
    assert d0 == -m-y7
    # Weglassen der neu belasteten negativen Feldterme ist konservativ.
    upper = d0 + RAD + len(old_tail)*G*16**2/2
    assert upper < -m-Q("0.086039")
    # Unabhängige Auswertung der exakten endlichen Änderung ohne Feldterm.
    def phi(q):
        return q*q/2-q
    direct = (phi(y7-EPS)-phi(y7) + 4*(phi(M-EPS)-phi(M))
              + len(new_tail)*phi(EPS))
    assert direct == EPS*d0 + sum(z*z/2 for z in delta.values())
    assert direct + EPS*(upper-d0) < -Q("0.00051")


def main():
    if not __debug__:
        raise SystemExit("Assertions erforderlich")
    options = load(V/"daten/Ordnung.json")
    net = load(K/"vorstudie/daten/Netz.json")["Pfade"]
    packets = load(K/"daten/Transport.json")
    data = load(C/"daten/Gesamt.json")
    bands = load(B/"daten/Lastbereich.json")
    assert set(data) == set(bands) == {f"{n}_{w}" for n in (25,26) for w in (2042,2045,2051,2054)}
    frozen = multiple = alternatives = 0
    for tag,records in sorted(data.items()):
        n = int(tag[:2])
        N,H,E,Z = graph0(n)
        X = n  # neue Kennung ausserhalb der bisherigen Ordnung
        P = list(paths(H,0,10))
        assert len(P)==13 and json.loads(json.dumps(P))==net
        assert all(p[-3:]==((7,8),(8,9),(9,10)) for p in P)
        assert [i for i,p in enumerate(P) if (19,7) in p] == [7]
        assert P[7][4:6] == ((16,19),(19,7))
        old_edges = set().union(*P)
        base = records["frei"]
        check_fields(n,base,bands[tag])
        y = list(map(Q,base["wege"]))
        assert len(y)==13 and abs(sum(y)-M)<=len(ACTIVE)*RAD
        assert all(z>RAD if i in ACTIVE else z==0 for i,z in enumerate(y))
        assert min(y[6],y[7])-RAD>A+Q("0.02354")>A+EPS
        for parents in options[str(n)]:
            assert 10 in parents and len(set(parents))==len(parents)
            H1 = H | {(a,X) for a in parents}
            E1 = closure(N|{X},H1)
            assert hasse(N|{X},E1)==H1 and past(E1,16)==past(E,16)
            # Auf jeder alten direkten Kante bleibt der alte Strom. Nur 10
            # hatte Nettobestand M. Jeder andere Elternort muss null liefern.
            out = {(a,X):M*int(a==10) for a in parents}
            assert sum(out.values())==M and (10,X) in H1
            for p in P:
                assert all((sum((j==a)-(i==a) for i,j in p) == (a==10)) for a in parents)
            main_path = P[7]+((10,X),)
            diversions = [P[7][:5]+p for p in paths(H1,19,X) if p[0]==(19,21)]
            assert bool(diversions)==(len(parents)>1)
            for alt in diversions:
                assert set(alt[5:]).isdisjoint(old_edges|{(10,X)})
                assert alt[-1][0] in parents and all(e in H1 for e in alt)
                witness(main_path,alt,y[7])
                alternatives += 1
            for r in (Q(i,4) for i in range(5)):
                stamp = seal(prefix(n,r))
                assert stamp==packets[str(n)]["varianten"][f"{r}_0"]["sha16"]
                R,used,_ = process(N,H,Z,r=r)
                assert seal({i:R[i] for i in past(E1,16)})==stamp
                # Nur die Farbe aus #550 übernehmen, keine künstliche
                # Gleichverteilung der Trägermassen auf die beiden Äste.
                z = {(i,j):R[i].aus[k].marke for (i,k),j in used.items()}
                assert len(z)==len(used) and set(z)<=H
                for e in H:
                    assert z.get(e,0)==A*(r*(e in P[6][2:])+(1-r)*(e in P[7][2:]))
                assert y[7]-RAD-EPS>z[19,7] and y[6]-RAD>z[16,18]
                z[10,X] = A
                assert all(0<=z.get(e,0)<=v for e,v in out.items())
                assert all(divergence(z,i)==A*((i==2)-(i==X)) for i in N|{X})
                frozen += 1
                multiple += int(len(parents)>1)
    assert (frozen,multiple,alternatives)==(200,160,40)
    print("PASS 8 Präparationen · 40 Elternfälle · 200 Farbprüfungen · 160 mit mehreren Eltern")
    print("PASS 40 alternative Wege in 32 Seitenfällen · bei zulässigem X und freier Neuverteilung")
    print("     Richtungsableitung < −0,086039 · Änderung bei 1/100 < −0,00051")


if __name__=="__main__":
    main()
