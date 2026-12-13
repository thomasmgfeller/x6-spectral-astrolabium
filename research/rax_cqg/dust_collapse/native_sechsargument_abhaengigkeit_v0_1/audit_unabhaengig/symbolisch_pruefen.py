"""Independent six-argument polynomial derivative, before interval unblinding.

The original order/kernel snapshot is the only scientific calculation input.
The prior independently sealed Fraction algebra is reused transparently as a
general algebra library. No new primary implementation or result is accessed.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
import gzip
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import re
import sys

if not __debug__:
    raise RuntimeError("Active assertions are required; Python -O is unsupported.")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
RAW_SHA = "d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f"
OLD_CODE_SHA = "3632f4a8f4431fcdb1e30d19a6179db9d69bd349a8309ea8beecfe5f62c49f77"
OLD_MANIFEST_SHA = "cb407034f1f9c19e5a72e283624b2841ca0bb543ff54c67063b7335c27d1ca38"
CONTRACT_SHA = "31ee4add196cbae9c900788141a6f5e674711fd00b984fc106ae8a59943bf08f"
PLAN_SHA = "4175f6e7ac018466e9d52d0e72e21c4d4cf3af8e3e8cc6f08891533fe9b04d16"
RAW_RELATIVE = "quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/quellen/Stationaritaetsdaten.json.gz"
EARLY = (0, 1, 2, 3)
LATE = (7, 8, 9, 10)
ZERO = (15, 17, 20, 22)
OLD_Y = (4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22)
OLD_W = (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21)
Q_ARGUMENTS = ("w7", "w8", "w9", "w10", "tau", "W")


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def verify_source(study):
    raw_manifest = (study / "SHA256SUMS").read_bytes()
    require(sha256(raw_manifest).hexdigest() == OLD_MANIFEST_SHA, "Previous manifest differs")
    entries = {}
    for line in raw_manifest.decode().splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        require(match is not None, "Malformed source manifest line")
        expected, name = match.groups()
        path = Path(name)
        require(not path.is_absolute() and ".." not in path.parts and name not in entries, "Invalid source path")
        entries[name] = expected
    actual = {path.relative_to(study).as_posix(): path for path in study.rglob("*") if path.is_file()}
    require(set(actual) == set(entries) | {"SHA256SUMS"}, "Previous study file membership differs")
    for name, expected in entries.items():
        require(not actual[name].is_symlink(), "Source symlink")
        require(sha256(actual[name].read_bytes()).hexdigest() == expected, "Previous source bytes differ: " + name)
    require(sha256((study / "Anschlussvertrag.md").read_bytes()).hexdigest() == CONTRACT_SHA, "Contract differs")
    return len(actual)


def prior_algebra(study):
    path = study / "audit_unabhaengig/unabhaengig_pruefen.py"
    require(sha256(path.read_bytes()).hexdigest() == OLD_CODE_SHA, "Prior Fraction algebra differs")
    spec = importlib.util.spec_from_file_location("sealed_prior_fraction_algebra", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def kernel(snapshot, n):
    pairs = snapshot["old_orders"][str(n)]
    order = {tuple(pair) for pair in pairs}
    require(len(order) == len(pairs), "Duplicate strict order")
    require(all(0 <= i < n and 0 <= j < n and i != j and (j, i) not in order for i, j in order), "Invalid strict order")
    require(all((i, k) in order for i, j in order for jj, k in order if j == jj), "Nontransitive order")
    rows = snapshot["old_coefficients"][str(n)]
    coefficients = {(i, j): F(value) for i, j, value in rows}
    require(len(coefficients) == len(rows) and set(coefficients) <= order, "Invalid kernel inventory")
    return order, coefficients


def family(snapshot, n, algebra):
    add, scale, mul = algebra.add, algebra.scale, algebra.multiply
    const, var, diff = algebra.constant, algebra.variable, algebra.derivative
    terminal = n - 1
    births = tuple(range(23, terminal))
    free_y, free_w = OLD_Y + births, OLD_W + births
    z = [f"y{i}" for i in free_y] + [f"w{i}" for i in free_w]
    ell = [f"y{i}" for i in LATE]
    early_y = [f"y{i}" for i in EARLY]
    early_w = [f"w{i}" for i in EARLY]
    pbar = [f"pbar{i}" for i in EARLY]
    u = z + ell
    a = early_y + early_w + pbar
    require(len(set(u + a + list(Q_ARGUMENTS))) == len(u + a + list(Q_ARGUMENTS)), "Mixed variables overlap")
    require(set(ZERO) <= set(free_y) and set(ZERO).isdisjoint(free_w), "Fixed null stratum changed")
    row_labels = [f"density_w{i}" for i in free_w] + [f"flow_y{i}" for i in free_y] + [f"p_y{i}-pbar{i}" for i in EARLY]
    clock_names = ["tau" if i == terminal else f"y{i}" for i in range(n)]
    weight_names = [None if i in ZERO else "W" if i == terminal else f"w{i}" for i in range(n)]
    y = [var(name) for name in clock_names]
    w = [{} if name is None else var(name) for name in weight_names]
    order, coefficients = kernel(snapshot, n)
    order_old, coefficients_old = kernel(snapshot, 23)
    require({p for p in order if max(p) < 23} == order_old, "Old order restriction differs")
    require({p: c for p, c in coefficients.items() if max(p) < 23} == coefficients_old, "Old kernel restriction differs")
    q_action = scale(add(*w), 19)
    density = [const(19) for _ in range(n)]
    flow = [{} for _ in range(n)]
    direct_density_q = [[{} for _ in Q_ARGUMENTS] for _ in range(n)]
    direct_flow_q = [[{} for _ in Q_ARGUMENTS] for _ in range(n)]
    for (i, j), coefficient in sorted(coefficients.items()):
        delta = add(y[j], scale(y[i], -1))
        square = mul(delta, delta)
        q_action = add(q_action, scale(mul(w[j], square), coefficient))
        density[j] = add(density[j], scale(square, coefficient))
        current = scale(mul(w[j], delta), coefficient)
        flow[i] = add(flow[i], current)
        flow[j] = add(flow[j], scale(current, -1))
        # Differentiate one edge by its source/target slot incidence. This
        # uses Kronecker slot indicators, not derivative(G, q).
        for column, argument in enumerate(Q_ARGUMENTS):
            clock_incidence = int(clock_names[j] == argument) - int(clock_names[i] == argument)
            weight_incidence = int(weight_names[j] == argument)
            dq_density = scale(delta, 2 * coefficient * clock_incidence)
            dq_current = scale(add(scale(delta, weight_incidence), scale(w[j], clock_incidence)), coefficient)
            direct_density_q[j][column] = add(direct_density_q[j][column], dq_density)
            direct_flow_q[i][column] = add(direct_flow_q[i][column], dq_current)
            direct_flow_q[j][column] = add(direct_flow_q[j][column], scale(dq_current, -1))
    f = [density[i] for i in free_w] + [flow[i] for i in free_y]
    q_derived_f = [diff(q_action, f"w{i}") for i in free_w] + [scale(diff(q_action, f"y{i}"), F(-1, 2)) for i in free_y]
    require(f == q_derived_f, "Full-action and edge-incidence residues differ")
    pi = [scale(diff(q_action, f"y{i}"), F(1, 38)) for i in EARLY]
    require(pi == [scale(flow[i], F(-1, 19)) for i in EARLY], "Early covector normalization differs")
    g = f + [add(value, scale(var(label), -1)) for value, label in zip(pi, pbar)]
    C = [[diff(polynomial, argument) for argument in Q_ARGUMENTS] for polynomial in g]
    direct_C = [direct_density_q[i] for i in free_w] + [direct_flow_q[i] for i in free_y]
    direct_C += [[scale(cell, F(-1, 19)) for cell in direct_flow_q[i]] for i in EARLY]
    require(C == direct_C, "Derivative and single-edge assembly differ")
    require(len(g) == len(u) == (32 if n == 25 else 34), "Mixed dimension differs")
    require(all(algebra.variables(cell) <= set(u + a + list(Q_ARGUMENTS)) for row in C for cell in row), "Undeclared polynomial variable")
    return {"N": n, "kernel": "archived_pairs", "terminal_site": terminal,
            "free_clock_sites": list(free_y), "free_weight_sites": list(free_w), "fixed_zero_weight_sites": list(ZERO),
            "variables": {"z": z, "l": ell, "u": u, "a": a, "q": list(Q_ARGUMENTS),
                          "e": early_y, "early_weights": early_w, "pbar": pbar},
            "row_labels": row_labels,
            "C": algebra.matrix_record(C, row_labels, list(Q_ARGUMENTS))}


def build(study):
    require(sha256((HERE / "SYMBOLISCHER_PLAN.md").read_bytes()).hexdigest() == PLAN_SHA, "Symbolic implementation plan differs")
    source_files = verify_source(study)
    raw = (study / RAW_RELATIVE).read_bytes()
    require(sha256(raw).hexdigest() == RAW_SHA, "Original raw snapshot differs")
    snapshot = json.loads(gzip.decompress(raw))
    require(tuple(snapshot["free_clock_sites_N23"]) == OLD_Y, "Original free-clock mask differs")
    require(tuple(snapshot["free_weight_sites_N23"]) == OLD_W, "Original free-weight mask differs")
    require(snapshot["density_constant"] == 19, "Original density constant differs")
    algebra = prior_algebra(study)
    families = {f"N{n}": family(snapshot, n, algebra) for n in (25, 26)}
    return {"schema": "six_argument_independent_symbolic_v0_1", "execution_status": "PASS",
            "calculation_stage": "SYMBOLIC_G_Q_ONLY_BEFORE_WITNESS_INTERVAL_EVALUATION",
            "source_publication_commit": "c8f708ff55effbe9d1cd186f2aaeb5bee4dc4970",
            "source_manifest_sha256": OLD_MANIFEST_SHA, "source_contract_sha256": CONTRACT_SHA,
            "source_snapshot_sha256": RAW_SHA, "prior_fraction_code_sha256": OLD_CODE_SHA,
            "symbolic_plan_sha256": PLAN_SHA, "source_files_verified": source_files,
            "reused_prior_functions": ["add", "scale", "multiply", "constant", "variable", "derivative", "variables", "matrix_record"],
            "main_results_read_or_imported": False,
            "canonical_polynomials": "Reduced rational strings; variable powers and monomials sorted lexicographically; zero=[]",
            "families": families, "families_sha256": sha256(encode(families)).hexdigest(),
            "generic_rank_calculation": "NOT_RUN_IN_THIS_STAGE", "stationary_interval_evaluation": "NOT_RUN",
            "new_roots": 0, "new_parameter_points": 0, "numeric_scale_choice": "NONE",
            "P3": "HOLD", "pilot_radii": "8 NOT_RUN", "P3_checkpoints": "60 NOT_RUN"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-study", type=Path, required=True)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        require(not (HERE / "ERSTVERSIEGELUNG.json").exists(), "Refusing to rewrite first-sealed scientific result")
    value = build(args.source_study.resolve())
    data = encode(value)
    output = HERE / "Symbolisches_Register.json"
    if args.write:
        output.write_bytes(data)
    else:
        require(output.read_bytes() == data, "Independent symbolic register differs")
    # Deliberately disclose no scientific coefficient or rank before the
    # separately sealed witness/interval protocol has been announced.
    print(json.dumps({"execution_status": "PASS", "register_sha256": sha256(data).hexdigest(),
                      "schema": value["schema"], "families_sha256": value["families_sha256"]}, sort_keys=True))


if __name__ == "__main__":
    main()
