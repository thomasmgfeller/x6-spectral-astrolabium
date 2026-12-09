"""Post-seal exact comparison of independent and primary symbolic results.

This program imports no primary scientific implementation. It compares full
canonical data, including reconstructed historical working-matrix hashes.
Default/--check reads only; --write is limited to an unsealed audit folder.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Active assertions are required.")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
MAIN_SEAL_SHA = "b6ff0e1f9f2069543602852ae7291102a2eb0f670563c70db0c4350864639663"
MAIN_REGISTER_SHA = "6cb60bd92b85f24e5f489f3f6665b2010592bf21f762155bd43b2dc9db6a8938"
INDEPENDENT_SEAL_SHA = "ca75312bf354ab9e3b0c5de49f91aabda887352e6fa0028da6a691c1fe9c8208"
SYMBOLIC_SEAL_SHA = "2a0f9538e03617af08c7723d96dec0b66e69da8318a84779257f4ed554b7c458"


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def read_checked(path, expected):
    raw = path.read_bytes()
    require(sha256(raw).hexdigest() == expected, "Hash mismatch: " + path.name)
    return json.loads(raw)


def verify_seal(root, filename, expected, required_files):
    seal = read_checked(root / filename, expected)
    require(set(seal["files"]) == set(required_files), "First seal file roles differ")
    for name, digest in seal["files"].items():
        require(not Path(name).is_absolute() and ".." not in Path(name).parts, "Unsafe seal path")
        require(sha256((root / name).read_bytes()).hexdigest() == digest, "Sealed bytes differ: " + name)
    return seal


def compare(main_root):
    primary_seal = verify_seal(main_root, "Erstversiegelung_Hauptrechnung.json", MAIN_SEAL_SHA,
                               ["Abhaengigkeitsregister.json", "Pruefplan.md", "Quellen.json", "abhaengigkeit_pruefen.py", "quellen_pruefen.py"])
    symbolic_seal = verify_seal(HERE, "ERSTVERSIEGELUNG.json", SYMBOLIC_SEAL_SHA,
                                ["SYMBOLISCHER_PLAN.md", "PLAN.sha256", "symbolisch_pruefen.py", "Symbolisches_Register.json"])
    rank_seal = verify_seal(HERE, "RANGVERSIEGELUNG.json", INDEPENDENT_SEAL_SHA,
                            ["ERSTVERSIEGELUNG.json", "SYMBOLISCHER_PLAN.md", "PLAN.sha256", "symbolisch_pruefen.py",
                             "Symbolisches_Register.json", "RANGSTART.json", "rang_pruefen.py", "Rangregister.json"])
    require(primary_seal["independent_result_read_before_seal"] is False, "Primary independence role differs")
    require(primary_seal["new_stationary_witness_interval_evaluations_at_seal"] == 0, "Primary seal follows intervals")
    require(symbolic_seal["new_main_results_read_or_imported"] is False and rank_seal["new_main_results_read_or_imported"] is False, "Independent seal roles differ")
    require(rank_seal["stationary_interval_evaluations_at_seal"] == 0, "Independent seal follows intervals")
    primary = read_checked(main_root / "Abhaengigkeitsregister.json", MAIN_REGISTER_SHA)
    symbolic = read_checked(HERE / "Symbolisches_Register.json", rank_seal["files"]["Symbolisches_Register.json"])
    ranks = read_checked(HERE / "Rangregister.json", rank_seal["files"]["Rangregister.json"])
    require(primary["execution_status"] == symbolic["execution_status"] == ranks["execution_status"] == "PASS", "Calculation status differs")
    require(set(primary["families"]) == set(symbolic["families"]) == set(ranks["families"]) == {"N25", "N26"}, "Family inventory differs")
    require(primary["plan_sha256"] == ranks["main_execution_plan_sha256"] == rank_seal["main_execution_plan_sha256"], "Plan binding differs")
    require(primary["source_integrity"]["source_manifest_sha256"] == symbolic["source_manifest_sha256"], "Source inventory differs")
    require(primary["source_integrity"]["source_contract_sha256"] == symbolic["source_contract_sha256"], "Source contract differs")
    require(primary["source_integrity"]["source_files"] == symbolic["source_files_verified"], "Source file count differs")
    require(primary["source_commit"] == symbolic["source_publication_commit"], "Source commit differs")
    families, common_families = {}, {}
    for key in ("N25", "N26"):
        source, rank, target = symbolic["families"][key], ranks["families"][key], primary["families"][key]
        common = {"C": source["C"], "N": source["N"], "early_packet": source["variables"]["a"],
                  "fixed_zero_weight_sites": source["fixed_zero_weight_sites"], "q": source["variables"]["q"],
                  "terminal_site": source["terminal_site"], "unknowns": source["variables"]["u"]}
        require(common == target, key + ": complete C/metadata mismatch")
        common_families[key] = common
        main_rank = primary["rank_witnesses"][key]
        require(rank["generic_rank"] == main_rank["generic_rank"] == main_rank["global_symbolic_rank_upper_bound"], "Rank mismatch")
        mappings = {"selected_row_indices": "original_pivot_row_indices", "selected_column_indices": "original_pivot_column_indices",
                    "selected_row_labels": "original_pivot_row_labels", "selected_column_labels": "original_pivot_column_labels",
                    "witness_polynomial": "witness_polynomial", "witness_polynomial_sha256": "witness_sha256",
                    "fraction_free_exact_divisions": "polynomial_divisions", "upper_bound_reason": "generic_upper_bound_reason",
                    "uneliminated_variable_denominators_in_witness": "uncancelled_variable_denominators_in_witness"}
        for main_name, own_name in mappings.items():
            require(main_rank[main_name] == rank[own_name], key + ": rank field differs: " + main_name)
        require(main_rank["direct_original_subdeterminant_check"] == main_rank["last_pivot_equals_direct_minor"] == "PASS", "Primary direct minor not checked")
        require(rank["witness_matches_final_bareiss_pivot"] is True and rank["all_rows_below_rank_identically_zero"] is True, "Independent determinant or remainder not checked")
        require(main_rank["stationary_rank_from_generic_rank_alone"] == "NOT_PROVED", "Generic/stationary role conflated")
        require(not rank["skipped_columns"] and len(rank["pivots"]) == len(main_rank["pivot_steps"]) == 6, "Unexpected pivot inventory")
        working = json.loads(json.dumps(source["C"]["entries"]))
        row_order = list(range(len(working)))
        require(sha256(encode(working)).hexdigest() == main_rank["input_matrix_sha256"], "Primary input matrix hash mismatch")
        matrix_hashes = []
        for position, (own, other) in enumerate(zip(rank["pivots"], main_rank["pivot_steps"])):
            pivot_fields = {"pivot_row_position": "working_row_index", "chosen_remaining_row_position": "working_candidate_row_index",
                            "column_index": "column_index", "column_label": "column_label", "original_row_index": "original_row_index",
                            "row_label": "original_row_label", "row_swap_positions": "swap_positions",
                            "pivot_polynomial": "pivot", "previous_symbolic_denominator": "previous_divisor"}
            require(set(other) == set(pivot_fields) | {"matrix_after_sha256"}, "Primary pivot fields differ")
            for main_name, own_name in pivot_fields.items():
                require(other[main_name] == own[own_name], key + ": pivot field differs: " + main_name)
            require(own["working_row_index"] == position and own["row_order_before_swap"] == row_order, "Historical row order differs")
            column, candidate = own["column_index"], own["working_candidate_row_index"]
            require(not any(working[i][column] for i in range(position, candidate)), "First-nonzero pivot rule violated")
            working[position], working[candidate] = working[candidate], working[position]
            row_order[position], row_order[candidate] = row_order[candidate], row_order[position]
            require(row_order == own["row_order_after_swap"] and working[position][column] == own["pivot"], "Pivot reconstruction differs")
            rest = own["remaining_matrix"]
            require(rest["shape"] == [len(working) - position - 1, 5 - column], "Historical remainder shape differs")
            require(rest["row_labels"] == [source["row_labels"][i] for i in row_order[position + 1:]], "Historical remainder row labels differ")
            require(rest["column_labels"] == source["variables"]["q"][column + 1:], "Historical remainder column labels differ")
            require(sha256(encode(rest)).hexdigest() == own["remaining_matrix_sha256"], "Independent remainder hash mismatch")
            for offset, row in enumerate(range(position + 1, len(working))):
                working[row][column] = []
                working[row][column + 1:] = rest["entries"][offset]
            whole = {"shape": source["C"]["shape"], "row_labels": [source["row_labels"][i] for i in row_order],
                     "column_labels": source["variables"]["q"], "entries": working}
            require(sha256(encode(whole)).hexdigest() == own["whole_working_matrix_sha256"], "Independent whole-matrix hash mismatch")
            common_hash = sha256(encode(working)).hexdigest()
            require(common_hash == other["matrix_after_sha256"], "Primary/independent historical matrix mismatch")
            matrix_hashes.append(common_hash)
        witness = rank["witness_polynomial"]
        require(sha256(encode(witness)).hexdigest() == rank["witness_sha256"], "Witness hash mismatch")
        degree = max(sum(exponent for _, exponent in term["powers"]) for term in witness)
        require(len(witness) == main_rank["witness_terms"] and degree == main_rank["witness_total_degree"], "Witness support/degree differs")
        minor = rank["minor"]["entries"]
        products = sum(all(minor[row][column] for row, column in enumerate(p)) for p in permutations(range(len(minor))))
        require(products == main_rank["direct_nonzero_leibniz_products"], "Leibniz product count differs")
        cells = [cell for row in source["C"]["entries"] for cell in row]
        counts = {"shape": source["C"]["shape"], "polynomial_cells": len(cells), "nonzero_cells": sum(bool(cell) for cell in cells),
                  "rational_coefficient_terms": sum(len(cell) for cell in cells), "generic_rank": rank["generic_rank"],
                  "witness_degree": degree, "witness_terms": len(witness)}
        require(counts == primary["summaries"][key], "Primary C/witness summary differs")
        families[key] = {"status": "PASS", **counts, "C_full_record_exact": True, "argument_roles_exact": True,
                         "pivots_compared": len(rank["pivots"]), "pivot_and_previous_divisor_terms_exact": True,
                         "original_indices_labels_and_swaps_exact": True, "historical_matrix_hashes_exact": matrix_hashes,
                         "witness_exact": True, "witness_sha256": rank["witness_sha256"], "rank_and_upper_bound_exact": True,
                         "direct_nonzero_leibniz_products": products}
    require(sha256(encode(common_families)).hexdigest() == primary["families_sha256"], "Full family hash mismatch")
    require(sum(f["polynomial_cells"] for f in families.values()) == primary["direct_derivative_comparisons"], "C comparison count differs")
    return {"schema": "six_argument_independent_postseal_comparison_v0_1", "execution_status": "PASS",
            "primary_first_seal_sha256": MAIN_SEAL_SHA, "primary_register_sha256": MAIN_REGISTER_SHA,
            "independent_symbolic_first_seal_sha256": SYMBOLIC_SEAL_SHA, "independent_rank_first_seal_sha256": INDEPENDENT_SEAL_SHA,
            "independent_rank_register_sha256": rank_seal["files"]["Rangregister.json"],
            "independent_symbolic_register_sha256": rank_seal["files"]["Symbolisches_Register.json"],
            "common_full_families_sha256": primary["families_sha256"], "families": families,
            "matrix_hash_serializations": "Primary hashes entries only; independent whole matrices include labels. Both encodings are explicitly reconstructed and checked.",
            "primary_implementation_imported": False, "comparison_follows_both_first_seals": True,
            "stationary_interval_data_read_or_evaluated": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--main-root", type=Path, required=True)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        require(not (HERE / "VERGLEICHSVERSIEGELUNG.json").exists() and not (HERE.parent / "SHA256SUMS").exists(), "Refusing to rewrite a sealed comparison")
    value = compare(args.main_root.resolve())
    data = encode(value)
    output = HERE / "Vergleichsregister.json"
    if args.write:
        output.write_bytes(data)
    else:
        require(output.read_bytes() == data, "Comparison register differs")
    print(json.dumps({"execution_status": "PASS", "register_sha256": sha256(data).hexdigest(),
                      "C_cells": sum(v["polynomial_cells"] for v in value["families"].values()),
                      "common_full_families_sha256": value["common_full_families_sha256"]}, sort_keys=True))


if __name__ == "__main__":
    main()
