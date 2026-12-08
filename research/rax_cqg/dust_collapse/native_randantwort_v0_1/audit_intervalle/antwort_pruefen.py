"""Fixed nine-term rational enclosure of the mathematical boundary response.

Reuses only the pinned original rational interval class and full residual/J
implementation.  The Hessian, row map, Neumann action, directed integer-grid
matrix products and fixed Leibniz determinant are assembled here.  The ordinary
invocation is read-only; no root search or additional image cut is performed.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
import importlib.util
from itertools import permutations
import json
from math import ceil, floor
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
PLAN = "318099ba239af992ecaca7f957e287261664759b90bc923dcfb66081fcf4f257"
IMPLEMENTATION = "08d694af1a467b2db2564347fcf9873523aee32e122c635a0a165772c9fd2792"
SOURCE_COMMIT = "c33e9d85711ee13654dcc49cbf4957b2d3f1df43"
SOURCE_MANIFEST = "4b59c079abb3384dad53c4485e487d8375314320b23501e73c3bb78d5c84a7eb"
BITS = 256
SCALE = 1 << BITS
ROWS = ["y0", "y1", "y2", "y3"]
COLUMNS = ["y7", "y8", "y9", "y10", "w7", "w8", "w9", "w10", "tau", "W"]
BOUNDARY = ["y0", "y1", "y2", "y3", "w0", "w1", "w2", "w3"] + COLUMNS
OUTPUTS = ("Antwortregister.json", "SUMMARY.json", "Quellen.json")


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def ceil_div(n, d):
    assert d > 0
    return -((-n)//d)


def round_interval(value):
    lo = (value.l.numerator*SCALE)//value.l.denominator
    hi = ceil_div(value.h.numerator*SCALE, value.h.denominator)
    assert Q(lo, SCALE) <= value.l <= value.h <= Q(hi, SCALE)
    return lo, hi


def round_matrix(matrix):
    return [[round_interval(v) for v in row] for row in matrix]


def matrix_data(matrix):
    return [[[str(Q(a, SCALE)), str(Q(b, SCALE))] for a, b in row] for row in matrix]


def matrix_hash(matrix):
    return sha256(canonical(matrix_data(matrix))).hexdigest()


def matmul(left, right):
    """Exact integer endpoint dot, one directed rounding after its complete sum."""
    assert left and right and len(left[0]) == len(right)
    columns = list(zip(*right, strict=True))
    result = []
    for row in left:
        output = []
        for column in columns:
            low = high = 0
            for (a, b), (c, d) in zip(row, column, strict=True):
                products = (a*c, a*d, b*c, b*d)
                low += min(products)
                high += max(products)
            value = low//SCALE, ceil_div(high, SCALE)
            assert value[0]*SCALE <= low <= high <= value[1]*SCALE
            output.append(value)
        result.append(output)
    return result


def matrix_sum(matrices):
    return [[(sum(matrix[i][j][0] for matrix in matrices),
              sum(matrix[i][j][1] for matrix in matrices))
             for j in range(len(matrices[0][0]))] for i in range(len(matrices[0]))]


def subtract_divide_round(left, right, denominator):
    assert denominator > 0
    return [[((a[0]-b[1])//denominator, ceil_div(a[1]-b[0], denominator))
             for a, b in zip(rowa, rowb, strict=True)]
            for rowa, rowb in zip(left, right, strict=True)]


def fixed_leibniz(matrix):
    """All 24 permutations, exact integer interval products on denominator h^4."""
    assert len(matrix) == 4 and all(len(row) == 4 for row in matrix)
    low = high = 0
    terms = []
    for perm in permutations(range(4)):
        sign = -1 if sum(perm[i] > perm[j] for i in range(4) for j in range(i+1, 4)) % 2 else 1
        a = b = 1
        for i, j in enumerate(perm):
            c, d = matrix[i][j]
            products = (a*c, a*d, b*c, b*d)
            a, b = min(products), max(products)
        if sign < 0:
            a, b = -b, -a
        low += a
        high += b
        terms.append({"permutation": list(perm), "sign": sign,
                      "bounds": [str(Q(a, SCALE**4)), str(Q(b, SCALE**4))]})
    return [str(Q(low, SCALE**4)), str(Q(high, SCALE**4))], terms


def decimal_outer(bounds, digits=24):
    lo, hi = map(Q, bounds)
    scale = 10**digits
    def display(n):
        return ("-" if n < 0 else "") + f"{abs(n)//scale}.{abs(n)%scale:0{digits}d}"
    return [display(floor(lo*scale)), display(ceil(hi*scale))]


def verify_sources(source):
    assert digest(ROOT.parent / "Pruefplan.md") == PLAN
    assert digest(ROOT.parent / "Implementationsfestlegung.md") == IMPLEMENTATION
    assert digest(source / "SHA256SUMS") == SOURCE_MANIFEST
    entries = []
    for line in (source / "SHA256SUMS").read_text().splitlines():
        expected, relative = line.split(None, 1)
        relative = relative.strip().lstrip("*")
        data = (source/relative).read_bytes()
        assert sha256(data).hexdigest() == expected, relative
        entries.append({"path": relative, "bytes": len(data), "sha256": expected})
    entries.append({"path": "SHA256SUMS", "bytes": (source/"SHA256SUMS").stat().st_size,
                    "sha256": SOURCE_MANIFEST})
    assert len(entries) == 102
    assert {e["path"] for e in entries} == {str(p.relative_to(source)) for p in source.rglob("*") if p.is_file()}
    return {"source_commit": SOURCE_COMMIT, "source_relative_to_package": "quellen/vorstudie",
            "plan_sha256": PLAN, "implementation_sha256": IMPLEMENTATION,
            "source_manifest_sha256": SOURCE_MANIFEST, "verified_files": entries,
            "pinned_code_reuse": ["quellen/vorstudie/audit_herkunft/source/native/pruefen.py: original residuals and Jacobians",
                                  "quellen/vorstudie/audit_herkunft/source/native/quellen/brueche.py: rational interval arithmetic"],
            "new_code": "full Hessian assembly, residual-Hessian row map, nine fixed Neumann RHS actions, outward integer-grid products, fixed 24-term determinant"}


def native_module(source):
    path = source / "quellen/vorstudie/audit_herkunft/source/native"
    sys.path.insert(0, str(path))
    spec = importlib.util.spec_from_file_location("pinned_native_boundary_response", path/"pruefen.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def full_hessian(native, y, w, edges, free_y, free_w):
    n = len(y)
    z = [("y", i) for i in free_y]+[("w", i) for i in free_w]
    b = ([("y", i) for i in range(4)] + [("w", i) for i in range(4)]
         + [("y", i) for i in range(7, 11)] + [("w", i) for i in range(7, 11)]
         + [("y", n-1), ("w", n-1)])
    coords = z+b
    index = {coord: i for i, coord in enumerate(coords)}
    assert len(index) == len(coords) == 2*n-4
    h = [[native.I() for _ in coords] for _ in coords]
    for (i, j), k in edges.items():
        # Every clock remains in the full free-or-boundary coordinate list.
        yi, yj = index["y", i], index["y", j]
        val = 2*k*w[j]
        h[yi][yi] += val
        h[yj][yj] += val
        h[yi][yj] -= val
        h[yj][yi] -= val
        if ("w", j) in index:
            wj = index["w", j]
            mix = 2*k*(y[j]-y[i])
            h[yi][wj] -= mix
            h[wj][yi] -= mix
            h[yj][wj] += mix
            h[wj][yj] += mix
        else:
            assert j in (15, 17, 20, 22) and w[j].l == w[j].h == 0
    assert all(h[i][j].data() == h[j][i].data() for i in range(len(h)) for j in range(len(h)))
    return h, z, b


def data_box_checks(native, source_case, frozen):
    state = source_case["final_state"]
    y, w = [native.I(*x) for x in state["y"]], [native.I(*x) for x in state["w"]]
    assert sha256(canonical(state)).hexdigest() == source_case["final_state_sha256"]
    assert source_case["stored_centre"] == frozen["stored_centre"]
    assert source_case["original_radii"] == frozen["original_radii"]
    assert source_case["rational_preconditioner"] == frozen["rational_preconditioner"]
    assert source_case["original_contraction_upper"] == frozen["contraction_upper"]
    assert source_case["original_image_upper"] == frozen["image_upper"]
    assert len(source_case["tightening_steps"]) == 5
    assert source_case["tightening_steps"][0]["input_radii"] == frozen["original_radii"]
    before = frozen["original_radii"]
    for i, step in enumerate(source_case["tightening_steps"]):
        assert step["iteration"] == i+1 and step["input_radii"] == before
        assert step["root_retention"] == "PASS_UNIFORM_OVER_HELD_PARAMETER_BOX"
        assert all(0 < Q(b) <= Q(a) for a, b in zip(before, step["output_radii"], strict=True))
        before = step["output_radii"]
    assert before == source_case["final_radii"]
    for (field, site), centre, radius in zip(
        [("y",i) for i in source_case["free_clock_sites"]]+[("w",i) for i in source_case["free_weight_sites"]],
        source_case["stored_centre"],source_case["final_radii"],strict=True):
        assert state[field][site] == [str(Q(centre)-Q(radius)), str(Q(centre)+Q(radius))]
    assert all((y[j]-y[i]).l > 0 for i, j in state["order"])
    assert all(w[i].l > 0 for i in set(range(len(w)))-{15,17,20,22})
    assert all(w[i].l == w[i].h == 0 for i in (15,17,20,22))
    return y, w


def case_run(native, name, source_case, frozen):
    y, w = data_box_checks(native, source_case, frozen)
    state = source_case["final_state"]
    n = source_case["n"]
    free_y, free_w = source_case["free_clock_sites"], source_case["free_weight_sites"]
    ny, nw = len(free_y), len(free_w)
    dimension = ny+nw
    prep = native.Preparation(tuple(range(23,n-1)), n-1)
    assert free_y == list(prep.clocks) and free_w == list(prep.weights)
    edges = {(i,j):Q(k) for i,j,k in state["coeff"]}
    _, jac = native.rows(y, w, edges, prep)
    h, zcoords, bcoords = full_hessian(native, y, w, edges, free_y, free_w)
    # L maps gradients in z=(y,w) order to original residual rows (Q_w,-Q_y/2).
    row_map = [(ny+i,Q(1)) for i in range(nw)]+[(i,Q(-1,2)) for i in range(ny)]
    assert len(row_map) == dimension
    for i, (hrow, factor) in enumerate(row_map):
        for j in range(dimension):
            assert jac[i][j].data() == (factor*h[hrow][j]).data(), (name,i,j)
    a = [[(int(j),Q(value)) for j,value in row] for row in frozen["rational_preconditioner"]]
    d = list(map(Q,frozen["original_radii"]))
    q = Q(frozen["contraction_upper"])
    assert 0 <= q < 1 and Q(frozen["image_upper"]) < 1
    assert len(d) == len(a) == dimension
    hcols = list(zip(*jac, strict=True))
    m_raw = [[(native.I(int(i==j))-native.dot(row,col))*d[j]/d[i]
              for j,col in enumerate(hcols)] for i,row in enumerate(a)]
    actual_norm = max(sum(v.mag() for v in row) for row in m_raw)
    assert actual_norm <= q, name
    target_b_indices = list(range(8,18))
    # B=L H_zB, with exactly the same non-square block permutation/factors.
    rhs = [[factor*h[hrow][dimension+bidx] for bidx in target_b_indices]
           for hrow,factor in row_map]
    rhs_cols = list(zip(*rhs,strict=True))
    v_raw = [[native.dot(row,col)/d[i] for col in rhs_cols] for i,row in enumerate(a)]
    c_raw = [[h[dimension+i][j]*d[j] for j in range(dimension)] for i in range(4)]
    b0_raw = [[h[dimension+i][dimension+j] for j in target_b_indices] for i in range(4)]
    m,c,v,b0 = map(round_matrix,(m_raw,c_raw,v_raw,b0_raw))
    terms = [v]
    for _ in range(1,9):
        terms.append(matmul(m,terms[-1]))
    assert len(terms) == 9
    summed = matrix_sum(terms)
    csum = matmul(c,summed)
    core = subtract_divide_round(b0,csum,38)
    cnorm_int = [sum(max(abs(a),abs(b)) for a,b in row) for row in c]
    vnorm_int = [max(max(abs(a),abs(b)) for a,b in col) for col in zip(*v,strict=True)]
    cnorm = [Q(value,SCALE) for value in cnorm_int]
    vnorm = [Q(value,SCALE) for value in vnorm_int]
    beta = q**9/(1-q)
    eps = []
    eps_exact = []
    for cn in cnorm:
        row=[]; exactrow=[]
        for vn in vnorm:
            exact=cn*beta*vn/38
            e=ceil_div(exact.numerator*SCALE,exact.denominator)
            assert exact <= Q(e,SCALE)
            row.append(e); exactrow.append(str(exact))
        eps.append(row);eps_exact.append(exactrow)
    response = [[(lo-eps[i][j],hi+eps[i][j]) for j,(lo,hi) in enumerate(row)] for i,row in enumerate(core)]
    minor = [row[:4] for row in response]
    determinant,detterms = fixed_leibniz(minor)
    lo,hi=map(Q,determinant)
    status="UNIFORM_RANK_FOUR" if hi<0 or lo>0 else "OPEN"
    response_data=matrix_data(response)
    return {"n":n,"family":source_case["side"],"power":source_case["power"],
            "source_final_state_sha256":source_case["final_state_sha256"],
            "source_case_sha256":sha256(canonical(source_case)).hexdigest(),
            "stored_centre":source_case["stored_centre"],
            "free_clock_sites":free_y,"free_weight_sites":free_w,
            "free_coordinate_order":[[f,i] for f,i in zcoords],
            "boundary_coordinate_order":[[f,i] for f,i in bcoords],
            "residual_hessian_row_map":[{"gradient_row":i,"factor":str(factor)} for i,factor in row_map],
            "residual_hessian_interval_entry_matches":dimension**2,
            "original_radii_D":list(map(str,d)),"original_q":str(q),
            "original_selfmap_upper":frozen["image_upper"],
            "original_preconditioner_sha256":sha256(canonical(frozen["rational_preconditioner"])).hexdigest(),
            "original_preconditioner_source":"quellen/vorstudie/quellen/vorstudie/audit_herkunft/Zertifikatsregister.json#/replayed_archived_certificates/"+name+"/rational_preconditioner",
            "q_source":"quellen/vorstudie/quellen/vorstudie/audit_herkunft/Zertifikatsregister.json#/replayed_archived_certificates/"+name+"/contraction_upper",
            "actual_M_interval_norm_upper":str(actual_norm),
            "rounded_M_interval_norm_upper":str(max(Q(sum(max(abs(a),abs(b)) for a,b in row),SCALE) for row in m)),
            "neumann_terms":9,"neumann_max_power":8,"neumann_remainder_norm":str(beta),
            "C_row_l1_upper":list(map(str,cnorm)),"V_column_linf_upper":list(map(str,vnorm)),
            "rounding_bits":BITS,
            "matrix_hash_convention":"SHA256 of sorted-key compact UTF-8 JSON of rational-string endpoint matrices",
            "matrix_sha256":{"M":matrix_hash(m),"C":matrix_hash(c),"V":matrix_hash(v),"B0":matrix_hash(b0),
                              "sum_T0_through_T8":matrix_hash(summed),"rounded_C_times_sum":matrix_hash(csum),"core_K":matrix_hash(core)},
            "neumann_term_sha256":[matrix_hash(term) for term in terms],
            "rounded_C":matrix_data(c),"rounded_V":matrix_data(v),"rounded_B0":matrix_data(b0),
            "core_bounds":matrix_data(core),
            "epsilon_exact_before_rounding":eps_exact,
            "epsilon_grid_upper":[[str(Q(e,SCALE)) for e in row] for row in eps],
            "response_bounds":response_data,
            "response_decimal_outer_24":[[decimal_outer(x) for x in row] for row in response_data],
            "minor_row_labels":ROWS,"minor_column_labels":COLUMNS[:4],
            "minor_bounds":determinant,"minor_decimal_outer_24":decimal_outer(determinant),
            "minor_status":status,"minor_sign":"POSITIVE" if lo>0 else "NEGATIVE" if hi<0 else "UNRESOLVED",
            "minor_leibniz_terms":detterms,
            "scope":"Uniform derivative enclosure at the certified stationary root for every original held parameter tuple; formal derivatives do not enlarge singleton parameter domains.",
            "additional_image_steps":0,"new_roots":0,"new_parameter_points":0}


def run(source):
    provenance=verify_sources(source)
    previous=read(source/"audit_intervalle/Intervallregister.json")
    original=read(source/"quellen/vorstudie/audit_herkunft/Zertifikatsregister.json")["replayed_archived_certificates"]
    assert previous["boundary_order"] == BOUNDARY
    assert len(previous["cases"]) == len(original) == 32
    assert set(previous["cases"]) == set(original)
    native=native_module(source)
    cases={}
    for name in sorted(previous["cases"]):
        cases[name]=case_run(native,name,previous["cases"][name],original[name])
        print("PASS response enclosure",name,cases[name]["minor_status"],flush=True)
    counts=Counter(c["minor_status"] for c in cases.values())
    signs=Counter(c["minor_sign"] for c in cases.values())
    target_intervals=sum(len(row) for c in cases.values() for row in c["response_bounds"])
    assert target_intervals==1280
    summary={"schema":"boundary_response_interval_summary_v0_1","source_commit":SOURCE_COMMIT,
             "plan_sha256":PLAN,"implementation_sha256":IMPLEMENTATION,
             "cases":len(cases),"response_intervals":target_intervals,"fixed_minors":len(cases),
             "minor_status_counts":dict(sorted(counts.items())),"minor_sign_counts":dict(sorted(signs.items())),
             "hessian_residual_interval_matches":sum(c["residual_hessian_interval_entry_matches"] for c in cases.values()),
             "neumann_terms_per_case":9,"neumann_max_power":8,"rounding_bits":BITS,
             "leibniz_terms_per_minor":24,"original_norm_used":True,"original_radii_used":True,
             "extra_image_steps":0,"new_root_search":"NOT_RUN","adaptive_refinement":"NOT_RUN",
             "numerical_scale_choice":"NONE","source_files_verified":len(provenance["verified_files"]),
             "P3":"HOLD","pilot_radii":"8 NOT_RUN","P3_checkpoints":"60 NOT_RUN",
             "physical_boundary_impulse":"NOT_DERIVED","physical_material_transfer":"NOT_DERIVED",
             "retarded_dynamics":"NOT_DERIVED","common_physical_initial_preparation":"NOT_PROVED"}
    registry={"schema":"boundary_response_interval_register_v0_1","source_commit":SOURCE_COMMIT,
              "plan_sha256":PLAN,"implementation_sha256":IMPLEMENTATION,
              "source_covector_register_sha256":digest(source/"audit_intervalle/Intervallregister.json"),
              "source_original_certificates_sha256":digest(source/"quellen/vorstudie/audit_herkunft/Zertifikatsregister.json"),
              "rows":ROWS,"columns":COLUMNS,"boundary_order":BOUNDARY,
              "normalization":"R=dp_b/db=(Hbb-Hbz Hzz^-1 Hzb)/38; fixed s>0 only, no numeric scale",
              "residual_relation":"F=(Q_w,-Q_y/2)=L grad_z Q, J=L Hzz, Hzz^-1=J^-1 L",
              "arithmetic":"fixed outward dyadic grid 2^-256; exact endpoint dots rounded once; nine actions M^0V..M^8V; original q^9/(1-q) tail; exact fixed Leibniz minor",
              "cases":cases,"summary":summary}
    return registry,summary,provenance


def main():
    if not __debug__:
        raise SystemExit("Run without -O: all exact assertions are required.")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root",type=Path,default=ROOT.parent/"quellen/vorstudie")
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--write",action="store_true")
    mode.add_argument("--check",action="store_true")
    args=parser.parse_args()
    values=run(args.source_root)
    for filename,value in zip(OUTPUTS,values,strict=True):
        raw=json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+"\n"
        if args.write:
            (ROOT/filename).write_text(raw,encoding="utf-8")
        else:
            assert (ROOT/filename).read_text(encoding="utf-8")==raw,filename
    print(json.dumps(values[1],ensure_ascii=False,sort_keys=True))


if __name__=="__main__":
    main()
