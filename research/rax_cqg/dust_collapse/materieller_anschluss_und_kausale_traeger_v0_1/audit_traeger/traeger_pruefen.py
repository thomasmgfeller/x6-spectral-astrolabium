#!/usr/bin/env python3
"""Exact audit of existing positive carriers; no native device is postulated.

Only Python's standard library is used. All response coefficients follow from
the original strict relations and A=-I+L, c=(1,-9,16,-8). Archived stationary
weights establish positive/zero marks, not a shared dynamical material past.
Run without options to write deterministic registers; --check is read-only.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import gzip
import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPOSITORY = "thomasmgfeller/x6-spectral-astrolabium"
COMMIT = "1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3"
SOURCE_PREFIX = (
    "research/rax_cqg/dust_collapse/"
    "gemeinsame_wirkung_und_materieller_empfaenger_v0_1/audit_geometrie/eingaben/"
)
COEFFICIENTS = (1, -9, 16, -8)
SOURCE = "v21"
INPUT_PINS = {
    "Stationaritaetsdaten.json.gz": {
        "bytes": 30628,
        "sha256": "d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f",
        "git_blob_sha1": "9262a6671adc61401dae474e8681ea8af69ec090",
    },
    "modell.json": {
        "bytes": 122865,
        "sha256": "ebce0531bbfd58f0cec2d41a79c40bf2d2e3a182505a8c4f6d4b23016c6bfb29",
        "git_blob_sha1": "d5d2195763ff8b6f09ffd083913e560b5bce2da4",
    },
}


def ordered(nodes):
    return sorted(nodes, key=lambda x: (0, int(x[1:])) if x.startswith("v") and x[1:].isdigit() else (1, x))


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def closure(nodes, edges):
    adjacent = {v: set() for v in nodes}
    for a, b in edges:
        require(a in adjacent and b in adjacent, "relation endpoint missing")
        adjacent[a].add(b)
    result = set()
    for a in nodes:
        seen = set()
        todo = list(adjacent[a])
        while todo:
            b = todo.pop()
            if b in seen:
                continue
            seen.add(b)
            todo.extend(adjacent[b] - seen)
        require(a not in seen, "order is cyclic")
        result.update((a, b) for b in seen)
    return result


def multiply(a, b):
    bt = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in bt] for row in a]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def matvec(a, v):
    return [sum(x*y for x, y in zip(row, v)) for row in a]


def make_operator(nodes, relation):
    index = {v: i for i, v in enumerate(nodes)}
    a = [[-int(i == j) for j in range(len(nodes))] for i in range(len(nodes))]
    for lower, upper in relation:
        count = sum((lower, middle) in relation and (middle, upper) in relation for middle in nodes)
        a[index[upper]][index[lower]] = COEFFICIENTS[count] if count < 4 else 0
    return a


def invert(a):
    """Gauss-Jordan, independent of the previous package's forward solver."""
    n = len(a)
    aug = [[Fraction(x) for x in row] + [Fraction(i == j) for j in range(n)] for i, row in enumerate(a)]
    for col in range(n):
        pivot = next(row for row in range(col, n) if aug[row][col])
        aug[col], aug[pivot] = aug[pivot], aug[col]
        factor = aug[col][col]
        aug[col] = [x/factor for x in aug[col]]
        for row in range(n):
            if row != col and aug[row][col]:
                factor = aug[row][col]
                aug[row] = [x-factor*y for x, y in zip(aug[row], aug[col])]
    g = [row[n:] for row in aug]
    require(all(x.denominator == 1 for row in g for x in row), "noninteger inverse")
    g = [[int(x) for x in row] for row in g]
    require(multiply(a, g) == identity(n), "A G != I")
    require(multiply(g, a) == identity(n), "G A != I")
    return g


def certify_inverse(nodes, relation, a, g):
    forbidden = 0
    for i, receiver in enumerate(nodes):
        require(g[i][i] == -1, "diagonal response")
        for j, source in enumerate(nodes):
            if receiver != source and (source, receiver) not in relation:
                require(g[i][j] == 0, "response outside causal future")
                forbidden += 1
    require(matvec(g, [0]*len(nodes)) == [0]*len(nodes), "zero source")
    require(make_operator(nodes, relation) == a, "operator mismatch")
    return forbidden


def positive_support(snapshot, n):
    states = {k: v for k, v in sorted(snapshot["states"].items()) if v["n"] == n}
    require(bool(states), "no material states")
    support = None
    totals = Counter()
    for key, state in states.items():
        require(len(state["w"]) == n, "weight length")
        this = set()
        for i, bounds in enumerate(state["w"]):
            lo, hi = map(Fraction, bounds)
            require(lo <= hi, "reversed interval")
            require(lo > 0 or lo == hi == 0, "indeterminate positivity")
            totals["weight_intervals"] += 1
            if lo > 0:
                this.add(f"v{i}")
                totals["strictly_positive_intervals"] += 1
            else:
                totals["exact_zero_intervals"] += 1
        if support is None:
            support = this
        require(this == support, "material support changes between archived preparations")
    hulls = {}
    for i in range(n):
        lo_key = min(states, key=lambda key: Fraction(states[key]["w"][i][0]))
        hi_key = max(states, key=lambda key: Fraction(states[key]["w"][i][1]))
        hulls[f"v{i}"] = {
            "lo": str(Fraction(states[lo_key]["w"][i][0])),
            "hi": str(Fraction(states[hi_key]["w"][i][1])),
            "lo_state": lo_key,
            "hi_state": hi_key,
            "positive_in_every_preparation": f"v{i}" in support,
        }
    return support, states, dict(totals), hulls


def selection_rules(nodes, relation, material, source):
    inclusive = {x for x in material if x == source or (source, x) in relation}
    strict = inclusive - {source}
    terminal = {x for x in inclusive if not any((x, y) in relation for y in inclusive)}
    first = {x for x in strict if not any((z, x) in relation for z in strict)}
    eligible_second = {x for x in strict if any((z, x) in relation for z in strict)}
    second = {x for x in eligible_second if not any((z, x) in relation for z in eligible_second)}
    return {
        "inclusive_positive_future": ordered(inclusive),
        "strict_positive_future": ordered(strict),
        "terminal_including_source": ordered(terminal),
        "first_positive_generation": ordered(first),
        "second_positive_generation": ordered(second),
    }


def past_data(nodes, relation, material, free_clock, free_weight, source, apex):
    past = {apex} | {v for v in nodes if (v, apex) in relation}
    require(source in past, "source missing from candidate past")
    return {
        "nodes": ordered(past),
        "relations": [list(e) for e in sorted(relation) if e[0] in past and e[1] in past],
        "marks": {
            x: {
                "positive": x in material,
                "free_clock": x in free_clock,
                "free_weight": x in free_weight,
                "source": x == source,
                "apex": x == apex,
            } for x in ordered(past)
        },
    }


def isomorphism(left, right):
    """Exact marked-poset isomorphism; refinement only prunes exhaustive search."""
    ln, rn = left["nodes"], right["nodes"]
    if len(ln) != len(rn):
        return None
    le, re = set(map(tuple, left["relations"])), set(map(tuple, right["relations"]))
    if len(le) != len(re):
        return None
    labels = [ln, rn]
    relations = [le, re]
    graphs = [left, right]
    colours = [
        {x: tuple(g["marks"][x][k] for k in ("positive", "free_clock", "free_weight", "source", "apex")) for x in ns}
        for g, ns in zip(graphs, labels)
    ]
    for _ in range(len(ln)+1):
        signatures = []
        for ns, edges, old in zip(labels, relations, colours):
            signatures.append({x: (old[x], tuple(sorted(old[y] for y in ns if (y, x) in edges)),
                                   tuple(sorted(old[y] for y in ns if (x, y) in edges))) for x in ns})
        all_signatures = sorted(set(signatures[0].values()) | set(signatures[1].values()))
        ranks = {s: i for i, s in enumerate(all_signatures)}
        fresh = [{x: ranks[s] for x, s in sig.items()} for sig in signatures]
        if Counter(fresh[0].values()) != Counter(fresh[1].values()):
            return None
        old_classes = len(set(colours[0].values()))
        colours = fresh
        if len(set(fresh[0].values())) == old_classes:
            break
    candidates = {x: [y for y in rn if colours[0][x] == colours[1][y]] for x in ln}
    mapping, occupied = {}, set()

    def search():
        if len(mapping) == len(ln):
            return dict(mapping)
        x = min((v for v in ln if v not in mapping), key=lambda v: (sum(y not in occupied for y in candidates[v]), v))
        for y in candidates[x]:
            if y in occupied:
                continue
            if any(((x, u) in le) != ((y, v) in re) or ((u, x) in le) != ((v, y) in re) for u, v in mapping.items()):
                continue
            mapping[x] = y
            occupied.add(y)
            found = search()
            if found is not None:
                return found
            occupied.remove(y)
            del mapping[x]
        return None

    found = search()
    if found is not None:
        require({(found[a], found[b]) for a, b in le} == re, "invalid isomorphism edges")
        require(all(left["marks"][x] == right["marks"][found[x]] for x in ln), "invalid isomorphism marks")
    return found


def path_terms(a, source_index, target_index):
    n = len(a)
    lower = [[a[i][j] + int(i == j) for j in range(n)] for i in range(n)]
    vector = [int(i == source_index) for i in range(n)]
    result = []
    for length in range(n):
        if vector[target_index]:
            result.append({"path_length": length, "L_power_entry": vector[target_index], "contribution_to_G": -vector[target_index]})
        vector = matvec(lower, vector)
    require(vector == [0]*n, "L not nilpotent")
    return result


def input_provenance():
    records = []
    for name, expected in sorted(INPUT_PINS.items()):
        data = (ROOT/"eingaben"/name).read_bytes()
        actual = {
            "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob_sha1": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
        }
        require(actual == expected, f"input pin mismatch: {name}")
        records.append({
            "local_path": "eingaben/" + name,
            "repository": REPOSITORY,
            "commit": COMMIT,
            "repository_path": SOURCE_PREFIX + name,
            "source_url": f"https://github.com/{REPOSITORY}/blob/{COMMIT}/{SOURCE_PREFIX}{name}",
            "retrieval_verification": "GitHub fetch_file at pinned PR460 commit; returned blob SHA1 equals local Git blob SHA1",
            **actual,
        })
    return records


def compute_report():
    pins = input_provenance()
    snapshot = json.loads(gzip.decompress((ROOT/"eingaben/Stationaritaetsdaten.json.gz").read_bytes()))
    model = json.loads((ROOT/"eingaben/modell.json").read_text())
    require(model["normalized_diagonal"] == -1 and model["coefficients"] == list(COEFFICIENTS), "scalar convention")
    require(snapshot["kernel_coefficients"] == list(COEFFICIENTS), "snapshot layer convention")
    require(all(Fraction(v) == 0 for v in model["fixed_prefix_values"].values()), "nonzero prefix")
    require(snapshot["additional_free_sites_N25_N26"] == "range(23,n-1), for both old clocks and weights; terminal fixed", "free-set contract changed")
    cases, geometries, pasts = {}, {}, {}
    counts = Counter()
    material_by_case = {}
    native_by_case = {}
    for name, base in sorted(model["bases"].items()):
        n = base["dust_n"]
        nodes = [f"v{i}" for i in range(n)]
        relation = {(f"v{i}", f"v{j}") for i, j in snapshot["old_orders"][str(n)]}
        require(closure(nodes, relation) == relation, "native relation not closed")
        a, material = make_operator(nodes, relation), None
        g = invert(a)
        counts["native_inverse_entries"] += n*n
        counts["native_forbidden_zero_entries"] += certify_inverse(nodes, relation, a, g)
        material, states, material_counts, hulls = positive_support(snapshot, n)
        counts.update(material_counts)
        counts["stationary_preparations"] += len(states)
        material_by_case[name] = material
        native_by_case[name] = (nodes, relation, a, g)
        free_clock = {f"v{i}" for i in snapshot["free_clock_sites_N23"]} | {f"v{i}" for i in range(23, n-1)}
        free_weight = {f"v{i}" for i in snapshot["free_weight_sites_N23"]} | {f"v{i}" for i in range(23, n-1)}
        late = ordered(material - {f"v{i}" for i in range(23)})
        rules = selection_rules(nodes, relation, material, SOURCE)
        sources = [SOURCE] + late
        probes = {}
        for source in sources:
            j = nodes.index(source)
            unit = [int(x == source) for x in nodes]
            response = matvec(g, unit)
            require(matvec(a, response) == unit, "impulse equation failed")
            require(matvec(g, [-x for x in unit]) == [-x for x in response], "negative control")
            counts["source_cases"] += 1
            strict = ordered(x for x in material if (source, x) in relation)
            all_positive = {}
            for receiver in ordered(material):
                i = nodes.index(receiver)
                causality = "coincident" if receiver == source else "strict_future" if (source, receiver) in relation else "outside_strict_future"
                value = response[i]
                if causality == "outside_strict_future":
                    require(value == 0, "positive response is acausal")
                    counts["outside_future_positive_zero_coefficients"] += 1
                elif causality == "strict_future":
                    require(g[j][i] == 0, "reverse signal")
                    counts["strict_future_positive_coefficients"] += 1
                else:
                    counts["coincident_positive_coefficients"] += 1
                all_positive[receiver] = {
                    "G_receiver_source": value,
                    "causal_relation": causality,
                    "G_source_receiver": g[j][i],
                    "clock_variation": "free" if receiver in free_clock else "fixed_boundary",
                    "weight_variation": "free" if receiver in free_weight else "fixed_boundary",
                }
                counts["positive_source_receiver_coefficients"] += 1
            probes[source] = {
                "strict_positive_future": strict,
                "inclusive_positive_future": ordered([source] + strict),
                "all_positive_receivers": all_positive,
                "full_native_response": dict(zip(nodes, response)),
                "zero_source_response": [0]*n,
                "negative_pulse_is_negative_response": True,
            }
        terminal = rules["terminal_including_source"]
        require(len(terminal) == 1, "terminal carrier not unique in this finite order")
        target = terminal[0]
        terms = path_terms(a, nodes.index(SOURCE), nodes.index(target))
        require(sum(t["contribution_to_G"] for t in terms) == g[nodes.index(target)][nodes.index(SOURCE)], "path derivation failed")
        for apex in rules["inclusive_positive_future"]:
            key = f"{name}/{apex}"
            pd = past_data(nodes, relation, material, free_clock, free_weight, SOURCE, apex)
            pd["rule_membership"] = {k: apex in v for k, v in rules.items()}
            pasts[key] = pd
        # These extensions are geometric counterexamples with a positive colour.
        # Their native material action feasibility is deliberately NOT asserted.
        extension_node = "t_kinematic_only"
        past_of_target = {target} | {x for x in nodes if (x, target) in relation}
        extension_relation = relation | {(x, extension_node) for x in past_of_target}
        extension_nodes = nodes + [extension_node]
        extension_material = material | {extension_node}
        require(closure(extension_nodes, extension_relation) == extension_relation, "extension not a poset")
        ext_rules = selection_rules(extension_nodes, extension_relation, extension_material, SOURCE)
        require(target not in ext_rules["terminal_including_source"], "terminal extension witness failed")
        for rule in ("first_positive_generation", "second_positive_generation"):
            require(set(ext_rules[rule]) & set(nodes) == set(rules[rule]), "past-local rule changed at old point")
        extension = {
            "new_node": extension_node,
            "new_node_past": ordered(past_of_target),
            "new_node_positive_mark": True,
            "native_positive_solution_status": "NOT_DERIVED",
            "scope": "kinematic marked-poset extension only; no added material event is claimed",
            "old_relations_and_positive_marks_preserved": True,
            "old_terminal_loses_terminal_status": target,
            "rules_after_extension": ext_rules,
            "old_first_and_second_generation_membership_preserved": True,
        }
        # Relabel all roles, including the source: predicates may not use labels.
        renamed = {x: f"q{n-i:03d}" for i, x in enumerate(nodes)}
        renamed_relation = {(renamed[x], renamed[y]) for x, y in relation}
        renamed_rules = selection_rules(list(renamed.values()), renamed_relation, {renamed[x] for x in material}, renamed[SOURCE])
        for key in rules:
            require(set(renamed_rules[key]) == {renamed[x] for x in rules[key]}, "rule failed relabel transport")
        counts["rule_relabellings"] += 1
        cases[name] = {
            "dust_n": n,
            "native_nodes": nodes,
            "native_relations": [list(e) for e in sorted(relation)],
            "native_A": a,
            "native_G": g,
            "positive_nodes": ordered(material),
            "zero_weight_nodes": ordered(set(nodes)-material),
            "late_positive_sources": late,
            "state_keys": sorted(states),
            "state_count": len(states),
            "positive_support_same_for_all_archived_preparations": True,
            "weight_interval_hulls_over_preparations": hulls,
            "free_clock_nodes": ordered(free_clock),
            "free_weight_nodes": ordered(free_weight),
            "fixed_clock_nodes": ordered(set(nodes)-free_clock),
            "fixed_weight_nodes": ordered(set(nodes)-free_weight),
            "selection_rules": rules,
            "source_probes": probes,
            "terminal_gain": g[nodes.index(target)][nodes.index(SOURCE)],
            "terminal_path_derivation": terms,
            "extension_test": extension,
        }
        raw_scalar = snapshot["scalar_geometries"][str(n)]
        raw_map = {i: f"v{i}" if i < n else "b" if i == n else "c" if i == n+1 else "r" for i in range(n+3)}
        for attachment, supplied_edges in sorted(base["receivers"].items()):
            free_nodes = list(base["nodes"]) + ["r"]
            free_relation = set(map(tuple, supplied_edges))
            require("r_star" not in free_nodes, "new receiver leaked into original geometry")
            require(free_relation == {(raw_map[x], raw_map[y]) for x, y in raw_scalar["receiver_orders"][attachment]}, "normalized/raw scalar relations differ")
            require(closure(free_nodes, free_relation) == free_relation, "free relation not closed")
            require({(x, y) for x, y in free_relation if x in nodes and y in nodes} == relation, "native induced order mismatch")
            require(not any(x not in nodes and y in nodes for x, y in free_relation), "helper enters native past")
            fa = make_operator(free_nodes, free_relation)
            fg = invert(fa)
            require([row[:n] for row in fa[:n]] == a, "native A block mismatch")
            require([row[:n] for row in fg[:n]] == g, "native G block mismatch")
            counts["free_geometries"] += 1
            counts["free_inverse_entries"] += len(free_nodes)**2
            counts["free_forbidden_zero_entries"] += certify_inverse(free_nodes, free_relation, fa, fg)
            for source in sources:
                j = free_nodes.index(source)
                for receiver in material:
                    i = free_nodes.index(receiver)
                    require(fg[i][j] == probes[source]["all_positive_receivers"][receiver]["G_receiver_source"], "receiver attachment changed native gain")
                    counts["free_geometry_positive_coefficients_compared"] += 1
            # All fixed prefix points precede all free nodes. They cannot be in
            # an interval between two free points, and their values are zero.
            # Verify the free block for each of the three archived early ideals.
            prefix = sorted(model["fixed_prefix_values"])
            for early in model["early_ideals"].values():
                p_rel = closure(early["nodes"], early["relations"])
                p_rel |= {(x, "p6") for x in early["nodes"]}
                full_relation = free_relation | p_rel | {(p, x) for p in prefix for x in free_nodes}
                full_a = make_operator(prefix + free_nodes, full_relation)
                require([row[len(prefix):] for row in full_a[len(prefix):]] == fa, "early ideal alters free operator")
                counts["zero_prefix_free_block_checks"] += 1
            perm = list(reversed(range(len(free_nodes))))
            perm_nodes = [free_nodes[i] for i in perm]
            perm_a = make_operator(perm_nodes, free_relation)
            perm_g = [[fg[i][j] for j in perm] for i in perm]
            require(perm_a == [[fa[i][j] for j in perm] for i in perm], "matrix relabel/permutation")
            require(multiply(perm_a, perm_g) == identity(len(free_nodes)), "permuted response equation")
            counts["free_matrix_permutations"] += 1
            geometries[f"{name}_r{attachment}"] = {
                "case": name,
                "old_receiver_attachment": attachment,
                "nodes": free_nodes,
                "relations": [list(e) for e in sorted(free_relation)],
                "A": fa,
                "G": fg,
                "source": SOURCE,
                "positive_nodes": ordered(material),
                "selected_nodes": rules,
                "no_new_receiver": True,
                "fixed_prefix_values": model["fixed_prefix_values"],
                "prefix_handling": "unchanged seven zero values; all precede all free nodes; three early ideals checked",
                "material_scope": "b,c,r have no native material assignment; only native v-sites are positive carriers",
            }
    pairwise = []
    terminal_conflicts = []
    for left, right in itertools.combinations(sorted(pasts), 2):
        witness = isomorphism(pasts[left], pasts[right])
        item = {"left": left, "right": right, "isomorphic": witness is not None}
        counts["past_isomorphism_pairs"] += 1
        if witness is not None:
            item["mapping"] = witness
            counts["isomorphic_past_pairs"] += 1
            lt = pasts[left]["rule_membership"]["terminal_including_source"]
            rt = pasts[right]["rule_membership"]["terminal_including_source"]
            if lt != rt:
                terminal_conflicts.append({"left": left, "right": right, "left_terminal": lt, "right_terminal": rt, "mapping": witness})
            for key in ("first_positive_generation", "second_positive_generation"):
                require(pasts[left]["rule_membership"][key] == pasts[right]["rule_membership"][key], "past-local rule isomorphism failure")
        pairwise.append(item)
    require(len(terminal_conflicts) == 2, "expected terminal/source indistinguishability witness absent")
    # N26 source-fixed order/positivity/free-boundary automorphism exchanges the
    # two first-generation sites. Numeric archived w,T values are not colours.
    n26_nodes, n26_relation, _, _ = native_by_case["N26"]
    swap = {x: "v24" if x == "v23" else "v23" if x == "v24" else x for x in n26_nodes}
    require({(swap[x], swap[y]) for x, y in n26_relation} == n26_relation, "N26 twin automorphism failed")
    require({swap[x] for x in material_by_case["N26"]} == material_by_case["N26"], "N26 positive automorphism failed")
    for key in ("free_clock_nodes", "free_weight_nodes"):
        require({swap[x] for x in cases["N26"][key]} == set(cases["N26"][key]), "N26 boundary-mark automorphism failed")
    require([cases[k]["terminal_gain"] for k in ("N23", "N25", "N26")] == [-1, 8, -18], "terminal gains changed")
    require(counts["positive_source_receiver_coefficients"] == 170, "positive coefficient count")
    require(counts["free_inverse_entries"] == 4602, "free matrix entry count")
    require(counts["stationary_preparations"] == 34, "state count")
    require(counts["weight_intervals"] == 862, "weight count")
    report = {
        "schema_version": 1,
        "status": "PASS",
        "scope": "existing positive carrier geometry and exact test-source responses; conditional past-local trigger analysis",
        "input_pins": pins,
        "historical_input_source_commits": {"snapshot": snapshot["source_commit"], "normalized_model": model["source_commit"]},
        "conventions": {
            "equation": "A phi = j",
            "normalized_diagonal": -1,
            "layer_coefficients": list(COEFFICIENTS),
            "G": "inverse(A)",
            "physical_scale": "for B=a A, G_B=G/a; numbers here are normalized",
            "source_role": SOURCE,
            "source_is_external_test_impulse": True,
            "material_mark": "w interval lower bound > 0 in every archived preparation of each finite order",
            "stationary_states_are_not_a_common_retarded_material_history": True,
            "native_device_coupling": "NOT_DERIVED",
        },
        "counts": dict(sorted(counts.items())),
        "cases": cases,
        "original_free_geometries": geometries,
        "past_comparison": {
            "colours": ["positive", "free_clock", "free_weight", "source", "apex"],
            "numeric_weights_and_clocks_are_not_preserved_or_claimed_equal": True,
            "past_candidates": pasts,
            "pairwise_isomorphism_tests": pairwise,
            "terminal_rule_conflicts_on_isomorphic_pasts": terminal_conflicts,
            "N26_first_generation_automorphism": swap,
            "terminal_decidable_from_marked_past": False,
            "first_and_second_generation_past_local": True,
            "past_locality_condition": "source mark and positivity marks must already be locally available; their native retarded production is not established",
            "append_only_stability_condition": "no new predecessor of an old event and no change to old source/positive marks",
            "terminal_stable_under_future_extension": False,
            "first_and_second_generation_old_membership_stable_under_future_extension": True,
            "no_strict_positive_receiver_in_N23": True,
            "no_causal_fallback_from_absence_of_future_event": True,
        },
        "not_claimed": [
            "a native scalar-device coupling from positive weight alone",
            "a common stationary numeric material past across N23,N25,N26",
            "a native solution for the kinematically positive extension point",
            "a strict-future N23 transfer at its source-coincident v21",
            "a universally unique first/second-generation detector",
            "a robust finite-shot classification or a modified native Poisson structure",
        ],
    }
    return report


def serialize(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="recompute and compare registers, without writes")
    args = parser.parse_args()
    report = compute_report()
    outputs = {
        "Traeger_Ergebnisse.json": report,
        "Quellen.json": {"schema_version": 1, "repository": REPOSITORY, "commit": COMMIT, "inputs": report["input_pins"]},
    }
    for name, value in outputs.items():
        expected = serialize(value)
        if args.check:
            require((ROOT/name).read_bytes() == expected, f"register mismatch: {name}")
        else:
            (ROOT/name).write_bytes(expected)
    print(json.dumps({"status": "PASS", "check": args.check, "counts": report["counts"],
                      "terminal_gains": {k: v["terminal_gain"] for k, v in report["cases"].items()}}, sort_keys=True))


if __name__ == "__main__":
    main()
