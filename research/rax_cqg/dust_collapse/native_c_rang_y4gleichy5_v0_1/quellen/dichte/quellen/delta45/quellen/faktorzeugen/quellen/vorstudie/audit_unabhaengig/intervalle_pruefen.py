"""Independent exact interval evaluation of the previously fixed witnesses.

The witness comes exclusively from this audit's sealed Fraction/Bareiss run.
Each argument box is reconstructed from the original final_state and checked
against the separately sealed input mapping. No primary interval result or
primary scientific implementation is read or imported.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Active assertions are required.")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
WITNESS_INPUT_SEAL_SHA = "7f3bbb666268460d26f96f420d43003d970d4c4c4e85486712439b534e6f497d"
INPUT_REGISTER_SHA = "7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5"
OWN_RANK_SEAL_SHA = "ca75312bf354ab9e3b0c5de49f91aabda887352e6fa0028da6a691c1fe9c8208"
SOURCE_STATE_SHA = "98ef196904243e75241da02bb99cae7059c6f8e7be7858b8b96fe8b2e7b02b5e"
SOURCE_RESPONSE_SHA = "ded9abfab3e895056fa1b426dabdad7359c6948d59dd148a50570fc89cbcb0f8"
SOURCE_STATE_PATH = "quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/audit_intervalle/Intervallregister.json"
SOURCE_RESPONSE_PATH = "quellen/vorstudie/quellen/vorstudie/audit_intervalle/Antwortregister.json"
CASES = [f"N{n}_{side}_{power}" for n in (25, 26) for side in ("heavy", "light") for power in range(20, 28)]
ZERO = (15, 17, 20, 22)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def compact(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def load(path, expected):
    raw = path.read_bytes()
    require(sha256(raw).hexdigest() == expected, "Pinned bytes differ: " + path.name)
    return json.loads(raw)


def pair(strings):
    require(isinstance(strings, list) and len(strings) == 2 and all(isinstance(x, str) for x in strings), "Expected two original endpoint strings")
    values = tuple(F(x) for x in strings)
    require([str(x) for x in values] == strings and values[0] <= values[1], "Invalid or noncanonical endpoint pair")
    return values


def strings(interval):
    return [str(interval[0]), str(interval[1])]


def plus(left, right):
    return (left[0] + right[0], left[1] + right[1])


def times(left, right):
    products = [x * y for x in left for y in right]
    return (min(products), max(products))


def power(interval, exponent):
    require(isinstance(exponent, int) and not isinstance(exponent, bool) and exponent >= 0, "Invalid exact interval exponent")
    low, high = interval
    if exponent == 0:
        return (F(1), F(1))
    if exponent % 2:
        return (low ** exponent, high ** exponent)
    values = (low ** exponent, high ** exponent)
    return (F(0) if low <= 0 <= high else min(values), max(values))


def evaluate(witness, arguments):
    canonical = sorted(witness, key=lambda term: tuple(tuple(p) for p in term["powers"]))
    require(witness == canonical, "Witness terms are not in the fixed lexicographic order")
    result, term_bounds, partial_sums = (F(0), F(0)), [], []
    for term in witness:
        coefficient = F(term["coefficient"])
        require(str(coefficient) == term["coefficient"] and coefficient, "Noncanonical witness coefficient")
        require(term["powers"] == sorted(term["powers"]) and len(dict(term["powers"])) == len(term["powers"]), "Noncanonical witness powers")
        bound = (coefficient, coefficient)
        for name, exponent in term["powers"]:
            require(name in arguments and not name.startswith("pbar"), "Witness has an unsupported argument")
            bound = times(bound, power(arguments[name], exponent))
        term_bounds.append(strings(bound))
        result = plus(result, bound)
        partial_sums.append(strings(result))
    return result, term_bounds, partial_sums


def verify_file_seal(root, name, expected):
    seal = load(root / name, expected)
    require(isinstance(seal.get("files"), dict) and bool(seal["files"]), "Missing seal file inventory")
    for relative, digest in seal["files"].items():
        require(not Path(relative).is_absolute() and ".." not in Path(relative).parts, "Unsafe seal path")
        require(sha256((root / relative).read_bytes()).hexdigest() == digest, "Sealed file differs: " + relative)
    return seal


def build(main_root, source_study):
    joint = verify_file_seal(main_root, "Zeugenversiegelung.json", WITNESS_INPUT_SEAL_SHA)
    require(joint["new_stationary_witness_interval_evaluations_at_seal"] == 0, "Joint seal follows interval evaluation")
    require(joint["full_C_and_witness_comparison_before_intervals"] == "PASS", "Witness agreement missing")
    own_seal = verify_file_seal(HERE, "RANGVERSIEGELUNG.json", OWN_RANK_SEAL_SHA)
    require(own_seal["new_main_results_read_or_imported"] is False and own_seal["stationary_interval_evaluations_at_seal"] == 0, "Independent rank seal role differs")
    own_rank = load(HERE / "Rangregister.json", own_seal["files"]["Rangregister.json"])
    symbolic = load(HERE / "Symbolisches_Register.json", own_seal["files"]["Symbolisches_Register.json"])
    import symbolisch_pruefen as symbolic_code
    require(symbolic_code.verify_source(source_study) == symbolic["source_files_verified"], "Source membership differs")
    declared_inputs = load(main_root / "Eingabenregister.json", INPUT_REGISTER_SHA)
    state_register = load(source_study / SOURCE_STATE_PATH, SOURCE_STATE_SHA)
    response_register = load(source_study / SOURCE_RESPONSE_PATH, SOURCE_RESPONSE_SHA)
    require(declared_inputs["case_order"] == CASES, "Prescribed case order differs")
    require(set(state_register["cases"]) == set(response_register["cases"]) == set(declared_inputs["cases"]) == set(CASES), "32-case inventory differs")
    family_data = {}
    for family in ("N25", "N26"):
        source, rank = symbolic["families"][family], own_rank["families"][family]
        require(rank["status"] == "PASS" and rank["generic_rank"] == 6, "Sealed rank-six witness unavailable")
        selected = joint["witnesses"][family]
        require(selected == {"columns": rank["original_pivot_column_indices"], "rows": rank["original_pivot_row_indices"],
                             "generic_rank": rank["generic_rank"], "polynomial_sha256": rank["witness_sha256"]}, "Joint/independent witness selection differs")
        witness = rank["witness_polynomial"]
        require(sha256(encode(witness)).hexdigest() == rank["witness_sha256"], "Witness polynomial hash differs")
        n, terminal = source["N"], source["terminal_site"]
        mapping = {("tau" if site == terminal else f"y{site}"): ["y", site] for site in range(n)}
        mapping.update({("W" if site == terminal else f"w{site}"): ["w", site] for site in range(n) if site not in ZERO})
        active = set(source["variables"]["u"] + source["variables"]["a"] + source["variables"]["q"]) - set(source["variables"]["pbar"])
        require(set(mapping) == active and mapping["tau"] != mapping["y7"], "Active source-slot mapping differs")
        declaration = declared_inputs["family_variable_maps"][family]
        require(declaration["active_variable_to_source_slot"] == mapping, "Declared active mapping differs")
        require(declaration["q_order"] == source["variables"]["q"] and declaration["u_order"] == source["variables"]["u"], "Held/free argument order differs")
        require(declaration["z_order"] == source["variables"]["z"] and declaration["l_order"] == source["variables"]["l"], "z/l order differs")
        require(declaration["e_order"] == source["variables"]["e"] and declaration["terminal_site"] == terminal, "Early/terminal roles differ")
        require(declaration["q_state_slots"] == [mapping[name] for name in source["variables"]["q"]], "q source slots differ")
        require(not any(name.startswith("pbar") for term in witness for name, _ in term["powers"]), "Witness depends on pbar")
        family_data[family] = {"N": n, "terminal_site": terminal, "variable_to_source_slot": mapping,
                               "witness": witness, "witness_sha256": rank["witness_sha256"],
                               "original_rows": rank["original_pivot_row_indices"], "original_columns": rank["original_pivot_column_indices"],
                               "generic_upper_rank_bound": 6}
    cases, counts = {}, Counter()
    for name in CASES:
        family, side, power_text = name.split("_")
        n, exponent = int(family[1:]), int(power_text)
        original = state_register["cases"][name]
        state = original["final_state"]
        declared = declared_inputs["cases"][name]
        require(original["n"] == declared["n"] == n and original["side"] == declared["side"] == side
                and original["power"] == declared["power"] == exponent, "Source case role differs")
        require(len(state["y"]) == len(state["w"]) == n and state["side"] == side, "Source state shape differs")
        state_hash = sha256(compact(state)).hexdigest()
        require(state_hash == original["final_state_sha256"] == response_register["cases"][name]["source_final_state_sha256"]
                == declared["source_final_state_sha256"] == declared["final_state_sha256"], "Final-state hash chain differs")
        require(state == declared["final_state"], "Declared final_state changes original bytes/data")
        require(sha256(compact(original)).hexdigest() == declared["full_source_case_sha256"], "Full source case hash differs")
        require(declared["source_final_state_pointer"] == f"cases/{name}/final_state", "Final-state pointer differs")
        mapping = family_data[family]["variable_to_source_slot"]
        raw_arguments = {variable: state[kind][site] for variable, (kind, site) in mapping.items()}
        require(raw_arguments == declared["variable_intervals"] and mapping == declared["variable_to_state_slot"], "Declared endpoint mapping differs")
        require(sha256(compact(raw_arguments)).hexdigest() == declared["variable_intervals_sha256"], "Variable endpoint hash differs")
        arguments = {variable: pair(endpoints) for variable, endpoints in raw_arguments.items()}
        for kind in ("y", "w"):
            for endpoints in state[kind]:
                pair(endpoints)
                counts["full_source_interval_pairs"] += 1
        zeros = {f"w{site}": state["w"][site] for site in ZERO}
        require(zeros == {f"w{site}": ["0", "0"] for site in ZERO} == declared["fixed_zero_weight_intervals"], "Fixed-null stratum differs")
        witness = family_data[family]["witness"]
        bound, term_bounds, partial_sums = evaluate(witness, arguments)
        sign = "POSITIVE" if bound[0] > 0 else "NEGATIVE" if bound[1] < 0 else "CONTAINS_ZERO"
        status = "CERTIFIED_RANK_6" if sign != "CONTAINS_ZERO" else "OPEN"
        counts[status] += 1
        counts["term_interval_pairs"] += len(term_bounds)
        counts["active_argument_interval_pairs"] += len(raw_arguments)
        counts["final_state_hash_chains"] += 1
        counts["fixed_zero_weight_interval_pairs"] += len(zeros)
        cases[name] = {"N": n, "side": side, "power": exponent, "status": status, "sign": sign,
                       "source_final_state_sha256": state_hash, "source_final_state_pointer": f"cases/{name}/final_state",
                       "variable_intervals": raw_arguments, "variable_intervals_sha256": declared["variable_intervals_sha256"],
                       "fixed_zero_weight_intervals": zeros, "witness_sha256": family_data[family]["witness_sha256"],
                       "term_bounds": term_bounds, "partial_sum_bounds": partial_sums, "witness_bound": strings(bound),
                       "generic_upper_rank_bound": 6, "certified_local_rank": 6 if status == "CERTIFIED_RANK_6" else None,
                       "zero_in_bound_implies_rank_drop": False}
    require(counts["final_state_hash_chains"] == 32 and counts["term_interval_pairs"] == 1024, "Fixed evaluation budget differs")
    return {"schema": "six_argument_independent_witness_intervals_v0_1", "execution_status": "PASS",
            "joint_witness_input_seal_sha256": WITNESS_INPUT_SEAL_SHA, "independent_rank_seal_sha256": OWN_RANK_SEAL_SHA,
            "input_mapping_register_sha256": INPUT_REGISTER_SHA, "original_final_state_register_sha256": SOURCE_STATE_SHA,
            "original_response_register_sha256": SOURCE_RESPONSE_SHA, "case_order": CASES, "families": family_data,
            "cases": cases, "counts": dict(sorted(counts.items())),
            "evaluation": "Fixed expanded monomial list in lexicographic order; exact Fraction endpoint multiplication, parity-aware powers, directed interval addition",
            "decimal_approximation_used": False, "primary_interval_results_read_or_imported": False,
            "primary_scientific_implementation_imported": False, "independent_replay_of_fixed_stationary_attempts": 32,
            "additional_witnesses_or_interval_variants": 0, "new_root_searches": 0, "new_parameter_points": 0,
            "midpoint_substitution": "NOT_RUN", "refinement_or_subdivision": "NOT_RUN", "alternative_minors": "NOT_RUN",
            "P3": "HOLD", "pilot_radii": "8 NOT_RUN", "P3_checkpoints": "60 NOT_RUN"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--main-root", type=Path, required=True)
    parser.add_argument("--source-study", type=Path)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        require(not (HERE / "INTERVALLVERSIEGELUNG.json").exists() and not (HERE.parent / "SHA256SUMS").exists(), "Refusing to rewrite independently sealed interval results")
    main_root = args.main_root.resolve()
    source_study = args.source_study.resolve() if args.source_study else main_root / "quellen/vorstudie"
    value = build(main_root, source_study)
    data = encode(value)
    output = HERE / "Intervallregister.json"
    if args.write:
        output.write_bytes(data)
    else:
        require(output.read_bytes() == data, "Independent interval register differs")
    print(json.dumps({"execution_status": "PASS", "register_sha256": sha256(data).hexdigest(), "counts": value["counts"]}, sort_keys=True))


if __name__ == "__main__":
    main()
