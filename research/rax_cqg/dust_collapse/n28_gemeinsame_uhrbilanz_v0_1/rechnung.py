"""Run the new necessary-condition tests against the exact public case register."""
from collections import Counter
from fractions import Fraction
from nachfolger import (A, B, WIDTH, contract_densities, density_combination, extended,
                         first_clock, incoming, inputs, kernel, local_rows, sqrt_box, stationary_time)
from kette import inequalities
from dichteprobe import projections
from system_n25 import I, COLLAR, FREE, POS, square
from endorte import endpoint_test
from strom import prove


def negative_clock(case, graph, n22, n23):
    old_edges = kernel(graph,WIDTH)
    clocks = first_clock("heavy",case,n22,n23,old_edges)
    k,m = stationary_time(incoming(old_edges,B),clocks)
    assert k.l == k.h == 6
    centre = m/k
    defect = density_combination(clocks+[centre],old_edges,{B:1})
    assert defect.h < 0
    return contract_densities(clocks+[centre-sqrt_box(-defect/k)],old_edges)


def case_key(data):
    return tuple(tuple(data[name]) for name in ("P","Q","U","R_e","R_c","R_d"))


def archived_control(graph,n23):
    # The public stationary N23 box must survive direct evaluation of the same sign convention.
    record = n23["Randpraeparationen"]["heavy"]["Zwei_Links_Parameterrechteck"]
    times = [I(*v) for v in record["rohe_Uhren"]]
    weights = [I(*v) for v in record["Gewichte"]]
    moments = [I() for _ in times]
    densities = [I(19) for _ in times]
    for (i,j),k in kernel(graph,WIDTH).items():
        diff = times[j]-times[i]
        current = k*weights[j]*diff
        moments[i] += current
        moments[j] -= current
        densities[j] += k*square(diff)
    assert all(moments[i].l<=0<=moments[i].h for i in FREE)
    assert all(densities[j].l<=0<=densities[j].h for j in POS)
    return {"Freie_Uhrzeilen_mit_Null":len(FREE),"Positive_Dichtezeilen_mit_Null":len(POS)}


def compute(parent, candidates, seeds):
    assert parent["N28_Anbindungen"] == 1200 and parent["N28_Ausgeschlossen"] == 1142 and parent["N28_Offen"] == 58
    old,n22,n23,orig = inputs()
    candidate_keys = {case_key(record) for record in candidates}
    assert len(candidate_keys) == len(candidates) == 58
    assignment = {}
    for name,entry in seeds.items():
        for target in entry["Faelle"]:
            key=(target["U_Laenge"],tuple(target["Ideale"]))
            assert key not in assignment
            assignment[key]=name
    boundary = {i:I(*n22["heavy"]["weight_box"][i]) for i in COLLAR}
    closed=[]
    seen=set()
    for origin,previous in zip(orig["heavy"],parent["Schwere_Faelle"],strict=True):
        assert all(origin[k]==previous[k] for k in ("U","P","Q"))
        subset=[v for v in previous["N28_Lineare_Uhrpruefung"] if v["Gesamtstatus"]=="OFFEN"]
        if not subset:
            continue
        graph=extended(old,origin)
        clocks=negative_clock(origin,graph,n22,n23)
        for row in subset:
            ids=row["Ideale"]
            pasts=[previous["Alte_Ideale"][i] for i in ids]
            data={k:origin[k] for k in ("P","Q","U")}
            data.update(zip(("R_e","R_c","R_d"),pasts,strict=True))
            ck=case_key(data)
            assert ck in candidate_keys and ck not in seen
            seen.add(ck)
            relation=graph|{(i,j) for j,r in zip((25,26,27),pasts,strict=True) for i in set(r)|{A,B}}
            relation.update({(25,26),(25,27),(26,27)})
            edges=kernel(relation,WIDTH)
            rows=[local_rows(relation,j) for j in (26,27)]
            for j,coeff in zip((26,27),rows,strict=True):
                assert all(edges[i,j].l==edges[i,j].h==v for i,v in coeff.items())
                assert set(coeff)=={i for i,h in edges if h==j}
            bounds=projections(inequalities(pasts,rows,clocks))
            serial=[[str(lo),None if hi is None else str(hi)] for lo,hi in bounds]
            assert serial==row["Dichteprobe"]["Projektion"]
            key=(len(origin["U"]),tuple(ids))
            name=assignment.pop(key)
            phi={int(i):int(v) for i,v in seeds[name]["Faktoren"].items()}
            lower=[lo for lo,_ in bounds]
            assert all(v>=0 for v in lower)
            proof=prove(edges,clocks,boundary,lower,phi)
            endpoint=endpoint_test(clocks,pasts,*rows,bounds)
            closed.append(dict(**data,Ideale=ids,Uhrzeuge=name,Mindestabstaende=list(map(str,lower)),
                               Strombeweis=proof,Endort_Zusatzbeweis=endpoint,Status="AUSGESCHLOSSEN"))
    assert not assignment and seen==candidate_keys
    assert Counter(len(z["U"]) for z in closed)=={2:15,3:21,4:22}
    assert sum(z["Endort_Zusatzbeweis"] is not None for z in closed)==3
    normalized_floor = min(Fraction(test["Max_Absolut_G_unten"])
                           for row in closed for test in row["Strombeweis"].values())
    return dict(Normierte_Untergrenze=str(normalized_floor),
                Anzahl_Uhrzeugen=len(seeds), Vorgaenger_Commit="b780275d46cb19b20140466d9f07ef70b80a8362",Einzelfaelle=closed,
                Kontrolle_N23=archived_control(old,n23),Restfaelle=58,Jetzt_ausgeschlossen=58,
                Insgesamt_N28=1200,N28_offen=0,P3="HOLD",Pilotradien_NOT_RUN=8,Pruefpunkte_NOT_RUN=60)
