"""Prüft die vollständigen benannten Seitenbits zweier flacher Kugelergänzungen."""
from fractions import Fraction as Q
from itertools import pairwise
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / 'vorarbeit'))
from kugelprobe import WINDOW, endpoint_distance_upper, radius
from linktest import hasse, sample_side, select_links
from uhrtest import add, intervals, mul, plus, ranges, sign, sq, sub, trajectory, wrap

REFERENCE = (Q(-9, 4), Q(357, 200))
WITNESS = (Q(-2), Q(49, 31))
BAND = (Q(5, 16), Q(3, 8))
EDGES = ((17, 21), (20, 21))

def squared_margin(position, time, sphere):
    z, r = sphere
    distance = plus(sq(sub(x, wrap(c))) for x, c in zip(position, (0, 0, z), strict=True))
    rad = (radius(r, time[1]), radius(r, time[0]))
    assert rad[0] > 0
    return sub(distance, sq(rad))

def endpoint_and_ray_test(coords, clocks, weights, sphere):
    z, r = sphere
    gaps, normalized = [], []
    for pos, t, (wlo, whi) in zip(coords, clocks, weights, strict=True):
        margin = squared_margin([wrap(v) for v in pos], t, sphere)
        if wlo > 0:
            gaps.append(-margin[1])
            dist = sum((v-c)**2 for v, c in zip(pos, (0,0,z), strict=True))
            normalized.append((dist/radius(r, t[0])**2, dist/radius(r, t[1])**2))
        else:
            assert wlo == whi == 0
            gaps.append(margin[0])
    assert len(normalized) == 19 and min(gaps) > 0
    sep = min(b[0]-a[1] for a,b in pairwise(sorted(normalized)))
    ray = min(radius(r,t)**2-endpoint_distance_upper(coords,clocks,i,z,t)
              for i in (3,4,5) for t in WINDOW)
    assert sep > 0 and ray > 0
    return {"Seitenmarge": str(min(gaps)), "Abstand_der_normierten_Radialquadrate": str(sep),
            "Marge_drei_Bahnen": str(ray)}

def bit_vector(edges, coords, clocks, t, spheres):
    values = []
    for i,j in edges:
        if clocks[j][1] <= t[0] or t[1] <= clocks[i][0]:
            continue
        if not (clocks[i][1] < t[0] <= t[1] < clocks[j][0]):
            return None
        pos = trajectory(i,j,coords,clocks,t)
        signs = [sign(squared_margin(pos,t,s)) for s in spheres]
        if 0 in signs:
            return None
        values.append(([i,j], [int(v > 0) for v in signs]))
    return values

def known_center(coords, clocks, weights):
    # An internal point outside the trial radius forces the true radius higher.
    # An external point inside the trial radius forces the true radius lower.
    cases = ((Q(-1), Q(999,1000), Q(1001,1000),1,15),
             (Q(-2), Q(1579,1000), Q(1583,1000),18,17),
             (Q(-9,4), Q(1783,1000), Q(1787,1000),18,17))
    result = []
    for z,lower,upper,i,j in cases:
        assert weights[i][0] > 0 and weights[j] == (0,0)
        assert squared_margin([wrap(x) for x in coords[i]],clocks[i],(z,lower))[0] > 0
        assert squared_margin([wrap(x) for x in coords[j]],clocks[j],(z,upper))[1] < 0
        result.append({"Zentrum_z":str(z),"offene_Grenzen_R_halb":[str(lower),str(upper)],
                       "innere_und_aeussere_Marke":[i,j]})
    return result

def audit(pair, xyz, old_results):
    coords = [tuple(map(Q,row)) for row in xyz]
    edges = hasse(set(map(tuple,pair["relation"])))
    assert len(edges)==32
    spheres = (WITNESS,REFERENCE)
    result = {}
    for side in ("heavy","light"):
        field=pair[side]
        clocks = ranges(field["normalized_clocks"])
        weights = ranges(field["weight_box"])
        endpoints = [endpoint_and_ray_test(coords,clocks,weights,s) for s in spheres]
        absolute = []
        for old in (r for r in old_results["rows"] if r["preparation"]==side):
            t=Q(old["clock"])
            selected=select_links(edges,clocks,t)
            assert old["links"]==[list(e) for e in selected]
            bits=[[sample_side(coords,clocks,e,t,*s)[0] for e in selected] for s in spheres]
            assert bits[0]==bits[1]==old["spheres"][1]["bits"]
            absolute.append({"Zeit":str(t),"Links":selected,"Bits":bits[0]})
        assert {r["Zeit"] for r in absolute}=={str(Q(n,64)) for n in range(30,35)}
        after_start = []
        for i,j in EDGES:
            t=add(clocks[i],wrap(Q(7,1024)))
            v=bit_vector([(i,j)],coords,clocks,t,spheres)
            assert v==[([i,j],[1,1])]
            after_start.append(v[0])
        # Cover the full closed interval. All leaves must give the same labeled vector.
        stack, leaves, common = [BAND], [], None
        while stack:
            l,h=stack.pop()
            t=intervals((l,h),clocks,field["zero_in_window"],field["positive_in_window"])
            values=bit_vector(edges,coords,clocks,t,spheres)
            if values is None:
                if h-l < Q(1,65536):
                    raise ArithmeticError("Uhrzelle offen",l,h)
                mid=(l+h)/2
                stack.extend(((l,mid),(mid,h)))
                continue
            assert len(values)==8 and all(a==b for e,(a,b) in values)
            vector=[(e,b[0]) for e,b in values]
            assert sum(b for _,b in vector)==4
            if common is None:
                common=vector
            assert vector == common
            leaves.append((l,h))
        leaves.sort()
        assert leaves[0][0]==BAND[0] and leaves[-1][1]==BAND[1]
        assert all(a[1]==b[0] for a,b in pairwise(leaves))
        result[side]={"Ereignisse_und_drei_Bahnen":endpoints,"fuenf_Schnitte":absolute,
                      "Startverzoegerung_7_1024":after_start,"Vektor_ganzes_Band":common,
                      "Bandzellen":[[str(l),str(h)] for l,h in leaves],
                      "mit_bekanntem_Zentrum":known_center(coords,clocks,weights)}
    a,b=WITNESS[1],REFERENCE[1]
    return {"Kugeln":[{"Zentrum_z":str(z),"R_halb":str(r)} for z,r in spheres],
            "Praeparationen":result,"Minimax_Paar_R":str((b-a)/(a+b)),
            "Minimax_Paar_Flaeche":str((b*b-a*a)/(b*b+a*a))}
