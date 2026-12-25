# SPDX-License-Identifier: Apache-2.0
"""I1.31 · Transfer der unveränderten I1.28-Regel auf archivierte Uhrboxen."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json
import runpy
import sys

if not __debug__:
    raise SystemExit("Bitte ohne Optimierung starten.")

HERE = Path(__file__).resolve().parent
REF = HERE.parent / "ref"
sys.path.insert(0, str(REF / "ref/ref/bestand22"))
import bestand as b

EPS = Q(1, 262144)
reading = runpy.run_path(str(HERE.parent / "a28/test.py"))["reading"]


def read(path, expected):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == expected, path
    return json.loads(raw)


def plus(x, y):
    return x[0] + y[0], x[1] + y[1]


def scale(a, x):
    return (a*x[0], a*x[1]) if a >= 0 else (a*x[1], a*x[0])


def diff(x, y):
    return x[0] - y[1], x[1] - y[0]


def show(x):
    # Nach aussen auf 14 Dezimalstellen. Auch negative Grenzen bleiben exakt.
    d = 10**14
    def val(z):
        return ("-" if z < 0 else "") + f"{abs(z)//d}.{abs(z)%d:014d}"
    return "[" + val(x[0]*d//1) + ", " + val(-((-x[1]*d)//1)) + "]"


def check_order(n, edges, expected, c=None):
    """Strikte Relation inklusive der Paare mit verschwindendem Schichtterm."""
    assert all(0 <= i < n and 0 <= j < n and i != j for i, j in edges)
    pred = [{i for i, k in edges if k == j} for j in range(n)]
    assert all(pred[i] < pred[j] for i, j in edges)
    matches = {}
    for j, p in enumerate(pred):
        if len(p) != 3:
            continue
        a, m, h = sorted(p, key=lambda k: len(pred[k]))
        if [pred[a], pred[m], pred[h]] != [set(), {a}, {a, m}]:
            continue
        coeff = tuple(layer(edges, i, p) if c is None else c[i, j] for i in (a, m, h))
        if coeff == (16, -9, 1):
            matches[j] = (a, m, h)
    assert matches == {3: (0, 1, 2), 15: (0, 1, 2)}

    # Nach Grösse geordnete Durchmusterung aller Ideale, Mehrfachwege entfallen.
    masks = [sum(1 << i for i in p) for p in pred]
    both = sum(1 << i for i in matches)
    ideals, count, together = {0}, 0, 0
    for _ in range(n+1):
        count += len(ideals)
        together += sum(x & both == both for x in ideals)
        ideals = {x | (1 << i) for x in ideals for i, mask in enumerate(masks)
                  if not (x >> i) & 1 and x & mask == mask}
    assert not ideals and (len(edges), count, together) == expected
    return matches


def layer(edges, i, past):
    k = sum((i, h) in edges for h in past)
    return (1, -9, 16, -8, 0)[min(4, k)]


def boxes(raw):
    out = [tuple(map(Q, row)) for row in raw]
    assert all(l <= u for l, u in out)
    return out


def transfer(name, matches, t, w, failure):
    """Nur positive bzw. nichtpositive Gesamtintervalle sind entscheidbar."""
    assert w[2] == w[3] == (Q(1, 8),)*2 and w[15] == (0, 0)
    tested = {}
    for j, (a, m, h) in matches.items():
        assert t[a][1] < t[m][0] and t[m][1] < t[h][0] and t[h][1] < t[j][0]
        L, T = diff(t[h], t[m]), diff(t[j], t[h])
        r = diff(T, L)
        assert r[0] > 4*EPS or r[1] <= -4*EPS
        predicted = w[h] if r[0] > 0 else (Q(0),)*2
        # Unveränderte I1.28-Implementierung an den zwei Extrempunkten.
        local = {(a,m): 1, (a,h): -9, (m,h): 1, (a,j): 16, (m,j): -9, (h,j): 1}
        for side in (0, 1):
            obs = {m: t[m][side], h: t[h][1-side], j: t[j][side]}
            assert obs[j] - 2*obs[h] + obs[m] == r[side]
            assert reading(local, j, obs, {h: w[h][side]}) == predicted[side]
        assert (predicted != w[j]) == (failure and j == 15)
        tested[j] = predicted[0]
        if j == 15 and failure:
            assert r[0] - 4*EPS > Q(".00652")
            d = (Q(19), Q(19))
            for k, factor in zip((a, m, h), (16, -9, 1), strict=True):
                l, u = diff(t[j], t[k])
                assert 0 < l <= u
                d = plus(d, scale(factor, (l*l, u*u)))
            assert d[0] > 128
        if j == 15 and not failure:
            assert r[1] <= -Q(".01561")
        print(name, "Ziel", j, "| L", show(L), "T", show(T),
              "T-L", show(r), "| Regel", tested[j], "Archiv", w[j][0])
    assert sum(tested.values()) == (Q(1, 4) if failure else Q(1, 8))

    # Separate Kontrollfrage aus I1.28, Abschnitt 3. Der Vergleich braucht
    # beide Uhren. Die vorherigen lokalen Ausgaben werden nicht geändert.
    gap = t[3][0] - t[15][1]
    bracket = 8*(t[3][0]+t[15][0]) - 32*t[0][1] + 18*t[1][0] - 2*t[2][1]
    assert gap > Q(".1577") and gap*bracket/2 > Q("4.99")


def receiver_check(edges, past, t, heavy):
    """Alle neuen Empfänger haben dieselbe Spalte, denselben Zeitpunkt und w=0."""
    time = plus(scale(Q(7, 16), t[3]), scale(Q(9, 16), t[7]))
    d = (Q(19), Q(19))
    for i in past:
        l, u = diff(time, t[i])
        assert 0 < l <= u
        d = plus(d, scale(layer(edges, i, past), (l*l, u*u)))
    assert d[0] > Q("12.4125" if heavy else "11.1208")


def main():
    p = HERE / "quellen"
    A = read(p/"N22.json", "c75c0c97c1b536d0140d77b4f01d8bfa0a2aab487a1b05a2b58f2ebf23159c2f")
    B = read(p/"N23.json", "9a93196f40b528369cdbdb6498c3058d2570a7330949d0f137a48e97b39820ea")
    assert A["order_id"] == B["Ordnung_N22"] == "216141/229383/0/+"
    r22 = set(map(tuple, A["relation"]))
    r23 = r22 | {(i, 22) for i in B["Vergangenheit_22"]} | {(22, j) for j in B["Zukunft_22"]}
    assert B["Zusatzkoeffizienten"] == {"lambda": "100", "eta": "-89/8"}
    m22 = check_order(22, r22, (152, 337, 248))
    m23 = check_order(23, r23, (161, 434, 323))

    # Die Ordnung der alten N23-Präparation stimmt mit dem Stamm überein.
    # Die Korrektur an 22→21 ist verschieden und liegt ausserhalb der Zielspalten.
    model_file, = REF.rglob("Modell.json")
    M, _ = read(model_file, "785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3")
    for s, expected in ((-1, (190, 470, 359)), (1, (205, 506, 395))):
        e, c, _, times, *_ = b.system(s, [0, 0, 0], 1941, 0, 2049, -3)
        n = e + 1
        core = set(map(tuple, M[str(n)]["E"]))
        assert {ij for ij in core if max(ij) < 23} == r23
        assert {ij for ij in c if max(ij) < n} == core
        assert c[22, 21] == 1 + Q(19969, 256)
        assert len(times) == n+2
        for j in (1, 2, 3, 15):
            past_j = {i for i, k in core if k == j}
            assert all(layer(core, i, past_j) == c[i, j] for i in past_j)
        check_order(n, core, expected, c)
        # I1.18 hatte zwei gleiche Endspalten. N26 nahm 11 und 13 hinzu.
        paired = core | ({(11, e), (13, e)} if s == 1 else set())
        check_order(n, paired, (207, 498, 387) if s == 1 else expected)
        paired = paired | {(i, e+1) for i, j in paired if j == e}
        check_order(n+1, paired, (225, 518, 407) if s == 1 else (205, 506, 395))
        check_order(n+2, set(c), (198, 1402, 1121) if s == -1 else (213, 1546, 1265), c)
    print("PASS | N25/N26 und beide Ordnungen mit zwei Hilfsenden | je zwei Zielspalten")

    for name in ("heavy", "light"):
        a = A[name]
        transfer("N22 "+name, m22, boxes(a["clock_box"]), boxes(a["weight_box"]), True)
    print("N22 | Regel widerlegt bei Ziel 15 in beiden Präparationen | D15 > 128")

    past = {21} | {i for i, j in r23 if j == 21}
    assert len(past) == 10 and all(i != 21 for i, j in r23)
    for name in ("heavy", "light"):
        for kind in ("Nennpunkt", "Parameterrechteck"):
            z = B["Randpraeparationen"][name]["Zwei_Links_"+kind]
            t = boxes(z["rohe_Uhren"])
            transfer("N23 "+name+" "+kind, m23, t, boxes(z["Gewichte"]), False)
            receiver_check(r23, past, t, name == "heavy")

    for r, expected in enumerate(((171, 470, 357), (181, 542, 425), (191, 686, 561),
                                  (201, 974, 833), (211, 1550, 1377)), start=1):
        ext = r23 | {(i, j) for i in past for j in range(23, 23+r)}
        assert all(i < 23 for i, j in ext)
        assert check_order(23+r, ext, expected) == m23
    print("PASS | 24 Extremwerte mit I1.28 direkt verglichen")
    print("PASS | getrennte gemeinsame Kontrolle, 6 Boxen | t3-t15 > 0.1577, dI/dη > 4.99")
    print("PASS | N23, zwei Nennpunkte und zwei Rechtecke | E1 bis E5 ohne neuen Zieltyp")
    print("PASS I1.31 | Gegenbeispiele reproduziert | kein universeller Transfer | P3 HOLD")


if __name__ == "__main__":
    main()
