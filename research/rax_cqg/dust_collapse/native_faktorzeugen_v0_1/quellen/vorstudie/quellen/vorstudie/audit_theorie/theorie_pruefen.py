#!/usr/bin/env python3
"""Separate exact theory audit of the fixed mixed boundary-map contract.

The current main implementation and its result are not imported. This checker
uses pinned original data, SymPy matrix algebra and direct polynomial
differentiation. Default/--check reproduces its own registers without writes.
--write is solely for assembly before final package sealing.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
from fractions import Fraction
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SOURCE = ROOT / "quellen/vorstudie"
PLAN_SHA = "de024efff0329c5004d3c137b461e217ac0ccdc54cec58f2e5f015f9ad2d3153"
INVENTORY_SHA = "c5431cfa90ecb73cc8bb81484860fc3b2d3f86fe74828aee8279cd6307def5c3"
CONTRACT_SHA = "cd7bc66c753e1034eed669180cbf9f03414bc8eb4182826d9d39b0ebd0af8881"
SNAPSHOT_SHA = "d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f"
SOURCE_COMMIT = "f330e163ec69ea144f2d42253ccb54fbdcf57520"
SNAPSHOT_REL = "quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/quellen/Stationaritaetsdaten.json.gz"
THEORY_REL = "quellen/vorstudie/audit_theorie/Theorieregister.json"
RESPONSE_REL = "quellen/vorstudie/audit_intervalle/Antwortregister.json"
EARLY = (0, 1, 2, 3)
LATE = (7, 8, 9, 10)
OLD_Y = (4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22)
OLD_W = (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21)
ZERO_W = (15, 17, 20, 22)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def equal(left, right=0, label="exact polynomial identity"):
    require(sp.expand(left - right) == 0, label)


def matrix_equal(left, right, label):
    require(left.shape == right.shape, label + ": shape")
    for x in left - right:
        equal(x, 0, label)


def matrix_zero(expression, shape, label):
    value = sp.block_collapse(expression)
    value = sp.simplify(sp.expand(value))
    require(value.shape == shape, label + ": shape")
    if isinstance(value, sp.BlockMatrix):
        require(all(sp.simplify(sp.expand(b)) == sp.ZeroMatrix(*b.shape)
                    for b in value.blocks), label)
    else:
        require(value == sp.ZeroMatrix(*shape), label)


def abstract_checks(n):
    """Noncommutative block proofs, with the two actual interior dimensions."""
    j = sp.MatrixSymbol("J", n, n)
    u = sp.MatrixSymbol("U", n, 4)
    v = sp.MatrixSymbol("V", 4, n)
    d = sp.MatrixSymbol("D", 4, 4)
    identity_n, identity_4 = sp.Identity(n), sp.Identity(4)
    zero_n4, zero_4n = sp.ZeroMatrix(n, 4), sp.ZeroMatrix(4, n)
    schur = d - v*j.I*u
    k = sp.BlockMatrix([[j, u], [v, d]])
    left = sp.BlockMatrix([[identity_n, zero_n4], [-v*j.I, identity_4]])
    right = sp.BlockMatrix([[identity_n, -j.I*u], [zero_4n, identity_4]])
    diagonal = sp.BlockMatrix([[j, zero_n4], [zero_4n, schur]])
    names = []

    def check(name, expr, shape):
        matrix_zero(expr, shape, name)
        names.append(name)

    check("two_sided_unitriangular_Schur_elimination",
          left*k*right-diagonal, (n+4, n+4))
    left_inv = sp.BlockMatrix([[identity_n, zero_n4], [v*j.I, identity_4]])
    right_inv = sp.BlockMatrix([[identity_n, j.I*u], [zero_4n, identity_4]])
    eye = sp.BlockDiagMatrix(identity_n, identity_4)
    check("left_eliminator_inverse", left*left_inv-eye, (n+4, n+4))
    check("right_eliminator_inverse", right*right_inv-eye, (n+4, n+4))

    # S is an independent invertible Schur block. D=S+V J^-1 U is exactly
    # the defining Schur relation, not an additional physical assumption.
    s = sp.MatrixSymbol("B", 4, 4)
    kd = sp.BlockMatrix([[j, u], [v, s+v*j.I*u]])
    inverse = sp.BlockMatrix([
        [j.I+j.I*u*s.I*v*j.I, -j.I*u*s.I],
        [-s.I*v*j.I, s.I],
    ])
    check("mixed_inverse_left", inverse*kd-eye, (n+4, n+4))
    check("mixed_inverse_right", kd*inverse-eye, (n+4, n+4))
    dp = sp.BlockMatrix([[-j.I*u*s.I], [s.I]])
    check("implicit_pbar_derivative",
          kd*dp-sp.BlockMatrix([[zero_n4], [identity_4]]), (n+4, 4))

    fe = sp.MatrixSymbol("F_e", n, 4)
    ree = sp.MatrixSymbol("R_II", 4, 4)
    pe = ree+v*j.I*fe
    de = sp.BlockMatrix([[-j.I*fe+j.I*u*s.I*ree], [-s.I*ree]])
    check("implicit_early_coordinate_derivative_at_fixed_pbar_c",
          kd*de+sp.BlockMatrix([[fe], [pe]]), (n+4, 4))

    hzz = sp.MatrixSymbol("H_zz", n, n)
    rowmap = sp.MatrixSymbol("L", n, n)
    hez = sp.MatrixSymbol("H_ez", 4, n)
    hzl = sp.MatrixSymbol("H_zl", n, 4)
    hze = sp.MatrixSymbol("H_ze", n, 4)
    hel = sp.MatrixSymbol("H_el", 4, 4)
    hee = sp.MatrixSymbol("H_ee", 4, 4)
    check("inverse_row_map_position", (rowmap*hzz).I*rowmap-hzz.I, (n, n))
    normalized_b = hel/38-(hez/38)*j.I*(rowmap*hzl)
    check("normalized_schur_block",
          normalized_b-(hel-hez*j.I*rowmap*hzl)/38, (4, 4))
    check("normalized_schur_equals_symmetric_Hessian_formula",
          normalized_b.xreplace({j: rowmap*hzz})-(hel-hez*hzz.I*hzl)/38,
          (4, 4))
    check("early_on_shell_response_formula",
          hee/38-(hez/38)*j.I*(rowmap*hze)
          -(hee-hez*j.I*rowmap*hze)/38, (4, 4))
    return {
        "interior_dimension": n,
        "mixed_dimension": n+4,
        "exact_noncommutative_identities": names,
        "identity_count": len(names),
        "Schur_definition": "B=D-V*inverse(J)*U",
        "unitriangular_determinants": "det(left)=det(right)=1 by triangular diagonal identity blocks",
        "determinant_inference": "left*K*right=diag(J,B) implies det(K)=det(J)*det(B)",
        "actual_blocks": {"U": "L*H_zl", "V": "H_ez/38", "D": "H_el/38"},
        "pbar_derivative": {"l": "inverse(B)", "z": "-inverse(J)*F_l*inverse(B)"},
        "e_derivative_at_fixed_pbar_c": {
            "l": "-inverse(B)*R_II",
            "z": "-inverse(J)*F_e+inverse(J)*F_l*inverse(B)*R_II",
            "R_II": "(H_ee-H_ez*inverse(J)*L*H_ze)/38",
        },
        "determinant_scope": "Logical consequence of exact block elimination; no expanded 32x32/34x34 determinant is computed.",
    }


def build():
    require(sp.__version__ == "1.14.0", "SymPy 1.14.0 required for deterministic symbolic register")
    require(hashlib.sha256((ROOT/"Pruefplan.md").read_bytes()).hexdigest() == PLAN_SHA, "plan pin")
    raw_inventory = (ROOT/"Quellen.json").read_bytes()
    require(hashlib.sha256(raw_inventory).hexdigest() == INVENTORY_SHA, "inventory pin")
    inventory = json.loads(raw_inventory)
    require(inventory["source_commit"] == SOURCE_COMMIT and inventory["source_file_count"] == 164,
            "source origin")
    sources = []

    def pinned(relative):
        raw = (SOURCE/relative).read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        require(digest == inventory["source_sha256"][relative], "source pin: " + relative)
        sources.append({"path": "quellen/vorstudie/"+relative,
                        "sha256": digest, "bytes": len(raw)})
        return raw

    require(hashlib.sha256(pinned("Anschlussvertrag.md")).hexdigest() == CONTRACT_SHA, "contract pin")
    snapshot_raw = pinned(SNAPSHOT_REL)
    require(hashlib.sha256(snapshot_raw).hexdigest() == SNAPSHOT_SHA, "raw snapshot pin")
    snapshot = json.loads(gzip.decompress(snapshot_raw))
    previous = json.loads(pinned(THEORY_REL))
    response = json.loads(pinned(RESPONSE_REL))
    norm = json.loads(pinned("Blocknormregister.json"))
    combined = json.loads(pinned("Integrationsregister.json"))
    require(tuple(snapshot["free_clock_sites_N23"]) == OLD_Y, "free clock mask")
    require(tuple(snapshot["free_weight_sites_N23"]) == OLD_W, "free weight mask")
    require(snapshot["density_constant"] == 19, "density constant")
    require(set(combined["combined_cases"]) == set(response["cases"]), "inherited case inventory")
    inherited = {}
    for name, entry in combined["combined_cases"].items():
        original = response["cases"][name]
        require(entry["rank"] == 4, "inherited rank premise")
        require(0 <= Fraction(original["original_q"]) < 1, "inherited inner regularity premise")
        if name in norm["cases"]:
            require(Fraction(norm["cases"][name]["r4"]) < 1, "inherited block norm premise")
            require(entry["certificate"] == "UNIFORM_RANK_FOUR_VIA_FIXED_BLOCK_NORM", "norm source")
        else:
            require(original["minor_status"] == "UNIFORM_RANK_FOUR", "inherited determinant premise")
            require(entry["certificate"] == "ORIGINAL_FIXED_LEIBNIZ_INTERVAL", "determinant source")
        inherited[name] = {"rank": 4, "inner_J": "INHERITED_REGULAR",
                           "response_B": "INHERITED_REGULAR", "source": entry["certificate"]}
    require(len(inherited) == 32 and len(norm["cases"]) == 8, "32=24+8 inherited premises")

    y = sp.symbols("y0:26")
    w = sp.symbols("w0:26")
    tau, terminal_w = sp.symbols("tau W")
    pbar = sp.symbols("pbar0:4")
    e = tuple(y[i] for i in EARLY)
    late = tuple(y[i] for i in LATE)
    c = tuple(w[i] for i in EARLY+LATE)+(tau, terminal_w)
    families = {}
    early_covectors = {}
    counts = {key: 0 for key in (
        "original_residual_polynomials", "residual_row_map_inverse_entries",
        "direct_early_late_zero_entries", "early_weight_formula_identities",
        "early_weight_non_early_derivative_zeros", "native_sign_and_factor_identities",
        "held_early_boundary_term_zero_variations", "released_early_boundary_term_identities",
        "additional_late_variation_identities", "abstract_matrix_identities")}

    for n in (25, 26):
        name = f"N{n}"
        order = set(map(tuple, snapshot["old_orders"][str(n)]))
        pairs = {(int(i), int(j)): sp.Rational(coeff)
                 for i, j, coeff in snapshot["old_coefficients"][str(n)]}
        require(all(i in EARLY for i, j in order if j in EARLY), "early set is an ideal")
        terminal = n-1
        births = tuple(range(23, terminal))
        free_y, free_w = OLD_Y+births, OLD_W+births
        clocks = list(y[:n]); clocks[terminal] = tau
        weights = [sp.Integer(0) if i in ZERO_W else w[i] for i in range(n)]
        weights[terminal] = terminal_w
        z = tuple(clocks[i] for i in free_y)+tuple(weights[i] for i in free_w)
        active = z+e+late+c
        require(len(set(active)) == len(active) == 2*n-4, "active variable partition")
        q = 19*sum(weights)+sum(coeff*weights[j]*(clocks[j]-clocks[i])**2
                                for (i, j), coeff in pairs.items())
        k, m, nz = len(free_y), len(free_w), len(z)
        require((k, m, nz) == ((16, 12, 28) if n == 25 else (17, 13, 30)), "actual dimensions")
        rowmap = sp.zeros(nz)
        inverse_rowmap = sp.zeros(nz)
        for i in range(m):
            rowmap[i, k+i] = 1
            inverse_rowmap[k+i, i] = 1
        for i in range(k):
            rowmap[m+i, i] = -sp.Rational(1, 2)
            inverse_rowmap[i, m+i] = -2
        matrix_equal(rowmap*inverse_rowmap, sp.eye(nz), "L inverse, left")
        matrix_equal(inverse_rowmap*rowmap, sp.eye(nz), "L inverse, right")
        counts["residual_row_map_inverse_entries"] += 2*nz*nz
        old = previous["families"][name]
        matrix_equal(rowmap, sp.Matrix(old["original_residual_map"]["L"]), "original L unchanged")
        gradients = sp.Matrix([sp.diff(q, variable) for variable in z])
        f = rowmap*gradients
        original_f = sp.Matrix([sp.sympify(value) for value in old["original_residual_map"]["residuals"]])
        matrix_equal(f, original_f, "actual original residual convention")
        counts["original_residual_polynomials"] += nz
        pi = sp.Matrix([sp.diff(q, variable)/38 for variable in e])
        matrix_equal(pi.jacobian(late), sp.zeros(4), "actual direct early/late block zero")
        counts["direct_early_late_zero_entries"] += 16
        # With Q=-38*S(s*y,w), the chosen mathematical boundary convention
        # is p=-dS_on, hence the raw early covariance has plus Q_e/38.
        for i, variable in enumerate(e):
            equal(-sp.diff(-q/38, variable), pi[i], "minus dS gives plus Q_e/38")
            counts["native_sign_and_factor_identities"] += 1
        pw = tuple(sp.expand(sp.diff(q, w[j])/38) for j in EARLY)
        direct_pw = tuple(sp.expand((19+sum(coeff*(y[j]-y[i])**2
                                                for (i, target), coeff in pairs.items() if target == j))/38)
                          for j in EARLY)
        for actual, direct in zip(pw, direct_pw):
            equal(actual, direct, "early weight derivative from its incoming original pairs")
            require(actual.free_symbols <= set(e), "early weight covector depends only on early clocks")
            counts["early_weight_formula_identities"] += 1
            for variable in active:
                if variable not in e:
                    equal(sp.diff(actual, variable), 0, "early weight dependence exclusion")
                    counts["early_weight_non_early_derivative_zeros"] += 1
        early_covectors[name] = pw

        modified = q-38*sum(p*clock for p, clock in zip(pbar, e))
        for variable in z+late:
            equal(sp.diff(modified, variable), sp.diff(q, variable), "held early term has no allowed variation")
            counts["held_early_boundary_term_zero_variations"] += 1
        for i, variable in enumerate(e):
            equal(sp.diff(modified, variable), 38*(pi[i]-pbar[i]), "free e changes the boundary contract")
            counts["released_early_boundary_term_identities"] += 1
        late_covectors = [sp.expand(sp.diff(q, variable)/38) for variable in late]
        for variable, pl in zip(late, late_covectors):
            equal(sp.diff(modified, variable), 38*pl, "free late action variation gives a new zero-covector condition")
            require(pl != 0, "late covector condition must not be described as an automatic identity")
            counts["additional_late_variation_identities"] += 1
        abstract = abstract_checks(nz)
        counts["abstract_matrix_identities"] += abstract["identity_count"]
        families[name] = {
            "N": n, "free_dimension": nz, "mixed_dimension": nz+4,
            "free_clock_sites": list(free_y), "free_weight_sites": list(free_w),
            "z": list(map(str, z)), "l": list(map(str, late)),
            "e": list(map(str, e)), "c": list(map(str, c)), "pbar": list(map(str, pbar)),
            "fixed_zero_weight_sites": list(ZERO_W),
            "fixed_zero_weight_clocks_remain_free": True,
            "independent_tau_y7_arguments": True,
            "L": [[str(v) for v in row] for row in rowmap.tolist()],
            "inverse_L": [[str(v) for v in row] for row in inverse_rowmap.tolist()],
            "early_weight_covectors": [str(v) for v in pw],
            "early_weight_formula": "p_wj=(19+sum_(i<j in original order) kappa_ij*(e_j-e_i)^2)/38",
            "late_covectors_are_not_zero_identities": [str(v) for v in late_covectors],
            "direct_H_el": "EXACT_ZERO_4_BY_4",
            "abstract_matrix_audit": abstract,
            "local_map": "(e,c,pbar) -> (z,l), only a local formal stationary chart",
        }

    for left, right in zip(early_covectors["N25"], early_covectors["N26"]):
        equal(left, right, "N25/N26 early weight covectors agree at common e")
    counts["cross_order_early_weight_identities"] = 4
    require(counts["original_residual_polynomials"] == 58, "58 original residuals")
    require(counts["early_weight_non_early_derivative_zeros"] == 344, "344 dependence zeros")
    require(counts["held_early_boundary_term_zero_variations"] == 66, "66 unchanged free variations")

    result = {
        "schema": "mixed_boundary_map_separate_theory_v0_1",
        "execution_status": "PASS",
        "source_commit": SOURCE_COMMIT,
        "plan_sha256": PLAN_SHA,
        "source_inventory_sha256": INVENTORY_SHA,
        "source_contract_sha256": CONTRACT_SHA,
        "sympy_version": sp.__version__,
        "families": families,
        "check_counts": counts,
        "inherited_regularity_premises": inherited,
        "inherited_premise_scope": "Pinned existing certificates read and consistency-checked, not new numerical regularity computations.",
        "data_balance": {"early_coordinates": 8, "early_clock_covectors": 4,
                         "late_weights_still_held": 4, "terminal_inputs_still_held": 2,
                         "total_chart_arguments": 18,
                         "early_weight_covectors": "Dependent polynomials in early clocks, not four independent additional arguments."},
        "variation_result": "The linear early boundary term is constant under fixed-e variations in z,l; freeing e or l changes the boundary task.",
        "new_roots": 0, "new_parameter_points": 0, "new_response_intervals": 0,
        "new_image_cuts": 0, "new_numeric_scales": 0,
        "no_parameter_domain_expansion": True,
        "common_image_overlap": "NOT_PROVED",
        "global_inverse": "NOT_PROVED",
        "P3": "HOLD", "pilot_radii": "8 NOT_RUN", "P3_checkpoints": "60 NOT_RUN",
        "physical_boundary_impulse": "NOT_DERIVED",
        "physical_material_transfer": "NOT_DERIVED", "retarded_dynamics": "NOT_DERIVED",
        "common_physical_initial_preparation": "NOT_PROVED",
        "independence_limit": "Separate internal symbolic implementation; shared pinned original sources and SymPy 1.14.0. No external replication or proof assistant.",
    }
    source_record = {
        "schema": "mixed_boundary_map_theory_sources_v0_1",
        "source_commit": SOURCE_COMMIT,
        "plan_sha256": PLAN_SHA, "source_inventory_sha256": INVENTORY_SHA,
        "original_source_files_read": sources,
        "new_scientific_implementation_imports": [],
        "new_scientific_results_used_as_basis": [],
    }
    return result, source_record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--write", action="store_true")
    modes.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        require(not (ROOT/"SHA256SUMS").exists(), "sealed study: --write is disabled")
    result, sources = build()
    outputs = {"Theorieregister.json": encoded(result), "Quellen.json": encoded(sources)}
    for name, data in outputs.items():
        if args.write:
            require(not (ROOT/"SHA256SUMS").exists(), "sealed study: --write is disabled")
            (HERE/name).write_bytes(data)
        else:
            require((HERE/name).read_bytes() == data, name+" not reproduced byte-for-byte")
    print(json.dumps({"status": "PASS", "role": "separate_exact_theory_audit",
                      "systems": 2, "matrix_identities": result["check_counts"]["abstract_matrix_identities"],
                      "early_weight_dependence_zeros": 344,
                      "inherited_regular_cases": 32,
                      "theory_sha256": hashlib.sha256(outputs["Theorieregister.json"]).hexdigest(),
                      "P3": "HOLD"}, sort_keys=True))


if __name__ == "__main__":
    main()
