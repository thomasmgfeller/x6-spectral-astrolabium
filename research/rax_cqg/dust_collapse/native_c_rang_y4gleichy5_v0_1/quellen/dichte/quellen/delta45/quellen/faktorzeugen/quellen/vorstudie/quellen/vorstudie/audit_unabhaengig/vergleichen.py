"""Exact post-generation comparison of two independently sealed derivations.

The numerical/symbolic derivations do not import this comparator. It reads the
two finished registers, validates both first seals and compares complete
canonical family records without floating-point or expression parsing.
"""
from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Active assertions are required; Python -O is unsupported.")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MAIN_SHA = "56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881"
INDEPENDENT_SHA = "f2d1afb1043b7c957f56b4751ec7341e0abb39e07e319efb91af7033f6e3ef77"
INDEPENDENT_SEAL_SHA = "dd8f46abc4f0c188ae93e0a0617d02cecfe3c86210f986401087a9d7585933ef"
SOURCE_SHA = "d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f"
FAMILY_KEYS = {"N", "kernel", "terminal_site", "free_clock_sites", "free_weight_sites",
               "fixed_zero_weight_sites", "variables", "row_labels", "polynomials"}
MATRIX_KEYS = {"Q", "F", "p_I", "p_early_weights", "G", "L", "J", "F_l", "H_ez", "H_el", "H_ee", "G_u", "G_e", "G_c", "G_pbar"}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def encode(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2) + "\n").encode()


def formatted_hash(value):
    return sha256(encode(value)).hexdigest()


def verify_seal(seal, root, field):
    files = seal[field]
    require(bool(files) and isinstance(files, dict), "Seal has no file inventory")
    for name, expected in files.items():
        path = Path(name)
        require(not path.is_absolute() and ".." not in path.parts, "Unsafe seal path")
        require(sha256((root / path).read_bytes()).hexdigest() == expected, "First-sealed file differs: " + name)
    return len(files)


def canonical_cell(cell):
    require(isinstance(cell, list), "Polynomial must be a term list")
    monomials = []
    for term in cell:
        require(set(term) == {"coefficient", "powers"}, "Term fields differ")
        coefficient = term["coefficient"]
        require(isinstance(coefficient, str) and str(Fraction(coefficient)) == coefficient and Fraction(coefficient) != 0,
                "Noncanonical or zero rational coefficient")
        powers = term["powers"]
        require(isinstance(powers, list), "Power inventory is not a list")
        require(all(isinstance(item, list) and len(item) == 2 and isinstance(item[0], str) and item[0]
                    and type(item[1]) is int and item[1] > 0 for item in powers), "Invalid power entry")
        require(powers == sorted(powers) and len({item[0] for item in powers}) == len(powers), "Unordered/duplicate variable powers")
        monomials.append(tuple(tuple(item) for item in powers))
    require(monomials == sorted(monomials) and len(set(monomials)) == len(monomials), "Unordered/duplicate monomials")


def compare_families(main_families, independent_families):
    require(set(main_families) == set(independent_families) == {"N25", "N26"}, "Order set differs")
    total = Counter()
    per_order = {}
    for name in ("N25", "N26"):
        a, b = main_families[name], independent_families[name]
        require(set(a) == set(b) == FAMILY_KEYS, "Family fields differ")
        for key in FAMILY_KEYS - {"polynomials"}:
            require(a[key] == b[key], name + ": data/label mismatch " + key)
        require(set(a["polynomials"]) == set(b["polynomials"]) == MATRIX_KEYS, "Matrix inventory differs")
        counts = Counter()
        matrix_counts = {}
        for key in sorted(MATRIX_KEYS):
            ma, mb = a["polynomials"][key], b["polynomials"][key]
            required = {"shape", "row_labels", "column_labels", "entries"}
            require(set(ma) == set(mb) == required, "Matrix fields differ")
            require(ma["shape"] == mb["shape"] and ma["row_labels"] == mb["row_labels"]
                    and ma["column_labels"] == mb["column_labels"], name + ": matrix role mismatch " + key)
            rows, columns = ma["shape"]
            require(len(ma["row_labels"]) == rows and len(ma["column_labels"]) == columns, "Label dimensions differ")
            require(len(ma["entries"]) == len(mb["entries"]) == rows, "Entry row count differs")
            terms = 0
            for i, (row_a, row_b) in enumerate(zip(ma["entries"], mb["entries"])):
                require(len(row_a) == len(row_b) == columns, "Entry column count differs")
                for j, (cell_a, cell_b) in enumerate(zip(row_a, row_b)):
                    canonical_cell(cell_a); canonical_cell(cell_b)
                    require(cell_a == cell_b, f"{name}: polynomial mismatch {key}[{i},{j}]")
                    terms += len(cell_a)
                    counts["polynomial_cells"] += 1
                    counts["rational_coefficient_terms"] += len(cell_a)
                    counts["nonzero_polynomial_cells"] += bool(cell_a)
            counts["matrix_records"] += 1
            matrix_counts[key] = {"shape": [rows, columns], "polynomial_cells": rows * columns,
                                  "rational_coefficient_terms": terms, "status": "EXACT_MATCH"}
        require(a == b, name + ": complete family differs")
        total.update(counts)
        per_order[name] = {"status": "EXACT_MATCH", "counts": dict(sorted(counts.items())),
                           "family_sha256": formatted_hash(a), "matrices": matrix_counts}
    require(total["polynomial_cells"] == 7406, "Unexpected total polynomial-cell count")
    return per_order, dict(sorted(total.items()))


def mutation_controls(main_families, independent_families):
    def reject(mutant):
        try:
            compare_families(mutant, independent_families)
        except (AssertionError, KeyError):
            return
        raise AssertionError("Synthetic comparison mutation was not rejected")
    c = deepcopy(main_families); del c["N25"]["polynomials"]["H_el"]; reject(c)
    c = deepcopy(main_families); labels = c["N25"]["polynomials"]["G_u"]["row_labels"]; labels[0], labels[1] = labels[1], labels[0]; reject(c)
    c = deepcopy(main_families); c["N25"]["polynomials"]["G"]["entries"][0][0][0]["coefficient"] = "20"; reject(c)
    c = deepcopy(main_families); c["N26"]["variables"]["c"][-2] = "y7"; reject(c)
    c = deepcopy(main_families); c["N25"]["fixed_zero_weight_sites"].remove(15); reject(c)
    return {"missing_Hel_block": "REJECTED", "changed_residual_row_order": "REJECTED",
            "changed_exact_polynomial_coefficient": "REJECTED", "identified_terminal_and_late_clock": "REJECTED",
            "changed_null_weight_stratum": "REJECTED"}


def build():
    main_path = ROOT / "Gemischte_Karte_Register.json"
    independent_path = HERE / "Unabhaengiges_Register.json"
    main_raw, independent_raw = main_path.read_bytes(), independent_path.read_bytes()
    require(sha256(main_raw).hexdigest() == MAIN_SHA, "First-sealed main register differs")
    require(sha256(independent_raw).hexdigest() == INDEPENDENT_SHA, "First-sealed independent register differs")
    main, independent = json.loads(main_raw), json.loads(independent_raw)
    main_seal_path = ROOT / "Erstversiegelung_Hauptrechnung.json"
    independent_seal_path = HERE / "ERSTVERSIEGELUNG.json"
    main_seal_raw, independent_seal_raw = main_seal_path.read_bytes(), independent_seal_path.read_bytes()
    require(sha256(independent_seal_raw).hexdigest() == INDEPENDENT_SEAL_SHA, "Independent first-seal record differs")
    main_seal, independent_seal = json.loads(main_seal_raw), json.loads(independent_seal_raw)
    require(main_seal["phase"] == "BEFORE_COMPARISON_WITH_INDEPENDENT_RESULTS", "Primary first-seal phase differs")
    require(independent_seal["stage"] == "INDEPENDENT_CALCULATION_COMPLETED_BEFORE_MAIN_OUTPUT_READ"
            and independent_seal["main_result_read_before_seal"] is False, "Independent first-seal phase differs")
    main_files = verify_seal(main_seal, ROOT, "files")
    independent_files = verify_seal(independent_seal, HERE, "files_sha256")
    require(main["execution_status"] == independent["execution_status"] == "PASS", "Derivation not passed")
    require(main["source_snapshot_sha256"] == independent["source_sha256"] == SOURCE_SHA, "Scientific source pin differs")
    require(main["plan_sha256"] == independent["plan_sha256"], "Plan pins differ")
    require(main["six_old_kernel_modifications_pure_then_archived"] == independent["unchanged_archived_kernel_modifications"], "Kernel modification inventories differ")
    families, counts = compare_families(main["families"], independent["families"])
    families_hash = formatted_hash(main["families"])
    require(main["families_sha256"] == families_hash, "Main families hash differs")
    return {"schema": "mixed_boundary_map_independent_exact_comparison_v0_1", "execution_status": "PASS",
            "comparison_phase": "AFTER_BOTH_FIRST_SEALS", "comparison_uses_floating_point": False,
            "source_snapshot_sha256": SOURCE_SHA, "plan_sha256": main["plan_sha256"],
            "input_sha256": {"main_register": MAIN_SHA, "independent_register": INDEPENDENT_SHA,
                             "main_first_seal": sha256(main_seal_raw).hexdigest(), "independent_first_seal": INDEPENDENT_SEAL_SHA},
            "first_sealed_files_verified": {"main": main_files, "independent": independent_files},
            "families_sha256": families_hash,
            "family_hash_convention": "SHA256 of sorted-key UTF-8 JSON with ensure_ascii=False, indent=2 and one trailing LF",
            "families": families, "counts": counts,
            "scientific_comparison_counts": {"mixed_equations": 66, "mixed_unknown_Jacobian_entries": 2180,
                                              "mixed_input_Jacobian_entries": 1188, "early_weight_covectors": 8},
            "synthetic_mutation_controls": mutation_controls(main["families"], independent["families"]),
            "independence_limit": "Separate internal implementations; same pinned raw scientific sources and agreed canonical interface; no external replication"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        require(not (ROOT / "SHA256SUMS").exists(), "Refusing to write sealed study")
    value = build()
    encoded = encode(value)
    path = HERE / "Vergleichsregister.json"
    if args.write:
        path.write_bytes(encoded)
    else:
        require(path.read_bytes() == encoded, "Comparison register differs")
    print(json.dumps({"execution_status": "PASS", "mode": "WRITE" if args.write else "READ_ONLY_CHECK",
                      "comparison_sha256": sha256(encoded).hexdigest(), "families_sha256": value["families_sha256"],
                      **value["counts"]}, sort_keys=True))


if __name__ == "__main__":
    main()
