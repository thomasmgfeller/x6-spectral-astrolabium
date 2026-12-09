"""Post-seal comparison of every fixed-witness interval endpoint.

Primary and independent outputs must first pass their separate first seals.
This comparison uses exact rational endpoint strings and imports no primary
implementation. --check/default is read-only.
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
MAIN_SEAL_SHA = "03b557687e6457bceeeb615905975273521e3d1b0d2691e6a8bf564f265233a2"
MAIN_REGISTER_SHA = "0829ea43a735416f78ece70f4324d03328da9198ff008af9e2532a721a5fa952"
OWN_SEAL_SHA = "f17c44fee35b8e3846de444f15c8387494d4aedc044adc56c191add3e4509907"
OWN_REGISTER_SHA = "713d7894f670d0f32823593e03c9c0e623ab6c4efcdcf48e92e92798a8ba11ee"
INPUT_SHA = "7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5"


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def load(path, expected):
    raw = path.read_bytes()
    require(sha256(raw).hexdigest() == expected, "Pinned bytes differ: " + path.name)
    return json.loads(raw)


def seal(root, name, expected, inventory):
    value = load(root / name, expected)
    require(set(value["files"]) == set(inventory), "First-seal inventory differs")
    for relative, digest in value["files"].items():
        require(not Path(relative).is_absolute() and ".." not in Path(relative).parts, "Unsafe seal path")
        require(sha256((root / relative).read_bytes()).hexdigest() == digest, "Sealed file differs: " + relative)
    return value


def pair(values):
    require(isinstance(values, list) and len(values) == 2 and all(isinstance(v, str) for v in values), "Endpoint strings required")
    result = [F(v) for v in values]
    require([str(v) for v in result] == values and result[0] <= result[1], "Noncanonical interval endpoints")
    return result


def outward_decimal(value, places, lower):
    scale = 10 ** places
    units = value.numerator * scale // value.denominator if lower else -((-value.numerator * scale) // value.denominator)
    sign = "-" if units < 0 else ""
    digits = str(abs(units)).rjust(places + 1, "0")
    return sign + digits[:-places] + "." + digits[-places:]


def compare(main_root):
    first_main = seal(main_root, "Erstversiegelung_Intervalle.json", MAIN_SEAL_SHA,
                      ["Eingabenregister.json", "Zeugen_Intervallregister.json", "Zeugenversiegelung.json", "zeugen_intervalle_pruefen.py"])
    first_own = seal(HERE, "INTERVALLVERSIEGELUNG.json", OWN_SEAL_SHA,
                     ["INTERVALLSTART.json", "intervalle_pruefen.py", "Intervallregister.json", "RANGVERSIEGELUNG.json", "ERSTVERSIEGELUNG.json"])
    require(first_main["independent_interval_result_read_before_seal"] is False, "Primary result was not independently sealed")
    require(first_own["primary_interval_result_read_or_imported"] is False, "Independent result was not separately sealed")
    primary = load(main_root / "Zeugen_Intervallregister.json", MAIN_REGISTER_SHA)
    own = load(HERE / "Intervallregister.json", OWN_REGISTER_SHA)
    inputs = load(main_root / "Eingabenregister.json", INPUT_SHA)
    require(primary["execution_status"] == own["execution_status"] == inputs["execution_status"] == "PASS", "Execution status differs")
    require(primary["witness_seal_sha256"] == own["joint_witness_input_seal_sha256"] == first_own["joint_witness_input_seal_sha256"], "Joint witness seal differs")
    require(primary["input_register_sha256"] == own["input_mapping_register_sha256"] == INPUT_SHA, "Input register differs")
    require(primary["case_order"] == own["case_order"] == inputs["case_order"], "Case order differs")
    require(set(primary["cases"]) == set(own["cases"]) == set(inputs["cases"]) == set(own["case_order"]), "Case inventory differs")
    require(len(own["case_order"]) == 32, "Fixed 32-case budget differs")
    counters, statuses, cases = Counter(), Counter(), {}
    for name in own["case_order"]:
        main_case, independent = primary["cases"][name], own["cases"][name]
        declared = inputs["cases"][name]
        family = own["families"][f"N{independent['N']}"]
        mapping = {"N": "N", "family": "side", "m": "power", "source_final_state_sha256": "source_final_state_sha256",
                   "variable_intervals_sha256": "variable_intervals_sha256", "witness_polynomial_sha256": "witness_sha256",
                   "witness_interval": "witness_bound", "term_bounds": "term_bounds", "status": "status",
                   "global_rank_upper_bound": "generic_upper_rank_bound", "certified_exact_rank": "certified_local_rank"}
        for main_field, own_field in mapping.items():
            require(main_case[main_field] == independent[own_field], name + ": field differs: " + main_field)
        require(main_case["witness_row_indices"] == family["original_rows"] and main_case["witness_column_indices"] == family["original_columns"], "Fixed witness indices differ")
        require(main_case["witness_polynomial_sha256"] == family["witness_sha256"], "Witness hash binding differs")
        require(main_case["witness_terms"] == len(family["witness"]) == len(independent["term_bounds"]) == 32, "Term inventory differs")
        require(independent["variable_intervals"] == declared["variable_intervals"], "Original input interval endpoints differ")
        require(independent["fixed_zero_weight_intervals"] == declared["fixed_zero_weight_intervals"], "Fixed-zero endpoints differ")
        require(independent["source_final_state_sha256"] == declared["final_state_sha256"], "Final-state binding differs")
        total = [F(0), F(0)]
        require(len(independent["partial_sum_bounds"]) == len(independent["term_bounds"]), "Partial-sum inventory differs")
        for term, partial in zip(independent["term_bounds"], independent["partial_sum_bounds"]):
            bounds = pair(term)
            total = [total[i] + bounds[i] for i in range(2)]
            require([str(x) for x in total] == partial, "Canonical ordered partial sum differs")
            counters["term_interval_pairs"] += 1
            counters["partial_sum_interval_pairs_checked"] += 1
        require([str(x) for x in total] == main_case["witness_interval"] == independent["witness_bound"], "Final interval sum differs")
        sign = "POSITIVE" if total[0] > 0 else "NEGATIVE" if total[1] < 0 else "CONTAINS_ZERO"
        require(independent["sign"] == sign, "Independent sign classification differs")
        require(main_case["sign"] == ("UNRESOLVED" if sign == "CONTAINS_ZERO" else sign), "Primary sign classification differs")
        zero_free = sign != "CONTAINS_ZERO"
        require(main_case["zero_free"] is zero_free and main_case["certified_rank_lower_bound"] == (6 if zero_free else 0), "Rank decision differs")
        require(independent["zero_in_bound_implies_rank_drop"] is False, "OPEN is improperly interpreted as rank loss")
        display = [outward_decimal(total[0], 12, True), outward_decimal(total[1], 12, False)]
        require(main_case["witness_interval_outer_decimal_12"] == display, "Derived outward decimal display differs")
        require(F(display[0]) <= total[0] <= total[1] <= F(display[1]), "Decimal display rounds inward")
        require(main_case["midpoint_substitutions"] == main_case["new_state_refinements"] == 0, "Unprescribed interval variant")
        require(main_case["scientific_witness_evaluations_for_this_case"] == 1, "Per-case attempt budget differs")
        statuses[independent["status"]] += 1
        counters["state_hash_chains"] += 1
        counters["witness_interval_pairs"] += 1
        counters["active_argument_interval_pairs"] += len(independent["variable_intervals"])
        counters["derived_outer_decimal_pairs"] += 1
        cases[name] = {"status": "PASS", "scientific_status": independent["status"], "exact_endpoint_comparison": True,
                       "term_bounds_compared": 32, "partial_sum_bounds_checked": 32,
                       "source_final_state_sha256": independent["source_final_state_sha256"],
                       "variable_intervals_sha256": independent["variable_intervals_sha256"],
                       "witness_polynomial_sha256": independent["witness_sha256"],
                       "witness_interval": independent["witness_bound"], "decisions_and_derived_decimals_exact": True}
    require(dict(statuses) == primary["summary"]["status_counts"], "Overall scientific status differs")
    require(counters["term_interval_pairs"] == 1024 and counters["active_argument_interval_pairs"] == 1504, "Exact endpoint comparison budget differs")
    return {"schema": "six_argument_independent_interval_comparison_v0_1", "execution_status": "PASS",
            "primary_interval_first_seal_sha256": MAIN_SEAL_SHA, "independent_interval_first_seal_sha256": OWN_SEAL_SHA,
            "primary_interval_register_sha256": MAIN_REGISTER_SHA, "independent_interval_register_sha256": OWN_REGISTER_SHA,
            "input_register_sha256": INPUT_SHA, "case_order": own["case_order"], "cases": cases,
            "comparison_counts": dict(sorted(counters.items())), "scientific_status_counts": dict(statuses),
            "sign_label_mapping": {"independent_CONTAINS_ZERO": "primary_UNRESOLVED"},
            "primary_implementation_imported": False, "comparison_follows_separate_first_seals": True,
            "new_scientific_cases_or_witness_choices": 0, "P3": "HOLD", "pilot_radii": "8 NOT_RUN", "P3_checkpoints": "60 NOT_RUN"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--main-root", type=Path, required=True)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        require(not (HERE / "INTERVALLVERGLEICHSVERSIEGELUNG.json").exists() and not (HERE.parent / "SHA256SUMS").exists(), "Refusing to rewrite a sealed comparison")
    value = compare(args.main_root.resolve())
    data = encode(value)
    output = HERE / "Intervallvergleichsregister.json"
    if args.write:
        output.write_bytes(data)
    else:
        require(output.read_bytes() == data, "Interval comparison register differs")
    print(json.dumps({"execution_status": "PASS", "register_sha256": sha256(data).hexdigest(),
                      "comparison_counts": value["comparison_counts"], "scientific_status_counts": value["scientific_status_counts"]}, sort_keys=True))


if __name__ == "__main__":
    main()
