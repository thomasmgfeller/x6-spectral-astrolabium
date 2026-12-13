"""Independent exact midpoint-radius replay of the fixed eight-block contract.

The only scientific input is the pinned previous response register. The main
implementation and its output are neither imported nor used as inputs. The
default and --check are read-only. --write is for initial assembly only and
is refused after the enclosing study has been sealed.
"""
from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Active assertions are required; Python -O is unsupported.")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SOURCE = ROOT / "quellen/vorstudie/audit_intervalle/Antwortregister.json"
PIN = "ded9abfab3e895056fa1b426dabdad7359c6948d59dd148a50570fc89cbcb0f8"
CASES = tuple(f"N{n}_{family}_{m}" for n in (25, 26)
              for family in ("heavy", "light") for m in (20, 21))
ROWS = ("y0", "y1", "y2", "y3")
COLUMNS = ("y7", "y8", "y9", "y10", "w7", "w8", "w9", "w10", "tau", "W")
NORMAL = "UNIFORM_RANK_FOUR_VIA_FIXED_BLOCK_NORM"


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")


def compact_hash(value):
    return sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                             separators=(",", ":")).encode("utf-8")).hexdigest()


def determinant(a):
    """Exact recursive Laplace expansion, with no pivot selection."""
    n = len(a)
    assert n and all(len(row) == n for row in a)
    if n == 1:
        return a[0][0]
    return sum(((-1) ** j * a[0][j] * determinant(
        [row[:j] + row[j + 1:] for row in a[1:]]) for j in range(n)), F(0))


def multiply(a, b):
    assert a and b and all(len(row) == len(b) for row in a)
    width = len(b[0])
    assert all(len(row) == width for row in b)
    return [[sum((left * right for left, right in zip(row, column)), F(0))
             for column in zip(*b)] for row in a]


def inverse_adjugate(a, det):
    assert det != 0
    n = len(a)
    adj = [[(-1) ** (i + j) * determinant(
        [row[:i] + row[i + 1:] for index, row in enumerate(a) if index != j])
            for j in range(n)] for i in range(n)]
    result = [[x / det for x in row] for row in adj]
    identity = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    assert multiply(result, a) == identity, "Left inverse identity failed"
    assert multiply(a, result) == identity, "Right inverse identity failed"
    return result


def display_bounds(value, digits=18):
    """Exact directed decimal enclosure, computed with integer division."""
    scale = 10 ** digits
    numerator = value.numerator * scale
    lower = numerator // value.denominator
    upper = -((-numerator) // value.denominator)

    def decimal(integer):
        sign = "-" if integer < 0 else ""
        integer = abs(integer)
        return f"{sign}{integer // scale}.{integer % scale:0{digits}d}"

    result = [decimal(lower), decimal(upper)]
    assert F(result[0]) <= value <= F(result[1])
    return result


def classify(det, norm=None):
    if det == 0:
        assert norm is None
        return "OPEN_MIDPOINT_SINGULAR"
    assert norm is not None and norm >= 0
    return NORMAL if norm < 1 else "OPEN_NORM_BOUND"


def strings(matrix):
    return [[str(x) for x in row] for row in matrix]


def validate_input(data):
    assert tuple(data["rows"]) == ROWS, "Original row order differs"
    assert tuple(data["columns"]) == COLUMNS, "Original column order differs"
    assert len(data["cases"]) == 32
    assert data["summary"]["response_intervals"] == 1280
    assert data["summary"]["minor_status_counts"] == {"OPEN": 8, "UNIFORM_RANK_FOUR": 24}
    assert tuple(sorted(name for name, case in data["cases"].items()
                        if case["minor_status"] == "OPEN")) == CASES
    for name in CASES:
        case = data["cases"][name]
        n, family, m = name.split("_")
        assert case["n"] == int(n[1:]) and case["family"] == family and case["power"] == int(m)
        assert case["minor_status"] == "OPEN" and case["minor_sign"] == "UNRESOLVED"
        assert case["minor_row_labels"] == list(ROWS)
        assert case["minor_column_labels"] == list(COLUMNS[:4])
        bounds = case["response_bounds"]
        assert len(bounds) == 4 and all(len(row) == 10 for row in bounds)
        for row in bounds:
            for endpoints in row:
                assert len(endpoints) == 2 and all(isinstance(x, str) for x in endpoints)
                assert all(str(F(x)) == x for x in endpoints), "Noncanonical rational endpoint"
                assert F(endpoints[0]) <= F(endpoints[1])


def one_case(name, old):
    # Preserve the exact endpoint strings before rational conversion.
    b_strings = [[list(cell) for cell in row[:4]] for row in old["response_bounds"]]
    assert b_strings == [row[:4] for row in old["response_bounds"]]
    b = [[tuple(F(x) for x in cell) for cell in row] for row in b_strings]
    midpoint = [[(low + high) / 2 for low, high in row] for row in b]
    radius = [[(high - low) / 2 for low, high in row] for row in b]
    assert all(x >= 0 for row in radius for x in row)
    for i in range(4):
        for j in range(4):
            assert (midpoint[i][j] - radius[i][j], midpoint[i][j] + radius[i][j]) == b[i][j]
    det = determinant(midpoint)
    record = {
        "case": name, "n": old["n"], "family": old["family"], "power": old["power"],
        "terminal_weight": str(F(1, 2 ** old["power"])), "old_minor_status": "OPEN",
        "old_minor_bounds": old["minor_bounds"], "B": b_strings,
        "B_sha256": compact_hash(b_strings), "B0": strings(midpoint),
        "radius_D": strings(radius), "det_B0": str(det),
        "midpoint_det_sign": "ZERO" if det == 0 else "POSITIVE" if det > 0 else "NEGATIVE",
        "midpoint_is_physical_point": "NOT_CLAIMED",
    }
    if det == 0:
        record.update({"status": classify(det), "P4": None, "Z": None,
                       "row_sums": None, "r4": None, "r4_decimal_outer_18": None,
                       "uniform_determinant_sign": "UNRESOLVED",
                       "inverse_identities": "NOT_APPLICABLE_MIDPOINT_SINGULAR"})
        return record
    inverse = inverse_adjugate(midpoint, det)
    # Independent interval evaluation: P4 B0=I implies exact cancellation of
    # all midpoint terms. Interval radii propagate as abs(P4) times D.
    absolute_inverse = [[abs(x) for x in row] for row in inverse]
    deviation_radius = multiply(absolute_inverse, radius)
    assert all(x >= 0 for row in deviation_radius for x in row)
    z = [[[-x, x] for x in row] for row in deviation_radius]
    row_sums = [sum(row, F(0)) for row in deviation_radius]
    norm = max(row_sums)
    status = classify(det, norm)
    record.update({
        "P4": strings(inverse),
        "Z": [[[str(low), str(high)] for low, high in row] for row in z],
        "row_sums": [str(x) for x in row_sums], "r4": str(norm),
        "r4_decimal_outer_18": display_bounds(norm),
        "status": status, "inverse_identities": "P4_B0_AND_B0_P4_EXACT_IDENTITY",
        "uniform_determinant_sign": record["midpoint_det_sign"] if status == NORMAL else "UNRESOLVED",
    })
    return record


def parse_source(raw):
    assert sha256(raw).hexdigest() == PIN, "Pinned scientific input differs"
    data = json.loads(raw)
    validate_input(data)
    return data


def controls(raw, data):
    """Synthetic implementation tests; these are not scientific input cases."""
    a = [[F(2), F(-3)], [F(5), F(7)]]
    assert determinant(a) == 29
    inverse = inverse_adjugate(a, F(29))
    assert inverse == [[F(7, 29), F(3, 29)], [F(-5, 29), F(2, 29)]]
    assert determinant([[F(1), F(2)], [F(2), F(4)]]) == 0
    assert classify(F(0)) == "OPEN_MIDPOINT_SINGULAR"
    assert classify(F(1), F(1)) == "OPEN_NORM_BOUND"
    assert classify(F(1), F(999, 1000)) == NORMAL
    assert classify(F(-1), F(1001, 1000)) == "OPEN_NORM_BOUND"
    assert multiply([[F(2), F(3)], [F(5), F(7)]],
                    [[F(1, 10), F(1, 20)], [F(1, 4), F(1, 8)]]) == [
                        [F(19, 20), F(19, 40)], [F(9, 4), F(9, 8)]]
    assert multiply([[abs(x) for x in row] for row in inverse],
                    [[F(1, 10), F(1, 20)], [F(1, 4), F(1, 8)]]) == [
                        [F(1, 20), F(1, 40)], [F(1, 29), F(1, 58)]]
    assert display_bounds(F(-1, 3), 3) == ["-0.334", "-0.333"]
    assert display_bounds(F(1, 3), 3) == ["0.333", "0.334"]
    try:
        classify(F(1), F(-1))
    except AssertionError:
        pass
    else:
        raise AssertionError("Negative norm was not rejected")
    def must_reject(callback):
        try:
            callback()
        except (AssertionError, KeyError):
            return
        raise AssertionError("Invalid synthetic input was not rejected")

    must_reject(lambda: parse_source(raw + b"\n"))
    missing = {key: value for key, value in data.items() if key != "rows"}
    must_reject(lambda: validate_input(missing))
    reversed_rows = dict(data, rows=list(reversed(data["rows"])))
    must_reject(lambda: validate_input(reversed_rows))
    reversed_interval = deepcopy(data)
    reversed_interval["cases"][CASES[0]]["response_bounds"][0][0].reverse()
    must_reject(lambda: validate_input(reversed_interval))
    return {"exact_adjugate_and_two_sided_identity": "PASS", "singular_branch": "PASS",
            "strict_norm_threshold_below_equal_above_one": "PASS", "positive_radius_propagation": "PASS",
            "signed_directed_decimal_display": "PASS", "negative_norm_rejection": "PASS",
            "source_hash_gate": "PASS", "required_input_field_gate": "PASS",
            "row_order_gate": "PASS", "ordered_interval_gate": "PASS"}


def build():
    raw = SOURCE.read_bytes()
    data = parse_source(raw)
    tested_controls = controls(raw, data)
    cases = {name: one_case(name, data["cases"][name]) for name in CASES}
    status_counts = dict(sorted(Counter(case["status"] for case in cases.values()).items()))
    sign_counts = dict(sorted(Counter(case["uniform_determinant_sign"] for case in cases.values()).items()))
    summary = {
        "cases": len(cases), "source_response_intervals": 1280,
        "source_minor_status_counts": {"OPEN": 8, "UNIFORM_RANK_FOUR": 24},
        "source_intervals_in_selected_blocks": 128,
        "midpoint_determinants": 8,
        "midpoint_inverses": sum(case["P4"] is not None for case in cases.values()),
        "two_sided_inverse_identity_checks": 2 * sum(case["P4"] is not None for case in cases.values()),
        "norm_bounds": sum(case["r4"] is not None for case in cases.values()),
        "status_counts": status_counts, "uniform_sign_counts": sign_counts,
        "new_response_intervals": 0, "new_parameter_points": 0,
        "new_image_steps": 0, "alternative_minors": 0, "numerical_scale_choice": "NONE",
        "P3": "HOLD", "pilot_radii": "8 NOT_RUN", "P3_checkpoints": "60 NOT_RUN",
        "physical_boundary_impulse": "NOT_DERIVED", "physical_material_transfer": "NOT_DERIVED",
        "retarded_dynamics": "NOT_DERIVED", "common_physical_initial_preparation": "NOT_PROVED",
    }
    return {
        "schema": "fixed_block_norm_independent_v0_1", "execution_status": "PASS",
        "source_register_sha256": PIN,
        "source_path": "quellen/vorstudie/audit_intervalle/Antwortregister.json",
        "scientific_input": "Only the pinned original response intervals; no main-run results imported",
        "method": "Exact rational Laplace adjugate inverse and independent midpoint-radius interval identity",
        "hash_convention": "SHA256 of sorted-key compact UTF-8 JSON of raw rational-string endpoint matrix B",
        "rows": ["p_y0", "p_y1", "p_y2", "p_y3"], "columns": list(COLUMNS[:4]),
        "matrix_names": {"B0": "4x4 endpoint midpoint; not old Hessian H_IB", "radius_D": "4x4 interval radii; not old free-variable scaling D"},
        "cases": cases, "summary": summary, "synthetic_controls": tested_controls,
        "independence_limit": "Separate internal implementation on the same original data; no external replication or proof assistant",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        assert not (ROOT / "SHA256SUMS").exists(), "Refusing to rewrite sealed study"
    raw_before = SOURCE.read_bytes()
    metadata_before = SOURCE.stat().st_mtime_ns
    register = build()
    output = HERE / "Unabhaengiges_Register.json"
    summary_output = HERE / "SUMMARY.json"
    blobs = {output: encode(register), summary_output: encode(register["summary"])}
    for path, blob in blobs.items():
        if args.write:
            path.write_bytes(blob)
        else:
            assert path.read_bytes() == blob, "Independent register differs: " + path.name
    assert SOURCE.read_bytes() == raw_before and SOURCE.stat().st_mtime_ns == metadata_before
    print(json.dumps({"execution_status": "PASS", "mode": "WRITE" if args.write else "READ_ONLY_CHECK",
                      "register_sha256": sha256(blobs[output]).hexdigest(),
                      **register["summary"]}, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
