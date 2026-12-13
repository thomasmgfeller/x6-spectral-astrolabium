#!/usr/bin/env python3
"""Separate source-based derivative and theory check for six late arguments.

This program neither selects a rank witness nor evaluates a state interval.
It reads the pinned PREVIOUS mixed-map register, independently differentiates
G at fixed u,a, and checks the implicit matrix identities. No new main or
parallel implementation is imported. Default/--check is read-only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
PLAN_SHA = "3632297809c18425298e7b62fe323fc9e0053bd792a67db58ae183cdb12c59ac"
INVENTORY_SHA = "e4cb6f8f1a069c8ed294375194c954efb66e20bf84ccc06a465d00cd6547703f"
PREVIOUS_SHA = "56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881"
CONTRACT_SHA = "31ee4add196cbae9c900788141a6f5e674711fd00b984fc106ae8a59943bf08f"
SOURCE_COMMIT = "c8f708ff55effbe9d1cd186f2aaeb5bee4dc4970"
Q_ARGUMENTS = ["w7", "w8", "w9", "w10", "tau", "W"]


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def encoded(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2)+"\n").encode()


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def polynomial(terms):
    result = sp.Integer(0)
    for term in terms:
        monomial = sp.Rational(term["coefficient"])
        for variable, exponent in term["powers"]:
            require(isinstance(exponent, int) and exponent >= 0, "non-polynomial source exponent")
            monomial *= sp.Symbol(variable)**exponent
        result += monomial
    return sp.expand(result)


def matrix(record):
    rows, columns = record["shape"]
    require(len(record["entries"]) == rows, "source row count")
    require(all(len(row) == columns for row in record["entries"]), "source column count")
    return sp.Matrix(rows, columns,
                     lambda i, j: polynomial(record["entries"][i][j]))


def exact_matrix(left, right, label):
    require(left.shape == right.shape, label+": shape")
    for value in left-right:
        require(sp.expand(value) == 0, label)


def abstract_identities(n):
    m = sp.MatrixSymbol("M", n, n)
    c = sp.MatrixSymbol("C", n, 6)
    h = sp.MatrixSymbol("h", 6, 1)
    derivative = -m.I*c
    equations = {
        "implicit_differentiation": (m*derivative+c, (n, 6)),
        "kernel_transport": (derivative*h+m.I*(c*h), (n, 1)),
        "kernel_recovery": (c*h+m*(derivative*h), (n, 1)),
    }
    for name, (expression, shape) in equations.items():
        value = sp.simplify(sp.expand(expression))
        require(value == sp.ZeroMatrix(*shape), name)
    return {
        "dimension": n,
        "checked_identities": list(equations),
        "hypothesis": "M is invertible at the inherited stationary point",
        "derivative": "D_q u=-inverse(M)*C, with a fixed",
        "kernel_equivalence": "C*h=0 iff (D_q u)*h=0",
        "rank_inference": "Equal kernels in R^6 imply equal ranks by rank-nullity",
    }


def build(root):
    require(sp.__version__ == "1.14.0", "SymPy 1.14.0 required")
    plan_raw = (root/"Pruefplan.md").read_bytes()
    inventory_raw = (root/"Quellen.json").read_bytes()
    require(digest(plan_raw) == PLAN_SHA, "frozen plan")
    require(digest(inventory_raw) == INVENTORY_SHA, "source inventory")
    inventory = json.loads(inventory_raw)
    require(inventory["source_commit"] == SOURCE_COMMIT and inventory["source_files"] == 197,
            "source provenance")
    source = root/"quellen/vorstudie"
    prior_raw = (source/"Gemischte_Karte_Register.json").read_bytes()
    contract_raw = (source/"Anschlussvertrag.md").read_bytes()
    require(digest(prior_raw) == PREVIOUS_SHA, "previous scientific register pin")
    require(digest(contract_raw) == CONTRACT_SHA, "published contract pin")
    prior = json.loads(prior_raw)
    q = tuple(sp.Symbol(name) for name in Q_ARGUMENTS)
    families = {}
    compared = 0
    for n in (25, 26):
        name = f"N{n}"
        old = prior["families"][name]
        roles = old["variables"]
        require(roles["c"][-6:] == Q_ARGUMENTS, "fixed final-six extraction")
        a = roles["e"]+roles["c"][:4]+roles["pbar"]
        require(len(a) == 12 and len(set(a)) == 12, "early packet has twelve distinct slots")
        unknowns = roles["unknowns"]
        require(len(unknowns) == n*2-18, "mixed unknown dimension")
        require(set(a).isdisjoint(unknowns) and set(Q_ARGUMENTS).isdisjoint(unknowns),
                "partial derivative keeps independent argument slots")
        require(set(a).isdisjoint(Q_ARGUMENTS), "late and early slots differ")
        g = matrix(old["polynomials"]["G"])
        stored_gc = matrix(old["polynomials"]["G_c"])
        require(g.shape == (len(unknowns), 1), "G is complete")
        direct = g.jacobian(q)
        selected = stored_gc[:, 4:10]
        exact_matrix(direct, selected, "direct partial derivative against original G_c")
        require(all(not ({str(symbol) for symbol in entry.free_symbols} & set(roles["pbar"]))
                    for entry in direct), "C is independent of pbar")
        compared += direct.rows*direct.cols
        families[name] = {
            "N": n, "unknowns": unknowns, "early_packet_a": a,
            "late_arguments_q": Q_ARGUMENTS, "shape_C": list(direct.shape),
            "row_labels": old["polynomials"]["G"]["row_labels"],
            "column_labels": Q_ARGUMENTS,
            "C_polynomial_expressions": [[str(sp.expand(value)) for value in row]
                                          for row in direct.tolist()],
            "source_column_indices_zero_based": list(range(4, 10)),
            "partial_derivative_comparisons": direct.rows*direct.cols,
            "stationary_substitution_before_derivative": False,
            "pbar_independence": "EXACT",
            "abstract_matrix_audit": abstract_identities(len(unknowns)),
        }
    require(compared == 396, "396 original derivative entries")
    result = {
        "schema": "six_argument_separate_theory_check_v0_1",
        "execution_status": "PASS",
        "source_commit": SOURCE_COMMIT,
        "plan_sha256": PLAN_SHA,
        "source_inventory_sha256": INVENTORY_SHA,
        "previous_mixed_register_sha256": PREVIOUS_SHA,
        "source_contract_sha256": CONTRACT_SHA,
        "families": families,
        "direct_derivative_comparisons": compared,
        "abstract_matrix_identities": 6,
        "scientific_rank_selections_by_this_checker": 0,
        "state_interval_evaluations_by_this_checker": 0,
        "numerical_matrix_inversions": 0,
        "new_root_searches": 0, "new_parameter_points": 0,
        "generic_rank_scope": "Rank over the rational function field gives a global polynomial upper bound only; no stationary lower bound without a nonzero witness at the relevant solutions.",
        "stationary_rank_rule": "A null-free frozen r-minor on an unchanged solution box, plus the global upper bound r and inherited M regularity, certifies rank(D_q u)=r at each stationary solution in that box.",
        "open_rule": "A zero-containing witness interval is OPEN and does not certify rank drop.",
        "full_column_rank_consequence": "If r=6 is certified, q->u is locally an immersion and locally injective in a sufficiently small formal neighborhood; no quantitative radius or physical phase-space claim.",
        "constant_rank_consequence": "If the certified lower rank attains the global upper rank r<6, continuity gives locally constant rank and formal local level fibers of dimension 6-r; no named original input can be discarded without further analysis.",
        "symbolic_denominator_rule": "Eliminated Bareiss helper denominators need only be nonzero polynomials; no local denominator gate is needed for a directly verified polynomial witness. A genuinely retained variable denominator would need separate local certification.",
        "P3": "HOLD", "pilot_radii": "8 NOT_RUN", "P3_checkpoints": "60 NOT_RUN",
        "physical_boundary_impulse": "NOT_DERIVED",
        "physical_material_transfer": "NOT_DERIVED", "retarded_dynamics": "NOT_DERIVED",
        "common_physical_initial_preparation": "NOT_PROVED", "common_image_overlap": "NOT_PROVED",
        "scope": "Fixed-stratum stationary archived_pairs model; formal local derivatives and rank logic only.",
        "independence_limit": "Separate internal source-based theory checker, shared previous exact polynomial source and SymPy 1.14.0; no new main results used as the computational basis.",
    }
    sources = {"schema": "six_argument_theory_sources_v0_1",
               "source_commit": SOURCE_COMMIT,
               "source_files": [
                   {"path": "Pruefplan.md", "sha256": PLAN_SHA},
                   {"path": "Quellen.json", "sha256": INVENTORY_SHA},
                   {"path": "quellen/vorstudie/Gemischte_Karte_Register.json", "sha256": PREVIOUS_SHA},
                   {"path": "quellen/vorstudie/Anschlussvertrag.md", "sha256": CONTRACT_SHA}],
               "new_scientific_implementation_imports": [], "new_main_result_inputs": []}
    return result, sources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study-root", type=Path, default=HERE.parent)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--write", action="store_true")
    modes.add_argument("--check", action="store_true")
    args = parser.parse_args()
    root = args.study_root.resolve()
    if args.write:
        require(not (root/"SHA256SUMS").exists(), "sealed study: --write is disabled")
    result, sources = build(root)
    outputs = {"Theorieregister.json": encoded(result), "Quellen.json": encoded(sources)}
    for name, data in outputs.items():
        if args.write:
            require(not (root/"SHA256SUMS").exists(), "sealed study: --write is disabled")
            (HERE/name).write_bytes(data)
        else:
            require((HERE/name).read_bytes() == data, name+" not reproduced exactly")
    print(json.dumps({"status": "PASS", "role": "separate_six_argument_theory_check",
                      "direct_derivative_comparisons": 396, "abstract_matrix_identities": 6,
                      "rank_runs": 0, "interval_evaluations": 0,
                      "theory_sha256": digest(outputs["Theorieregister.json"])}, sort_keys=True))


if __name__ == "__main__":
    main()
