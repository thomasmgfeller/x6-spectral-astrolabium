"""Exact fixed eight-case block-norm study; default execution is read-only."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Active assertions are required; do not use Python -O.")
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "quellen/vorstudie/audit_intervalle/Antwortregister.json"
SOURCE_SHA = "ded9abfab3e895056fa1b426dabdad7359c6948d59dd148a50570fc89cbcb0f8"
SOURCE_COMMIT = "83945d6def56eb76fbf84206d40ecce034017a59"
CASES = tuple(f"N{n}_{family}_{m}" for n in (25, 26)
              for family in ("heavy", "light") for m in (20, 21))
OUTPUT = ROOT / "Blocknormregister.json"


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode()


def det(matrix):
    n = len(matrix)
    assert n and all(len(row) == n for row in matrix)
    total = Q(0)
    for p in permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
        term = Q(-1 if inversions % 2 else 1)
        for i in range(n):
            term *= matrix[i][p[i]]
        total += term
    return total


def inverse_adjugate(matrix):
    determinant = det(matrix)
    if determinant == 0:
        return determinant, None
    n = len(matrix)
    # (adj A)_ij is cofactor C_ji, with the indices transposed.
    inverse = []
    for i in range(n):
        row = []
        for j in range(n):
            minor = [[matrix[r][c] for c in range(n) if c != i]
                     for r in range(n) if r != j]
            cofactor = (Q(-1) if (i+j) % 2 else Q(1)) * det(minor)
            row.append(cofactor / determinant)
        inverse.append(row)
    return determinant, inverse


def matmul(a, b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def interval_defect(p, b):
    n = len(p)
    defect = []
    for i in range(n):
        row = []
        for j in range(n):
            lower, upper = Q(0), Q(0)
            for k in range(n):
                ends = (p[i][k]*b[k][j][0], p[i][k]*b[k][j][1])
                lower += min(ends)
                upper += max(ends)
            identity = Q(int(i == j))
            row.append((identity-upper, identity-lower))
        defect.append(row)
    return defect


def norm_bound(z):
    rows = [sum((max(abs(lo), abs(hi)) for lo, hi in row), Q(0)) for row in z]
    assert all(value >= 0 for value in rows)
    return rows, max(rows)


def status_from_norm(value):
    assert value >= 0
    return "UNIFORM_RANK_FOUR_VIA_FIXED_BLOCK_NORM" if value < 1 else "OPEN_NORM_BOUND"


def fixed_decimal(integer, places):
    sign = "-" if integer < 0 else ""
    digits = str(abs(integer)).rjust(places+1, "0")
    return sign + digits[:-places] + "." + digits[-places:]


def outer_decimal(value, places=12):
    scale = 10**places
    floor = value.numerator * scale // value.denominator
    ceil = -((-value.numerator * scale) // value.denominator)
    return [fixed_decimal(floor, places), fixed_decimal(ceil, places)]


def string_matrix(a):
    return [[str(x) for x in row] for row in a]


def string_intervals(a):
    return [[[str(lo), str(hi)] for lo, hi in row] for row in a]


def implementation_controls():
    a = [[Q(x) for x in row] for row in [[2,1,0,0],[0,3,1,0],[1,0,4,2],[0,1,0,5]]]
    d, inv = inverse_adjugate(a)
    identity = [[Q(int(i == j)) for j in range(4)] for i in range(4)]
    assert d != 0 and matmul(a, inv) == matmul(inv, a) == identity
    singular = [row[:] for row in a]
    singular[3] = singular[0][:]
    assert inverse_adjugate(singular) == (Q(0), None)
    assert interval_defect([[Q(-2)]], [[(Q(-3), Q(5))]]) == [[(Q(-5), Q(11))]]
    assert norm_bound([[(Q(-3), Q(2)), (Q(-1), Q(4))]]) == ([Q(7)], Q(7))
    assert status_from_norm(Q(999,1000)) == "UNIFORM_RANK_FOUR_VIA_FIXED_BLOCK_NORM"
    assert status_from_norm(Q(1)) == status_from_norm(Q(1001,1000)) == "OPEN_NORM_BOUND"
    assert outer_decimal(Q(-1,3), 3) == ["-0.334", "-0.333"]
    assert outer_decimal(Q(1,3), 3) == ["0.333", "0.334"]
    return {
        "non_symmetric_adjugate_and_two_sided_inverse": "PASS",
        "singular_midpoint_stops": "PASS",
        "negative_scalar_interval_product": "PASS",
        "absolute_row_sum": "PASS",
        "strict_unit_threshold": "PASS",
        "signed_outward_decimal_display": "PASS",
        "scope": "Synthetic implementation controls, no additional scientific cases."
    }


def input_data():
    raw = SOURCE.read_bytes()
    assert sha256(raw).hexdigest() == SOURCE_SHA
    source = json.loads(raw)
    assert source["rows"] == ["y0", "y1", "y2", "y3"]
    assert source["columns"] == ["y7", "y8", "y9", "y10", "w7", "w8", "w9", "w10", "tau", "W"]
    assert len(source["cases"]) == 32
    previous = Counter(c["minor_status"] for c in source["cases"].values())
    assert previous == {"OPEN": 8, "UNIFORM_RANK_FOUR": 24}
    assert set(CASES) == {k for k,c in source["cases"].items() if c["minor_status"] == "OPEN"}
    plan = ROOT / "Pruefplan.md"
    assert (ROOT / "PLAN.sha256").read_text() == sha256(plan.read_bytes()).hexdigest() + "  Pruefplan.md\n"
    return source


def build():
    source = input_data()
    controls = implementation_controls()
    results = {}
    for name in CASES:
        c = source["cases"][name]
        assert name == f"N{c['n']}_{c['family']}_{c['power']}"
        assert c["power"] in (20,21)
        assert c["minor_status"] == "OPEN"
        assert c["minor_row_labels"] == source["rows"]
        assert c["minor_column_labels"] == source["columns"][:4]
        assert len(c["response_bounds"]) == 4
        assert all(len(row) == 10 for row in c["response_bounds"])
        raw_b = [row[:4] for row in c["response_bounds"]]
        b = [[tuple(Q(endpoint) for endpoint in entry) for entry in row] for row in raw_b]
        assert all(lo <= hi for row in b for lo,hi in row)
        centre = [[(lo+hi)/2 for lo,hi in row] for row in b]
        determinant, p = inverse_adjugate(centre)
        item = {
            "n": c["n"], "family": c["family"], "power": c["power"],
            "terminal_weight": str(Q(1,2**c["power"])),
            "previous_minor_status": "OPEN", "original_leibniz_interval": c["minor_bounds"],
            "rows": ["p_y0","p_y1","p_y2","p_y3"], "columns": source["columns"][:4],
            "B": raw_b, "B_sha256": sha256(canonical(raw_b)).hexdigest(),
            "B0": string_matrix(centre), "det_B0": str(determinant),
            "det_B0_sign": "ZERO" if determinant == 0 else ("POSITIVE" if determinant > 0 else "NEGATIVE"),
            "midpoint_is_physical_state": "NOT_ASSERTED",
        }
        if p is None:
            item.update({"status":"OPEN_MIDPOINT_SINGULAR", "P4":None, "Z":None,
                         "row_norms":None, "r4":None, "certified_determinant_sign":"UNRESOLVED"})
        else:
            identity = [[Q(int(i == j)) for j in range(4)] for i in range(4)]
            assert matmul(p, centre) == matmul(centre, p) == identity
            z = interval_defect(p, b)
            assert all(lo == -hi for row in z for lo,hi in row), "Exact midpoint centering"
            rows, radius = norm_bound(z)
            status = status_from_norm(radius)
            item.update({
                "status": status, "P4": string_matrix(p), "Z": string_intervals(z),
                "left_inverse_identity": "PASS", "right_inverse_identity": "PASS",
                "row_norms": [str(x) for x in rows], "r4": str(radius),
                "r4_decimal_outer_12": outer_decimal(radius),
                "one_minus_r4": str(1-radius),
                "certified_determinant_sign": item["det_B0_sign"] if radius < 1 else "UNRESOLVED"
            })
        results[name] = item
    counts = dict(sorted(Counter(c["status"] for c in results.values()).items()))
    newly_certified = counts.get("UNIFORM_RANK_FOUR_VIA_FIXED_BLOCK_NORM",0)
    return {
        "schema": "native_boundary_fixed_block_norm_v0_1", "execution_status": "PASS",
        "source_commit": SOURCE_COMMIT, "source_pr": 466,
        "source_register_sha256": SOURCE_SHA,
        "source_contract_sha256": sha256((ROOT/"quellen/vorstudie/Anschlussvertrag.md").read_bytes()).hexdigest(),
        "plan_sha256": sha256((ROOT/"Pruefplan.md").read_bytes()).hexdigest(),
        "main_method": "Exact Fraction Leibniz auxiliary determinants, adjugate inverse and direct interval dot sums; no rounding.",
        "B_hash_convention": "sha256(json.dumps(original endpoint strings,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')); no trailing newline",
        "case_order": list(CASES), "cases": results,
        "implementation_controls": controls,
        "summary": {
            "scientific_cases":8, "previous_rank_counts":{"UNIFORM_RANK_FOUR":24,"OPEN":8},
            "new_status_counts":counts,
            "combined_rank_counts":{"UNIFORM_RANK_FOUR":24+newly_certified,"OPEN":8-newly_certified},
            "exact_midpoint_inverses":sum(c["P4"] is not None for c in results.values()),
            "two_sided_inverse_entries_checked":32*sum(c["P4"] is not None for c in results.values()),
            "norm_tests":sum(c["r4"] is not None for c in results.values()),
            "old_response_intervals_changed":0, "new_response_intervals":0,
            "new_image_cuts":0, "new_parameter_points":0, "new_roots":0,
            "other_minors":0, "numeric_scale_choices":0,
            "new_quantitative_determinant_bounds":0,
            "scope":"Original archived_pairs stationary boxes only; no extension of singleton parameter domains.",
            "physical_boundary_impulse":"NOT_DERIVED", "physical_material_transfer":"NOT_DERIVED",
            "retarded_dynamics":"NOT_DERIVED", "common_physical_initial_preparation":"NOT_PROVED",
            "P3":"HOLD", "pilot_radii":"8 NOT_RUN", "P3_checkpoints":"60 NOT_RUN"
        }
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        assert not (ROOT/"SHA256SUMS").exists(), "A sealed study is read-only"
    value = build()
    raw = encoded(value)
    if args.write:
        OUTPUT.write_bytes(raw)
    else:
        assert OUTPUT.read_bytes() == raw, "Main block-norm register differs"
    concise = {name:{"status":c["status"], "r4_outer":c.get("r4_decimal_outer_12"),
                     "sign":c["certified_determinant_sign"]} for name,c in value["cases"].items()}
    print(json.dumps({"execution_status":"PASS","cases":concise,
                      "summary":value["summary"],"register_sha256":sha256(raw).hexdigest()},sort_keys=True))


if __name__ == "__main__":
    main()
