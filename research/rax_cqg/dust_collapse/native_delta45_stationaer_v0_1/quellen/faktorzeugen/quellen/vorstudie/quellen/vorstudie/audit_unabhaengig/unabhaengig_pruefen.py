"""Independent exact sparse-polynomial derivation of the mixed boundary map.

Only pinned raw source data are used in the scientific construction. No main
implementation or main result is imported or read. This implementation uses
fractions.Fraction and its own sparse polynomial algebra, with edge-incidence
residues and a separately assembled edge Hessian. --check/default is read-only.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Active assertions are required; Python -O is unsupported.")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SOURCE_SHA = "d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f"
PLAN_SHA = "de024efff0329c5004d3c137b461e217ac0ccdc54cec58f2e5f015f9ad2d3153"
SOURCES_SHA = "c5431cfa90ecb73cc8bb81484860fc3b2d3f86fe74828aee8279cd6307def5c3"
SOURCE = ROOT / "quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/quellen/Stationaritaetsdaten.json.gz"
EARLY = (0, 1, 2, 3)
LATE = (7, 8, 9, 10)
ZERO_WEIGHTS = (15, 17, 20, 22)
FREE_OLD_Y = (4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22)
FREE_OLD_W = (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def constant(value):
    value = F(value)
    return {(): value} if value else {}


def variable(name):
    return {((name, 1),): F(1)}


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for monomial, coefficient in polynomial.items():
            result[monomial] = result.get(monomial, F(0)) + coefficient
            if not result[monomial]:
                del result[monomial]
    return result


def scale(polynomial, factor):
    factor = F(factor)
    return {key: value * factor for key, value in polynomial.items()} if factor else {}


def multiply(left, right):
    result = {}
    for lm, lc in left.items():
        for rm, rc in right.items():
            powers = dict(lm)
            for name, power in rm:
                powers[name] = powers.get(name, 0) + power
            monomial = tuple(sorted(powers.items()))
            result[monomial] = result.get(monomial, F(0)) + lc * rc
            if not result[monomial]:
                del result[monomial]
    return result


def derivative(polynomial, name):
    result = {}
    for monomial, coefficient in polynomial.items():
        powers = dict(monomial)
        power = powers.get(name, 0)
        if power:
            if power == 1:
                del powers[name]
            else:
                powers[name] = power - 1
            key = tuple(sorted(powers.items()))
            result[key] = result.get(key, F(0)) + coefficient * power
    return {key: value for key, value in result.items() if value}


def variables(polynomial):
    return {name for monomial in polynomial for name, _ in monomial}


def terms(polynomial):
    return [{"coefficient": str(coefficient), "powers": [[name, power] for name, power in monomial]}
            for monomial, coefficient in sorted(polynomial.items())]


def matrix_record(matrix, rows, columns):
    require(len(matrix) == len(rows) and all(len(row) == len(columns) for row in matrix), "Matrix label dimensions differ")
    return {"shape": [len(rows), len(columns)], "row_labels": list(rows), "column_labels": list(columns),
            "entries": [[terms(cell) for cell in row] for row in matrix]}


def zero_matrix(rows, columns):
    return [[{} for _ in range(columns)] for _ in range(rows)]


def matrix_equal(left, right, label, counts=None):
    require(len(left) == len(right), label + ": row count")
    compared = 0
    for i, (row_left, row_right) in enumerate(zip(left, right)):
        require(len(row_left) == len(row_right), label + ": column count")
        for j, (a, b) in enumerate(zip(row_left, row_right)):
            require(a == b, f"{label}: entry {i},{j}")
            compared += 1
    if counts is not None:
        counts[label] += compared


def jacobian(polynomials, names):
    return [[derivative(polynomial, name) for name in names] for polynomial in polynomials]


def matrix_product(left, right):
    require(bool(left) and bool(right) and all(len(row) == len(right) for row in left), "Matrix product shape")
    columns = list(zip(*right))
    return [[add(*(multiply(a, b) for a, b in zip(row, column))) for column in columns] for row in left]


def source_kernel(snapshot, n):
    order_rows = snapshot["old_orders"][str(n)]
    order = {tuple(pair) for pair in order_rows}
    require(len(order) == len(order_rows), "Duplicate order relation")
    require(all(0 <= i < n and 0 <= j < n and i != j and (j, i) not in order for i, j in order), "Invalid strict order")
    require(all((i, k) in order for i, j in order for jj, k in order if j == jj), "Nontransitive order")
    raw_coefficients = snapshot["old_coefficients"][str(n)]
    coefficients = {(i, j): F(coefficient) for i, j, coefficient in raw_coefficients}
    require(len(coefficients) == len(raw_coefficients), "Duplicate coefficient")
    require(set(coefficients) <= order, "Noncausal coefficient")
    return order, coefficients


def build_family(snapshot, n):
    terminal = n - 1
    births = tuple(range(23, terminal))
    free_y, free_w = FREE_OLD_Y + births, FREE_OLD_W + births
    z = [f"y{i}" for i in free_y] + [f"w{i}" for i in free_w]
    e = [f"y{i}" for i in EARLY]
    ell = [f"y{i}" for i in LATE]
    c = [f"w{i}" for i in EARLY + LATE] + ["tau", "W"]
    pbar = [f"pbar{i}" for i in EARLY]
    unknowns, inputs = z + ell, e + c + pbar
    f_labels = [f"density_w{i}" for i in free_w] + [f"flow_y{i}" for i in free_y]
    p_labels = [f"p_y{i}" for i in EARLY]
    row_labels = f_labels + [f"p_y{i}-pbar{i}" for i in EARLY]
    nz, nu = len(z), len(unknowns)
    require((nz, nu) == ((28, 32) if n == 25 else (30, 34)), "Wrong dimensions")
    require(len(set(unknowns + inputs)) == len(unknowns + inputs), "Input and unknown labels overlap")
    require(set(free_y) | set(EARLY + LATE + (terminal,)) == set(range(n)), "Clock partition")
    require(set(free_y).isdisjoint(EARLY + LATE + (terminal,)), "Clock role overlap")
    require(set(free_w).isdisjoint(ZERO_WEIGHTS + EARLY + LATE + (terminal,)), "Weight role overlap")
    require(set(free_w) | set(ZERO_WEIGHTS + EARLY + LATE + (terminal,)) == set(range(n)), "Weight partition")
    require(set(ZERO_WEIGHTS) <= set(free_y), "Null-weight clocks were removed")
    require("y7" in unknowns and "tau" in inputs, "Terminal and late clock slots identified")
    clocks = [variable("tau" if i == terminal else f"y{i}") for i in range(n)]
    weights = [constant(0) if i in ZERO_WEIGHTS else variable("W" if i == terminal else f"w{i}") for i in range(n)]
    clock_labels = ["tau" if i == terminal else f"y{i}" for i in range(n)]
    weight_labels = [None if i in ZERO_WEIGHTS else "W" if i == terminal else f"w{i}" for i in range(n)]
    order, kernel = source_kernel(snapshot, n)
    old_order, old_kernel = source_kernel(snapshot, 23)
    require({pair for pair in order if max(pair) < 23} == old_order, "Old order restriction changed")
    require({pair: value for pair, value in kernel.items() if max(pair) < 23} == old_kernel, "Old coefficient restriction changed")
    require(all(i in EARLY for i, j in order if j in EARLY), "Early sites do not form an initial ideal")
    counts = Counter()

    # Full Q includes held-only terms. No edge is discarded because both its
    # clocks happen to be held; only the fixed zero-weight stratum is imposed.
    q = scale(add(*weights), 19)
    density = [constant(19) for _ in range(n)]
    flow = [{} for _ in range(n)]
    for (a, b), coefficient in sorted(kernel.items()):
        delta = add(clocks[b], scale(clocks[a], -1))
        square = multiply(delta, delta)
        q = add(q, scale(multiply(weights[b], square), coefficient))
        density[b] = add(density[b], scale(square, coefficient))
        current = scale(multiply(weights[b], delta), coefficient)
        flow[a] = add(flow[a], current)
        flow[b] = add(flow[b], scale(current, -1))
    f = [density[i] for i in free_w] + [flow[i] for i in free_y]
    pi = [scale(flow[i], F(-1, 19)) for i in EARLY]
    early_weights = [scale(density[i], F(1, 38)) for i in EARLY]
    g = f + [add(value, scale(variable(label), -1)) for value, label in zip(pi, pbar)]
    L = zero_matrix(nz, nz)
    Linv = zero_matrix(nz, nz)
    for i in range(len(free_w)):
        L[i][len(free_y) + i] = constant(1)
        Linv[len(free_y) + i][i] = constant(1)
    for i in range(len(free_y)):
        L[len(free_w) + i][i] = constant(F(-1, 2))
        Linv[i][len(free_w) + i] = constant(-2)
    identity = [[constant(int(i == j)) for j in range(nz)] for i in range(nz)]
    matrix_equal(matrix_product(L, Linv), identity, "L_times_Linv_entries", counts)
    matrix_equal(matrix_product(Linv, L), identity, "Linv_times_L_entries", counts)
    gradient_z = [[derivative(q, name)] for name in z]
    matrix_equal([[value] for value in f], matrix_product(L, gradient_z), "residual_from_Q_entries", counts)
    matrix_equal([[value] for value in pi], [[scale(derivative(q, name), F(1, 38))] for name in e], "early_clock_from_Q_entries", counts)
    matrix_equal([[value] for value in early_weights], [[scale(derivative(q, f"w{i}"), F(1, 38))] for i in EARLY], "early_weight_from_Q_entries", counts)

    # Independent full Hessian assembly by the local second variations of an
    # individual weighted edge, without differentiating the assembled Q or F.
    active = z + e + ell + c
    position = {name: i for i, name in enumerate(active)}
    require(len(position) == len(active) == 2 * n - 4, "Full active variable inventory")
    hessian = zero_matrix(len(active), len(active))
    def add_h(row, column, value):
        i, j = position[row], position[column]
        hessian[i][j] = add(hessian[i][j], value)
    for (a, b), coefficient in sorted(kernel.items()):
        if b in ZERO_WEIGHTS:
            continue
        ya, yb, wb = clock_labels[a], clock_labels[b], weight_labels[b]
        ww = scale(weights[b], 2 * coefficient)
        delta = scale(add(clocks[b], scale(clocks[a], -1)), 2 * coefficient)
        add_h(ya, ya, ww); add_h(yb, yb, ww)
        add_h(ya, yb, scale(ww, -1)); add_h(yb, ya, scale(ww, -1))
        add_h(ya, wb, scale(delta, -1)); add_h(wb, ya, scale(delta, -1))
        add_h(yb, wb, delta); add_h(wb, yb, delta)
    direct_hessian = [[derivative(derivative(q, row), column) for column in active] for row in active]
    matrix_equal(hessian, direct_hessian, "edge_full_Hessian_entries", counts)
    matrix_equal(hessian, list(map(list, zip(*hessian))), "full_Hessian_symmetry_entries", counts)
    def block(rows, columns):
        return [[hessian[position[row]][position[column]] for column in columns] for row in rows]
    hz = block(z, z)
    j = jacobian(f, z)
    fl = jacobian(f, ell)
    hez, hel, hee = block(e, z), block(e, ell), block(e, e)
    matrix_equal(j, matrix_product(L, hz), "J_equals_L_Hzz_entries", counts)
    matrix_equal(fl, matrix_product(L, block(z, ell)), "Fl_equals_L_Hzl_entries", counts)
    matrix_equal(hel, zero_matrix(4, 4), "direct_Hel_zero_entries", counts)
    gu = jacobian(g, unknowns)
    ge = jacobian(g, e)
    gc = jacobian(g, c)
    gp = jacobian(g, pbar)
    def composed(names):
        return matrix_product(L, block(z, names)) + [[scale(cell, F(1, 38)) for cell in row] for row in block(e, names)]
    matrix_equal(gu, composed(unknowns), "mixed_unknown_Jacobian_entries", counts)
    matrix_equal(ge, composed(e), "mixed_early_input_entries", counts)
    matrix_equal(gc, composed(c), "mixed_remaining_input_entries", counts)
    expected_gp = zero_matrix(nz, 4) + [[constant(-int(i == j)) for j in range(4)] for i in range(4)]
    matrix_equal(gp, expected_gp, "mixed_covector_input_entries", counts)
    expected_early = [constant(19),
                      add(constant(19), multiply(add(clocks[1], scale(clocks[0], -1)), add(clocks[1], scale(clocks[0], -1)))),
                      add(constant(19), scale(multiply(add(clocks[2], scale(clocks[0], -1)), add(clocks[2], scale(clocks[0], -1))), -9),
                          multiply(add(clocks[2], scale(clocks[1], -1)), add(clocks[2], scale(clocks[1], -1)))),
                      add(constant(19), scale(multiply(add(clocks[3], scale(clocks[0], -1)), add(clocks[3], scale(clocks[0], -1))), 16),
                          scale(multiply(add(clocks[3], scale(clocks[1], -1)), add(clocks[3], scale(clocks[1], -1))), -9),
                          multiply(add(clocks[3], scale(clocks[2], -1)), add(clocks[3], scale(clocks[2], -1))))]
    for i, value in enumerate(early_weights):
        require(value == scale(expected_early[i], F(1, 38)), "Explicit early-weight formula differs")
        require(variables(value) <= set(e), "Early-weight covector depends on non-early data")
        counts["early_weight_only_early_clock_identities"] += 1
        for name in unknowns + inputs:
            if name not in e:
                require(not derivative(value, name), "Nonzero early-weight derivative outside early clocks")
                counts["early_weight_other_mixed_argument_derivatives_zero"] += 1
    # Confirm exact first-variation distinction without changing any boundary
    # condition or solving a new equation.
    legendre_term = scale(add(*(multiply(variable(a), variable(b)) for a, b in zip(pbar, e))), -38)
    require(all(not derivative(legendre_term, name) for name in unknowns), "Held early-coordinate term changed free variations")
    counts["held_early_term_unknown_derivatives_zero"] += nu

    polynomials = {
        "Q": matrix_record([[q]], ["Q"], ["value"]),
        "F": matrix_record([[value] for value in f], f_labels, ["value"]),
        "p_I": matrix_record([[value] for value in pi], p_labels, ["value"]),
        "p_early_weights": matrix_record([[value] for value in early_weights], [f"p_w{i}" for i in EARLY], ["value"]),
        "G": matrix_record([[value] for value in g], row_labels, ["value"]),
        "L": matrix_record(L, f_labels, z),
        "J": matrix_record(j, f_labels, z),
        "F_l": matrix_record(fl, f_labels, ell),
        "H_ez": matrix_record(hez, e, z),
        "H_el": matrix_record(hel, e, ell),
        "H_ee": matrix_record(hee, e, e),
        "G_u": matrix_record(gu, row_labels, unknowns),
        "G_e": matrix_record(ge, row_labels, e),
        "G_c": matrix_record(gc, row_labels, c),
        "G_pbar": matrix_record(gp, row_labels, pbar),
    }
    family = {"N": n, "kernel": "archived_pairs", "terminal_site": terminal,
              "free_clock_sites": list(free_y), "free_weight_sites": list(free_w),
              "fixed_zero_weight_sites": list(ZERO_WEIGHTS),
              "variables": {"z": z, "e": e, "l": ell, "c": c, "pbar": pbar,
                            "unknowns": unknowns, "inputs": inputs},
              "row_labels": row_labels, "polynomials": polynomials}
    return family, counts


def controls():
    x, y = variable("x"), variable("y")
    p = multiply(x, multiply(x, y))
    require(derivative(p, "x") == scale(multiply(x, y), 2), "Synthetic x derivative")
    require(derivative(derivative(p, "x"), "y") == scale(x, 2), "Synthetic mixed derivative")
    require(add(p, scale(p, -1)) == {}, "Synthetic exact cancellation")
    require(terms(add(constant(F(-2, 3)), scale(y, F(1, 5)), multiply(x, y))) == [
        {"coefficient": "-2/3", "powers": []},
        {"coefficient": "1", "powers": [["x", 1], ["y", 1]]},
        {"coefficient": "1/5", "powers": [["y", 1]]}], "Canonical monomial order")
    require(multiply(add(x, y), add(x, scale(y, -1))) == add(multiply(x, x), scale(multiply(y, y), -1)), "Synthetic product expansion")
    return {"sparse_product_rule": "PASS", "mixed_differentiation": "PASS", "exact_cancellation": "PASS",
            "canonical_term_order_and_rational_strings": "PASS", "independent_product_expansion": "PASS"}


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def build():
    require(sha256((ROOT / "Pruefplan.md").read_bytes()).hexdigest() == PLAN_SHA, "Sealed plan differs")
    require(sha256((ROOT / "Quellen.json").read_bytes()).hexdigest() == SOURCES_SHA, "Sealed source inventory differs")
    inventory = json.loads((ROOT / "Quellen.json").read_text())
    source_root = ROOT / "quellen/vorstudie"
    files = {path.relative_to(source_root).as_posix(): path for path in source_root.rglob("*") if path.is_file()}
    require(set(files) == set(inventory["source_sha256"]), "Snapshot membership differs")
    require(len(files) == inventory["source_file_count"] == 164, "Snapshot file count differs")
    for name, path in files.items():
        require(not path.is_symlink(), "Snapshot symlink")
        require(sha256(path.read_bytes()).hexdigest() == inventory["source_sha256"][name], "Snapshot bytes differ: " + name)
    raw = SOURCE.read_bytes()
    require(sha256(raw).hexdigest() == SOURCE_SHA, "Pinned raw source differs")
    snapshot = json.loads(gzip.decompress(raw))
    require(tuple(snapshot["free_clock_sites_N23"]) == FREE_OLD_Y, "Original free-clock mask differs")
    require(tuple(snapshot["free_weight_sites_N23"]) == FREE_OLD_W, "Original free-weight mask differs")
    require(snapshot["density_constant"] == 19, "Density constant differs")
    require(tuple(snapshot["kernel_coefficients"]) == (1, -9, 16, -8), "Geometric layer coefficients differ")
    old_order, old_kernel = source_kernel(snapshot, 23)
    geometric = {}
    for i, j in old_order:
        size = sum((i, k) in old_order and (k, j) in old_order for k in range(23))
        coefficient = F((1, -9, 16, -8)[size] if size < 4 else 0)
        if coefficient:
            geometric[i, j] = coefficient
    modifications = [[i, j, str(geometric.get((i, j), F(0))), str(old_kernel.get((i, j), F(0)))]
                     for i, j in sorted(set(geometric) | set(old_kernel))
                     if geometric.get((i, j), F(0)) != old_kernel.get((i, j), F(0))]
    require(modifications == [
        [15, 16, "1", "99999999999/100000000000"],
        [16, 18, "1", "99999999999/100000000000"],
        [17, 18, "1", "99999999999/100000000000"],
        [18, 7, "1", "99999999999/100000000000"],
        [22, 7, "1", "-81/8"], [22, 21, "1", "101"]], "Six archived kernel modifications differ")
    families, counts = {}, Counter()
    for n in (25, 26):
        family, family_counts = build_family(snapshot, n)
        families[f"N{n}"] = family
        counts.update(family_counts)
    require(families["N25"]["polynomials"]["p_early_weights"] == families["N26"]["polynomials"]["p_early_weights"], "Early-weight formulas differ between orders")
    summary = {"execution_status": "PASS", "orders": 2, "mixed_equations": 66,
               "unknown_dimensions": {"N25": 32, "N26": 34}, "inputs_per_order": 18,
               "source_snapshot_files_verified": 164,
               "exact_comparison_counts": dict(sorted(counts.items())),
               "new_roots": 0, "new_intervals": 0, "new_parameter_points": 0,
               "new_minors": 0, "numerical_scale_choice": "NONE",
               "P3": "HOLD", "pilot_radii": "8 NOT_RUN", "P3_checkpoints": "60 NOT_RUN",
               "physical_boundary_impulse": "NOT_DERIVED", "physical_material_transfer": "NOT_DERIVED",
               "retarded_dynamics": "NOT_DERIVED", "common_physical_initial_preparation": "NOT_PROVED"}
    return {"schema": "mixed_boundary_map_independent_sparse_polynomials_v0_1",
            "execution_status": "PASS", "source_sha256": SOURCE_SHA,
            "source_path": SOURCE.relative_to(ROOT).as_posix(), "plan_sha256": PLAN_SHA,
            "source_inventory_sha256": SOURCES_SHA,
            "method": "Fraction sparse polynomials; edge-incidence residues; independent local edge Hessian",
            "canonical_terms": "Monomial powers sorted by variable name; terms ascending lexicographic by tuple(powers); rational strings reduced; zero []",
            "unchanged_archived_kernel_modifications": modifications,
            "main_results_used_as_inputs": False, "families": families,
            "summary": summary, "synthetic_controls": controls(),
            "independence_limit": "Separate internal implementation on the same pinned original sources; no external replication or proof-assistant verification"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        require(not (ROOT / "SHA256SUMS").exists(), "Refusing to mutate sealed study")
    value = build()
    register = encoded(value)
    summary = encoded(value["summary"])
    for name, data in (("Unabhaengiges_Register.json", register), ("SUMMARY.json", summary)):
        path = HERE / name
        if args.write:
            path.write_bytes(data)
        else:
            require(path.read_bytes() == data, "Independent register differs: " + name)
    print(json.dumps({"execution_status": "PASS", "mode": "WRITE" if args.write else "READ_ONLY_CHECK",
                      "register_sha256": sha256(register).hexdigest(), **value["summary"]}, sort_keys=True))


if __name__ == "__main__":
    main()
