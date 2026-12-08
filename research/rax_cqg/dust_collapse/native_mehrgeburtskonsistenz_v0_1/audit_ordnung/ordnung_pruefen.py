#!/usr/bin/env python3
"""Independent exact order/coefficient audit with an explicit failed identity gate.

Standard library only. Neither other audit code nor SymPy is imported.
Default and --check are read-only. --write writes only Ordnungsregister.json.
The original Quellenidentitaet_Fehlbefund.json is immutable historical evidence.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha1, sha256
import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STUDY = ROOT.parent
COMMIT = "e02a0df9b43ae70808d640923b0e4f65336d8b6c"
PLAN_PINS = {
    "Pruefplan.md": "46725d5c790eea029d9d3b91144810a08fb29f2369691ee3e723c160bf3901a7",
    "Pruefplan_Nachtrag.md": "4046553037524930120435a8eeac4b1350eb73f3575d7fab9c1d70ea66cc2554",
}
FAILED_GATE_SHA = "e0cec7e5509c0782f1cc6e41b46ab4522c0940bfc776f5fd266d8f9e87b29cc8"
SNAPSHOT_PIN = {
    "bytes": 30628,
    "sha256": "d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f",
    "git_blob_sha1": "9262a6671adc61401dae474e8681ea8af69ec090",
}
LAYER = (1, -9, 16, -8)
OLD = set(range(23))
FREE_T = {4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22}
FREE_W = {4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21}
ZERO_W = {15, 17, 20, 22}
SPECIAL = {
    (15, 16): F(99999999999, 100000000000),
    (16, 18): F(99999999999, 100000000000),
    (17, 18): F(99999999999, 100000000000),
    (18, 7): F(99999999999, 100000000000),
    (22, 7): F(-81, 8),
    (22, 21): F(101),
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def encode(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def read_inputs():
    pins = []
    for name, expected in PLAN_PINS.items():
        raw = (STUDY/name).read_bytes()
        require(sha256(raw).hexdigest() == expected, f"plan pin changed: {name}")
        pins.append({"path": name, "bytes": len(raw), "sha256": expected})
    provenance = json.loads((STUDY/"Quellen.json").read_text())
    require(provenance["commit"] == COMMIT, "source commit changed")
    item, = [x for x in provenance["files"] if x["local"] == "quellen/Stationaritaetsdaten.json.gz"]
    raw = (STUDY/item["local"]).read_bytes()
    actual = {"bytes": len(raw), "sha256": sha256(raw).hexdigest(),
              "git_blob_sha1": sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()}
    require(actual == SNAPSHOT_PIN, "snapshot pin mismatch")
    require(all(item[k] == v for k, v in actual.items()), "source manifest mismatch")
    pins.append({"path": item["local"], "repository_path": item["repository_path"],
                 "commit": COMMIT, **actual})
    raw = (ROOT/"Quellenidentitaet_Fehlbefund.json").read_bytes()
    require(sha256(raw).hexdigest() == FAILED_GATE_SHA, "first failed identity gate was changed")
    pins.append({"path": "audit_ordnung/Quellenidentitaet_Fehlbefund.json",
                 "bytes": len(raw), "sha256": FAILED_GATE_SHA})
    failed = json.loads(raw)
    require(failed["status"] == "FAIL_GEOMETRIC_KERNEL_IDENTIFICATION", "failed gate relabelled")
    snapshot = json.loads(gzip.decompress((STUDY/item["local"]).read_bytes()))
    return snapshot, provenance, pins, failed


def closure(nodes, relation):
    adjacency = {x: set() for x in nodes}
    for x, y in relation:
        require(x in adjacency and y in adjacency, "unknown order endpoint")
        adjacency[x].add(y)
    result = set()
    for x in nodes:
        todo, seen = list(adjacency[x]), set()
        while todo:
            y = todo.pop()
            if y in seen:
                continue
            seen.add(y)
            todo.extend(adjacency[y]-seen)
        require(x not in seen, "cyclic order")
        result.update((x, y) for y in seen)
    return result


def geometry(nodes, relation):
    require(closure(nodes, relation) == relation, "relation is not transitively complete")
    intervals, coefficients = {}, {}
    for y, x in relation:
        middle = {z for z in nodes if (y, z) in relation and (z, x) in relation}
        intervals[y, x] = middle
        count = len(middle)
        value = F(LAYER[count] if count < len(LAYER) else 0)
        if value:
            coefficients[y, x] = value
    return intervals, coefficients


def marks(nodes, old, free_t, free_w, zeros, new_free):
    return {
        x: {
            "old": x in old,
            "new": x not in old,
            "clock_free": x in free_t or x in new_free,
            "clock_held": x not in free_t and x not in new_free,
            "weight_free": x in free_w or x in new_free,
            "weight_held": x not in free_w and x not in new_free,
            "old_fixed_zero_weight": x in zeros,
        } for x in nodes
    }


def atom(name):
    return {(name,): F(1)}


def plus(*polynomials):
    result = {}
    for polynomial in polynomials:
        for monomial, value in polynomial.items():
            result[monomial] = result.get(monomial, F(0)) + value
    return {m: c for m, c in result.items() if c}


def scaled(polynomial, value):
    return {m: c*value for m, c in polynomial.items() if c*value}


def product(*polynomials):
    result = {(): F(1)}
    for polynomial in polynomials:
        fresh = {}
        for left, a in result.items():
            for right, b in polynomial.items():
                monomial = tuple(sorted(left+right))
                fresh[monomial] = fresh.get(monomial, F(0)) + a*b
        result = {m: c for m, c in fresh.items() if c}
    return result


def derivative(polynomial, variable):
    result = {}
    for monomial, value in polynomial.items():
        degree = monomial.count(variable)
        if degree:
            remaining = list(monomial)
            remaining.remove(variable)
            key = tuple(remaining)
            result[key] = result.get(key, F(0)) + degree*value
    return {m: c for m, c in result.items() if c}


def clock(x):
    return atom(f"T:{x}")


def weight(x):
    return atom(f"w:{x}")


def action(nodes, coefficients):
    terms = [scaled(weight(x), F(-1, 2)) for x in nodes]
    for (y, x), c in coefficients.items():
        gap = plus(clock(x), scaled(clock(y), -1))
        terms.append(scaled(product(atom("a"), weight(x), gap, gap), -c/4))
    return plus(*terms)


def polynomial_record(polynomial):
    terms = [{"coefficient": str(c), "monomial": list(m)}
             for m, c in sorted(polynomial.items())]
    return {"monomial_count": len(terms), "sha256": sha256(encode(terms)).hexdigest(), "terms": terms}


def rename_polynomial(polynomial, mapping):
    result = {}
    for monomial, c in polynomial.items():
        mapped = []
        for var in monomial:
            if var == "a":
                mapped.append(var)
            else:
                kind, label = var.split(":", 1)
                mapped.append(f"{kind}:{mapping[int(label)]}")
        key = tuple(sorted(mapped))
        result[key] = result.get(key, F(0)) + c
    return result


def old_load(k, new, coefficients):
    return plus(*(scaled(product(atom("a"), weight(z),
                                  plus(clock(z), scaled(clock(k), -1))),
                         coefficients.get((k, z), F(0))/2)
                  for z in new))


def row_sign(values):
    nonzero = [v for v in values if v]
    if not nonzero:
        return "ZERO"
    if all(v > 0 for v in nonzero):
        return "STRICT_POSITIVE"
    if all(v < 0 for v in nonzero):
        return "STRICT_NEGATIVE"
    return "MIXED_NO_UNIFORM_SIGN_CERTIFICATE"


def load_row(k, new, relation, intervals, coefficients, mark):
    values = [coefficients.get((k, z), F(0)) for z in new]
    terms = []
    for z, c in zip(new, values):
        if c:
            require((k, z) in relation, "noncausal load term")
            terms.append({
                "new_node": z, "pair_coefficient": str(c),
                "native_a_prefactor": str(c/2),
                "raw_y_prefactor": str(c/19),
                "strict_clock_gap": [k, z],
                "positive_factors": [f"w_{z}", f"T_{z}-T_{k}"],
            })
    return {
        "old_node": k,
        "clock_role": "FREE_EOM" if mark["clock_free"] else "HELD_BOUNDARY_REACTION",
        "weight_role": "FREE_POSITIVE_DIRECTION" if mark["weight_free"] else
                       "FIXED_ZERO_ATOM_AMBIENT_IDENTITY_ONLY" if mark["old_fixed_zero_weight"] else "HELD_BOUNDARY_DATA",
        "own_weight_fixed_zero": mark["old_fixed_zero_weight"],
        "new_nodes": list(new),
        "pair_coefficients": [str(v) for v in values],
        "strict_relations": [(k, z) in relation for z in new],
        "open_intervals": [sorted(intervals[k, z]) if (k, z) in relation else None for z in new],
        "native_load": polynomial_record(old_load(k, new, coefficients)),
        "native_load_formula": "Delta E_Tk = (a/2) sum_z w_z c_(k,z) (T_z-T_k)",
        "old_weight_derivative": "0",
        "sign": row_sign(values),
        "sign_terms": terms,
        "gap_independence_assumed": False,
        "new_weights_strictly_positive": True,
    }


def normalized_b(nodes, coefficients):
    return [[str(F(-1) if x == y else coefficients.get((y, x), F(0)))
             for y in nodes] for x in nodes]


def discrepancy_rows(n, pure, archived, intervals):
    result = []
    for y in range(n):
        for x in range(n):
            a, b = pure.get((y, x), F(0)), archived.get((y, x), F(0))
            if a != b:
                result.append({
                    "past": y, "future": x,
                    "open_interval": sorted(intervals.get((y, x), set())),
                    "interval_cardinality": len(intervals.get((y, x), set())),
                    "geometric_BD_pair_coefficient": str(a),
                    "archived_pair_coefficient": str(b),
                    "archived_minus_BD": str(b-a),
                    "both_nodes_old": y in OLD and x in OLD,
                })
    return result


def compute_report():
    snapshot, provenance, pins, failed = read_inputs()
    require(snapshot["kernel_coefficients"] == list(LAYER), "layer convention")
    require(set(snapshot["free_clock_sites_N23"]) == FREE_T, "old free clocks")
    require(set(snapshot["free_weight_sites_N23"]) == FREE_W, "old free weights")
    require(snapshot["density_constant"] == 19, "raw density normalization")
    require(snapshot["additional_free_sites_N25_N26"] ==
            "range(23,n-1), for both old clocks and weights; terminal fixed", "new variation contract")
    n23_states = {k: v for k, v in snapshot["states"].items() if v["n"] == 23}
    require(len(n23_states) == 2, "N23 preparation count")
    for state in n23_states.values():
        zeros = {i for i, (lo, hi) in enumerate(state["w"]) if F(lo) == F(hi) == 0}
        require(zeros == ZERO_W, "old exact zero weights")
        require(all(F(lo) > 0 for i, (lo, hi) in enumerate(state["w"]) if i not in ZERO_W), "old positive support")
    counts = Counter()
    orders, kernels, actions, interval_maps, mark_maps = {}, {}, {}, {}, {}
    for n in (23, 25, 26):
        nodes = list(range(n))
        relation = set(map(tuple, snapshot["old_orders"][str(n)]))
        require(len(relation) == len(snapshot["old_orders"][str(n)]), "duplicate order pairs")
        intervals, pure = geometry(nodes, relation)
        stored = snapshot["old_coefficients"][str(n)]
        archived = {(y, x): F(c) for y, x, c in stored}
        require(len(archived) == len(stored), "duplicate archived pair weights")
        require(all(c and (y, x) in relation for (y, x), c in archived.items()), "invalid archived support")
        require(set(pure) == set(archived), "archived support differs from geometric support")
        differences = discrepancy_rows(n, pure, archived, intervals)
        require({(r["past"], r["future"]): F(r["archived_pair_coefficient"]) for r in differences} == SPECIAL,
                "special pairs differ from fixed addendum")
        require(all(r["interval_cardinality"] == 0 and r["both_nodes_old"] for r in differences), "special pairs are not old links")
        require(differences == failed["cases"][f"N{n}"]["differences"], "first failure no longer reproduced")
        marks_here = marks(nodes, OLD, FREE_T, FREE_W, ZERO_W, set(range(23, n-1)))
        family = {"pure_BD": pure, "archived_pairs": archived}
        full_actions = {variant: action(nodes, c) for variant, c in family.items()}
        correction = plus(full_actions["archived_pairs"], scaled(full_actions["pure_BD"], -1))
        expected_correction = action([], {pair: archived[pair]-pure[pair] for pair in SPECIAL})
        require(correction == expected_correction, "complete old correction polynomial")
        counts["geometries"] += 1
        counts["strict_order_pairs"] += len(relation)
        counts["all_ordered_pair_comparisons"] += n*n
        counts["archived_nonzero_pair_records"] += len(archived)
        counts["source_identity_mismatches"] += len(differences)
        counts["full_action_variants"] += len(family)
        # A genuinely nontrivial bijection and changed enumeration; no label is
        # used as causal time. All archived exceptions are transported as marks.
        transport = {i: f"q{(7*i+3)%n:02d}" for i in nodes}
        require(len(set(transport.values())) == n, "relabeling is not bijective")
        relabelled_nodes = [transport[x] for x in reversed(nodes)]
        relabelled_relation = {(transport[x], transport[y]) for x, y in relation}
        ri, rp = geometry(relabelled_nodes, relabelled_relation)
        ra = {(transport[y], transport[x]): c for (y, x), c in archived.items()}
        rm = marks(relabelled_nodes, {transport[x] for x in OLD},
                   {transport[x] for x in FREE_T}, {transport[x] for x in FREE_W},
                   {transport[x] for x in ZERO_W},
                   {transport[x] for x in range(23, n-1)})
        for x in nodes:
            require(rm[transport[x]] == marks_here[x], "variation/null-atom marks not transported")
            counts["relabelled_node_marks"] += 1
        for pair, middle in intervals.items():
            require(ri[transport[pair[0]], transport[pair[1]]] == {transport[z] for z in middle}, "interval transport")
            counts["relabelled_open_intervals"] += 1
        for variant, renamed_coefficients in (("pure_BD", rp), ("archived_pairs", ra)):
            for y in nodes:
                for x in nodes:
                    require(renamed_coefficients.get((transport[y], transport[x]), F(0)) ==
                            family[variant].get((y, x), F(0)), "complete coefficient transport")
                    counts["relabelled_variant_pair_values"] += 1
            require(action(relabelled_nodes, renamed_coefficients) == rename_polynomial(full_actions[variant], transport),
                    "full action transport")
            counts["relabelled_full_actions"] += 1
        orders[n], kernels[n], actions[n] = relation, family, full_actions
        interval_maps[n], mark_maps[n] = intervals, marks_here
        orders_record = {
            "nodes": nodes,
            "strict_relations": [list(p) for p in sorted(relation)],
            "open_intervals": [
                {"past": y, "future": x, "members": sorted(intervals[y, x]),
                 "cardinality": len(intervals[y, x]), "pure_BD": str(pure.get((y, x), F(0))),
                 "archived_pairs": str(archived.get((y, x), F(0)))}
                for y, x in sorted(relation)
            ],
            "marks": {str(x): marks_here[x] for x in nodes},
            "source_identity": "FAIL_GEOMETRIC_KERNEL_IDENTIFICATION",
            "source_identity_differences": differences,
            "normalized_B_matrices": {variant: normalized_b(nodes, c) for variant, c in family.items()},
            "full_actions": {variant: polynomial_record(poly) for variant, poly in full_actions.items()},
            "old_correction": polynomial_record(correction),
            "relabeling": {
                "mapping": {str(x): transport[x] for x in nodes},
                "renamed_enumeration": relabelled_nodes,
                "transported_special_pairs": [
                    {"past": transport[y], "future": transport[x], "archived": str(archived[y, x])}
                    for y, x in sorted(SPECIAL)
                ],
                "all_marks_intervals_coefficients_and_full_actions": "PASS",
                "scope": "one complete concrete bijection per geometry plus the general order-isomorphism argument; not exhaustive enumeration of permutations",
            },
        }
        if n == 23:
            baseline_record = orders_record
        else:
            # Retain the already computed order record until extension checks.
            mark_maps[n]["_order_record"] = orders_record
    require(counts["source_identity_mismatches"] == 18, "source mismatch count")
    old_correction = plus(actions[23]["archived_pairs"], scaled(actions[23]["pure_BD"], -1))
    correction_v15 = derivative(old_correction, "T:15")
    correction_expected = scaled(product(atom("a"), weight(16), plus(clock(16), scaled(clock(15), -1))),
                                 -F(1, 2*10**11))
    require(correction_v15 == correction_expected, "old v15 stationarity difference")
    require((15, 16) in orders[23] and 16 not in ZERO_W and 15 in FREE_T, "old correction strict-sign assumptions")
    extensions = {}
    for n in (25, 26):
        nodes, new = list(range(n)), list(range(23, n))
        relation, family = orders[n], kernels[n]
        intervals, labels = interval_maps[n], mark_maps[n]
        require(not any(x not in OLD and y in OLD for x, y in relation), "O is not an initial ideal")
        require({(x, y) for x, y in relation if x in OLD and y in OLD} == orders[23], "old induced order changed")
        for pair, middle in interval_maps[23].items():
            require(intervals[pair] == middle, "old open interval changed")
            counts["old_open_intervals_preserved"] += 1
        for variant in family:
            for y in OLD:
                for x in OLD:
                    require(family[variant].get((y, x), F(0)) == kernels[23][variant].get((y, x), F(0)), "old coefficients changed")
                    counts["old_pair_values_preserved_across_variants"] += 1
        for z in new:
            for y in nodes:
                require(family["pure_BD"].get((y, z), F(0)) == family["archived_pairs"].get((y, z), F(0)), "new pair families differ")
                counts["common_new_row_pair_values"] += 1
        delta = {variant: plus(actions[n][variant], scaled(actions[23][variant], -1)) for variant in family}
        require(delta["pure_BD"] == delta["archived_pairs"], "full Delta S differs between variants")
        correction = plus(actions[n]["archived_pairs"], scaled(actions[n]["pure_BD"], -1))
        require(correction == old_correction, "old correction does not cancel")
        extension_coefficients = {pair: c for pair, c in family["pure_BD"].items() if pair[1] in new}
        require(delta["pure_BD"] == action(new, extension_coefficients), "new-new or old-new terms omitted from Delta S")
        clock_rows = []
        for k in range(23):
            row = load_row(k, new, relation, intervals, family["pure_BD"], labels[k])
            expected = old_load(k, new, family["pure_BD"])
            for variant in family:
                require(derivative(delta[variant], f"T:{k}") == expected, "old clock derivative mismatch")
                require(derivative(delta[variant], f"w:{k}") == {}, "old weight derivative nonzero")
                counts["old_polynomial_derivatives_in_two_variants"] += 2
            require(all(f"w:{k}" not in term["monomial"] for term in row["native_load"]["terms"]), "own weight used in old clock load")
            # Geometric sign certificates require positive factors, not
            # independently variable gaps. The full order constraints remain.
            if row["sign"] in ("STRICT_NEGATIVE", "STRICT_POSITIVE"):
                require(bool(row["sign_terms"]), "empty sign certificate")
            counts["old_clock_rows"] += 1
            counts["old_weight_zero_rows"] += 1
            counts["old_new_load_coefficients"] += len(new)
            if k in FREE_T:
                counts["old_free_clock_rows"] += 1
                counts["free_clock_sign_"+row["sign"]] += 1
            else:
                counts["old_held_clock_rows"] += 1
                counts["held_clock_sign_"+row["sign"]] += 1
            counts["old_free_weight_rows" if k in FREE_W else "old_held_weight_rows"] += 1
            if k in ZERO_W:
                counts["old_fixed_zero_weight_ambient_rows"] += 1
            clock_rows.append(row)
        require(clock_rows[15]["pair_coefficients"] == (["-8", "0"] if n == 25 else ["-8", "-8", "0"]), "v15 witness")
        require(clock_rows[15]["clock_role"] == "FREE_EOM" and clock_rows[15]["own_weight_fixed_zero"], "v15 removed from free clocks")
        require(clock_rows[15]["sign"] == "STRICT_NEGATIVE", "v15 sign")
        held_nonzero = [r["old_node"] for r in clock_rows if r["clock_role"] == "HELD_BOUNDARY_REACTION" and r["sign"] != "ZERO"]
        require(held_nonzero == [3], "held clock support differs")
        require(clock_rows[3]["pair_coefficients"] == clock_rows[15]["pair_coefficients"], "v3/v15 coefficient pattern")
        new_new = [
            {"past": y, "future": x, "strict_relation": (y, x) in relation,
             "open_interval": sorted(intervals[y, x]) if (y, x) in relation else None,
             "pure_BD": str(family["pure_BD"].get((y, x), F(0))),
             "archived_pairs": str(family["archived_pairs"].get((y, x), F(0)))}
            for y in new for x in new
        ]
        counts["all_new_new_pair_values"] += len(new_new)
        counts["new_new_strict_relations"] += sum(r["strict_relation"] for r in new_new)
        # Algebraically set all new weights to zero. Never claim vanishing new
        # ambient density derivatives or a physically prepared vacuum history.
        new_weight_variables = {f"w:{z}" for z in new}
        require(all(new_weight_variables & set(m) for m in delta["pure_BD"]), "Delta S survives zero new weights")
        require(all(new_weight_variables & set(m) for r in clock_rows
                    for m in derivative(delta["pure_BD"], f"T:{r['old_node']}")), "old load survives zero new weights")
        transport = {i: f"q{(7*i+3)%n:02d}" for i in nodes}
        transported_coeff = {(transport[y], transport[x]): c for (y, x), c in family["archived_pairs"].items()}
        renamed_new = [transport[z] for z in new]
        for k in range(23):
            require(old_load(transport[k], renamed_new, transported_coeff) == rename_polynomial(old_load(k, new, family["archived_pairs"]), transport),
                    "old clock load failed complete transport")
            counts["relabelled_old_clock_rows"] += 1
        extensions[f"N23_to_N{n}"] = {
            "order": labels["_order_record"],
            "old_nodes": sorted(OLD), "new_nodes": new,
            "old_is_initial_ideal": True,
            "old_order_and_open_intervals_unchanged": True,
            "old_coefficients_unchanged_within_each_variant": True,
            "new_rows_identical_between_variants": True,
            "free_old_clock_nodes": sorted(FREE_T),
            "held_old_clock_nodes": sorted(OLD-FREE_T),
            "free_old_weight_nodes": sorted(FREE_W),
            "held_old_weight_nodes": sorted(OLD-FREE_W),
            "fixed_zero_old_weight_nodes": sorted(ZERO_W),
            "free_new_clock_and_weight_nodes": list(range(23, n-1)),
            "held_new_terminal_clock_and_weight_node": n-1,
            "old_clock_rows": clock_rows,
            "all_new_new_pairs": new_new,
            "complete_difference_actions": {variant: polynomial_record(poly) for variant, poly in delta.items()},
            "old_correction_equal_to_N23": True,
            "difference_actions_equal": True,
            "new_weight_zero_control": {"Delta_S": "0", "all_old_loads": "0",
                                        "interpretation": "algebraic control only; no physical vacuum or new ambient derivative claim"},
            "free_sign_certificates": [r["old_node"] for r in clock_rows
                                       if r["clock_role"] == "FREE_EOM" and r["sign"].startswith("STRICT_")],
            "held_nonzero_clock_reactions": held_nonzero,
            "main_witness": 15,
            "conditional_verdicts": {
                variant: {
                    "verdict": "EXCLUDED_UNDER_FROZEN_OLD_STATIONARY_HISTORY_CONTRACT",
                    "assumption": f"old free N23 equations stationary for {variant}; all old values and free directions retained",
                    "witness": 15, "native_clock_load_sign": "STRICT_NEGATIVE",
                    "new_weights": "ALL_STRICT_POSITIVE", "clock_order": "STRICTLY_ORDER_PRESERVING",
                } for variant in family
            },
        }
        counts["extensions"] += 1
        counts["complete_difference_action_equalities"] += 1
        counts["zero_new_weight_controls"] += 1
    require(counts["all_ordered_pair_comparisons"] == 1830, "complete source comparison count")
    require(counts["old_clock_rows"] == counts["old_weight_zero_rows"] == 46, "distinct old row count")
    require(counts["old_free_clock_rows"] == 30 and counts["old_free_weight_rows"] == 22, "free row count")
    require(counts["old_held_clock_rows"] == 16 and counts["old_held_weight_rows"] == 24, "held row count")
    require(counts["old_polynomial_derivatives_in_two_variants"] == 184, "variant derivative count")
    return {
        "schema_version": 1,
        "execution_status": "PASS",
        "source_identity_status": "FAIL_GEOMETRIC_KERNEL_IDENTIFICATION",
        "source_commit": COMMIT,
        "source_repository": provenance["repository"],
        "input_pins": pins,
        "counts": dict(sorted(counts.items())),
        "conventions": {
            "pair_tuple_order": ["past", "future"],
            "B_matrix_indices": ["future_row", "past_column"],
            "normalized_B_diagonal": "-1",
            "diagonal_scope": "common reconstruction choice; Gamma cancels it; no separately measured archive diagonal claimed",
            "kernel_families": ["pure_BD", "archived_pairs"],
            "old_stationarity_assumptions_are_variant_specific": True,
            "intervals_include_all_zero_weight_nodes": True,
            "imports": "Python standard library only; no SymPy and no other audit implementation",
        },
        "N23": baseline_record,
        "old_correction": polynomial_record(old_correction),
        "old_v15_stationarity_difference": {
            "derivative": polynomial_record(correction_v15),
            "formula": "-a*w16*(T16-T15)/(2*10^11)",
            "sign": "STRICT_NEGATIVE",
            "assumptions": ["a>0", "w16>0", "15 precedes 16"],
            "consequence": "E_T15_archived=0 implies E_T15_pure_BD>0; archived stationarity is not transferred to pure_BD",
        },
        "extensions": extensions,
        "relabeling_theorem": "A bijection preserving the relation maps each open interval to its image. Transported free/held/zero and exceptional-pair marks then preserve both kernel families, actions and load certificates.",
        "scope": [
            "Failed full-kernel identification is preserved as a failed source claim.",
            "The identical extension action does not identify the complete old actions or their stationary states.",
            "Mixed coefficient rows are not assigned a universal sign.",
            "Held clock reactions are not extra free zero equations.",
            "Fixed-zero density derivatives are ambient polynomial controls only.",
            "No new geometry, coupling, fit, source, holding force or physical preparation is selected.",
        ],
        "physical_material_transfer": "NOT_DERIVED",
        "physical_boundary_impulse": "NOT_DERIVED",
        "shared_exact_initial_solution": "NOT_PROVED",
        "P3": "HOLD", "pilot_radii": "8 NOT_RUN", "P3_checkpoints": "60 NOT_RUN",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="compare deterministic register without writes (default)")
    mode.add_argument("--write", action="store_true", help="write only Ordnungsregister.json")
    args = parser.parse_args()
    report = compute_report()
    data = encode(report)
    path = ROOT/"Ordnungsregister.json"
    if args.write:
        path.write_bytes(data)
    else:
        require(path.read_bytes() == data, "Ordnungsregister.json differs")
    print(json.dumps({"execution_status": report["execution_status"],
                      "source_identity_status": report["source_identity_status"],
                      "read_only": not args.write, "counts": report["counts"]}, sort_keys=True))


if __name__ == "__main__":
    main()
