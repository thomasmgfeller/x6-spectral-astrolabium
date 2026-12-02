"""Certificates for an arbitrary finite induced extension strictly after b."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import ceil, floor

from kette import chain_test
from ausgangsstrom import first_clock, old_ideals, stationary_time
from system_n25 import (A, B, F, I, POS, extended, inputs, intersection, kernel,
                        quadratic_roots, sqrt_box, square)
from zeugnisse import density_combination

C, D = 25, 26
WIDTH = F(1, 10**7)
LAYERS = (1, -9, 16, -8)
# Site 18 is held out as a separate check for the fourth preparation.
DENSITY_ROWS = tuple(j for j in POS if j != 18) + (A, B)


def incoming(edges, j):
    return [(i, k) for (i, end), k in edges.items() if end == j]


def old_pasts(graph, required):
    """All old ideals above Q, independently by testing every subset above Q."""
    mandatory = frozenset(required)
    optional = sorted(set(range(23)) - mandatory)
    result = []
    for n in range(len(optional) + 1):
        for extra in combinations(optional, n):
            r = mandatory.union(extra)
            if all(j not in r or i in r for i, j in graph):
                result.append(r)
    check = {r for r in old_ideals(graph) if mandatory <= r}
    assert check == set(result) and len(check) == len(result) == 12
    return result


def round_out(x):
    grid = 10**14
    return I(F(floor(x.l*grid), grid), F(ceil(x.h*grid), grid))


def contract_densities(original, edges):
    """Four mean-value sweeps on necessary density equations. No clock balance."""
    y = list(original)
    for _ in range(4):
        for j in DENSITY_ROWS:
            terms = incoming(edges, j)
            mid = [x.mid() for x in y]
            val = I(19)
            grad = {j: I()}
            for i, k in terms:
                val += k * (mid[j] - mid[i])**2
                slope = 2*k*(y[j] - y[i])
                grad[j] += slope
                grad[i] = -slope
            error = {i: g.mag()*(y[i].h-y[i].l)/2 for i,g in grad.items()}
            total = sum(error.values())
            assert val.l <= total and val.h >= -total
            for i, g in grad.items():
                if g.l <= 0 <= g.h:
                    continue
                other = total - error[i]
                candidate = mid[i] + (I(-other, other) - val)/g
                y[i] = intersection(y[i], round_out(candidate))
                assert y[i] is not None
    return y


def coeffs_at(terms, y, past):
    """D_c(o+u) = constant + 2*h*u + K*u², where causal order implies u>0."""
    o = max(y[i].l for i in past)
    d = I(19)
    h = I()
    ksum = I()
    for i, k in terms:
        diff = o - y[i]
        d += k*square(diff)
        h += k*diff
        ksum += k
    return o, d, h, ksum


def check_first(terms, y, narrow, past):
    o, d, h, k = coeffs_at(terms, y, past)
    roots = quadratic_roots(k, -h, d)
    entry = dict(Uhruntergrenze=str(o), Konstante=d.data(), H=h.data(), K=k.data())
    if roots is not None and all(r.h <= 0 for r in roots):
        return dict(**entry, Methode="Quadratische_Gleichung", Wurzeln=[r.data() for r in roots])
    o, d, h, k = coeffs_at(terms, narrow, past)
    assert k.l == k.h == 15 and d.l > F(15, 1000) and h.l > 7
    return dict(**entry, Methode="Positives_Polynom", Eng=dict(Uhruntergrenze=str(o),
                Konstante=d.data(), H=h.data(), K=k.data(),
                Massgebende_Vorgaenger=[i for i in sorted(past) if narrow[i].l == o]))


def first_rows(graph, r):
    past = set(r) | {A, B}
    rel = graph | {(i,C) for i in past}
    return rel, incoming(kernel(rel, WIDTH), C)


def local_rows(rel, j):
    """Independent row reconstruction from intersections of pasts and futures."""
    past = {i for i, to in rel if to == j}
    row = {}
    for i in past:
        between = past.intersection(v for u,v in rel if u == i)
        if len(between) < len(LAYERS):
            row[i] = LAYERS[len(between)]
    return row


def verify_cut_identity(rel, future):
    # Symbolic coefficients of each pair current in the sum of the clock equations.
    for i, j in rel:
        assert not (i in future and j not in future)
        coeff = int(i in future) - int(j in future)
        assert coeff == (-1 if i not in future and j in future else 0)


def occupancy_verdict(rel, new, occupied, rows):
    """Use only a proved minimal-site result, nonzero b-flux, or free empty rows."""
    minimal = [j for j in new if not any((i,j) in rel for i in new)]
    if not occupied:
        return "Kein_Ausgangsstrom"
    if any(j in occupied for j in minimal):
        return "Positiver_minimaler_Ort"
    for e in set(new) - occupied:
        factors = [rows[j].get(e,0) for j in occupied if (e,j) in rel]
        if factors and all(k >= 0 for k in factors) and any(k > 0 for k in factors):
            return "Positive_Uhrbilanz_am_leeren_Ort"
    return "OFFEN"


def enumerate_n27(graph, ideals, certificates):
    counts = Counter()
    labelled = Counter()
    records = []
    shapes = [("Unvergleichbar", r, s) for r,s in combinations_with_replacement(ideals,2)]
    shapes += [("Kette", r, s) for r,s in product(ideals,repeat=2) if r <= s]
    for shape, r, s in shapes:
        rel = graph | {(i,C) for i in set(r)|{A,B}} | {(i,D) for i in set(s)|{A,B}}
        if shape == "Kette":
            rel.add((C,D))
        successors = {i:{v for u,v in rel if u==i} for i in range(27)}
        assert all(successors[j] <= successors[i] for i,j in rel)
        verify_cut_identity(rel, {C,D})
        rows = {j:local_rows(rel,j) for j in (C,D)}
        mins = [C] if shape=="Kette" else [C,D]
        for j in mins:
            assert rows[j] == certificates[r if j==C else s]
        counts[shape] += 1
        multiplicity = 1 if shape == "Unvergleichbar" and r == s else 2
        verdicts = {}
        for w1,w2 in product((0,1), repeat=2):
            occupied = {i for i,w in ((C,w1),(D,w2)) if w}
            reason = occupancy_verdict(rel,{C,D},occupied,rows)
            assert reason != "OFFEN"
            labelled[reason] += multiplicity
            verdicts[f"{w1}{w2}"] = reason
        records.append(dict(Form=shape, R=ideals.index(r), S=ideals.index(s),
                            Bezeichnungen=multiplicity, Belegungen=verdicts))
    assert counts == {"Kette":72, "Unvergleichbar":78}
    assert sum(labelled.values()) == (144 + 2*72)*4
    return dict(Formen=dict(counts), Bezeichnete_Belegungen=dict(labelled), Faelle=records)


def three_sites():
    """All naturally labelled three-point posets and supports with each site after b."""
    nodes = (25,26,27)
    pairs = tuple(combinations(nodes,2))
    remaining = []
    for bits in product((0,1), repeat=3):
        internal = {p for p,active in zip(pairs,bits) if active}
        if (25,26) in internal and (26,27) in internal and (25,27) not in internal:
            continue
        rel = internal | {(B,j) for j in nodes}
        rows = {j:local_rows(rel,j) for j in nodes}
        for weights in product((0,1), repeat=3):
            occupied = {j for j,w in zip(nodes,weights) if w}
            if occupancy_verdict(rel,set(nodes),occupied,rows) == "OFFEN":
                remaining.append((sorted(internal),weights))
                assert [rows[j][B] for j in nodes] == [1,-9,16]
                assert rows[26][25] == 1 and rows[27][25] == -9
    assert remaining == [(list(pairs),(0,1,1))]
    return dict(Intern_naturbeschriftete_Ordnungen=7, Belegungen=56,
                Verbleibende_Form="e < c < d", Gewichte=["0","positiv","positiv"],
                Vorzeichen_J_b="negativ_notwendig", Existenz="Motiv_allein_ist_kein_Existenznachweis")


def compute():
    old,n22,n23,cases = inputs()
    results = []
    for case in cases["heavy"]:
        graph = extended(old,case)
        edges = kernel(graph,WIDTH)
        y = first_clock("heavy",case,n22,n23,edges)
        k,m = stationary_time(incoming(edges,B),y)
        assert k.l==k.h==6
        s0 = m/k
        defect = density_combination(y+[s0],edges,{B:1})
        assert defect.h < 0
        jump = sqrt_box(-defect/k)
        ideals = old_pasts(old,case["Q"])
        initial_rows = {r:first_rows(graph,r) for r in ideals}
        row_cache = {r:local_rows(rel,C) for r,(rel,_) in initial_rows.items()}
        for r,(_,terms) in initial_rows.items():
            assert {i:int(k.l) for i,k in terms if k.l==k.h and k.l.denominator==1} == row_cache[r]
        signs = {}
        negative = None
        for sign in (-1,1):
            values = y+[s0+sign*jump]
            narrowed = contract_densities(values,edges)
            if sign == -1:
                negative = narrowed
            result = []
            for r in ideals:
                _,terms = initial_rows[r]
                record = check_first(terms,values,narrowed,set(r)|{A,B})
                result.append(record)
            assert Counter(x["Methode"] for x in result) == {"Quadratische_Gleichung":11,"Positives_Polynom":1}
            signs[str(sign)] = dict(Uhr_b=values[B].data(), Dichtepruefungen=result)
        old18 = density_combination(y+[s0],edges,{18:1},terminal=-1)
        if 18 in case["U"]:
            assert old18.l > F(859,100)
        results.append(dict(P=case["P"],Q=case["Q"],U=case["U"],Alte_Ideale=[sorted(r) for r in ideals],
                            Wurzeln=signs,D18=old18.data(),N27=enumerate_n27(graph,ideals,row_cache),
                            N28_Lineare_Uhrpruefung=chain_test(graph,ideals,negative,local_rows)))
    assert len(results)==4
    open_counts = [sum(v["Gesamtstatus"]=="OFFEN" for v in row["N28_Lineare_Uhrpruefung"]) for row in results]
    assert open_counts == [15,21,22,0]
    return dict(N28_Anbindungen=1200,N28_Ausgeschlossen=1200-sum(open_counts),N28_Offen=sum(open_counts),Quelle="da6c8781ccf61c1fc7cbdca1a42eabbc635b3195",Schwere_Faelle=results,
                N28_Formkontrolle=three_sites(), P3="HOLD",Pilotradien_NOT_RUN=8,P3_NOT_RUN=60)
