"""Independent exact control audit from the archived order and matter metadata.

This module does not import the source-response implementation. It reconstructs
the normalized 4D operator from interval cardinalities and verifies its inverse
with integer arithmetic. No dust trajectory or gravitational growth is evolved.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import gzip
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SNAPSHOT = ROOT / "archiv" / "Stationaritaetsdaten.json.gz"
MODEL = ROOT / "eingaben" / "modell.json"
LAYERS = (1, -9, 16, -8)


def retarded_operator(n: int, pairs: list[list[int]]):
    relation = set(map(tuple, pairs))
    nodes = set(range(n))
    assert all(a != b and a in nodes and b in nodes for a, b in relation)
    assert all((a, c) in relation for a, b in relation
               for bb, c in relation if b == bb)
    past = {x: {y for y in nodes if (y, x) in relation} for x in nodes}
    remaining = set(nodes)
    ordered = []
    while remaining:
        ready = sorted(x for x in remaining if not (past[x] & remaining))
        assert ready, "Causal cycle"
        ordered.extend(ready)
        remaining.difference_update(ready)
    matrix = [[0] * n for _ in nodes]
    for x in nodes:
        matrix[x][x] = -1
        for y in past[x]:
            size = sum((y, z) in relation and (z, x) in relation for z in nodes)
            matrix[x][y] = LAYERS[size] if size < len(LAYERS) else 0
    # A=-I+L gives phi_x=sum_y L_xy phi_y-j_x.
    green = [[0] * n for _ in nodes]
    for x in ordered:
        green[x][x] = -1
        for y in past[x]:
            c = matrix[x][y]
            if c:
                for s in nodes:
                    green[x][s] += c * green[y][s]
    for x in nodes:
        for s in nodes:
            assert sum(matrix[x][y] * green[y][s] for y in nodes) == int(x == s)
            assert sum(green[x][y] * matrix[y][s] for y in nodes) == int(x == s)
            if x != s and (s, x) not in relation:
                assert green[x][s] == 0
    return relation, matrix, green


def covariance_negative_control():
    """Intrinsic positive link reweighting need not preserve path covariance."""
    def probability(n, relation, precursor, z):
        weights = {}
        for mask in range(1 << n):
            p = {x for x in range(n) if mask & (1 << x)}
            if any(a not in p for a, b in relation if b in p):
                continue
            maxima = {a for a in p if not any((a, b) in relation for b in p)}
            m = len(maxima)
            baseline = Fraction(1, 2) ** (n - len(p) + m)
            weights[tuple(sorted(p))] = baseline * z ** m
        return weights[tuple(sorted(precursor))] / sum(weights.values())

    trials = []
    for z in (Fraction(1), Fraction(2)):
        abc = (probability(1, set(), {0}, z)
               * probability(2, {(0, 1)}, set(), z))
        acb = (probability(1, set(), set(), z)
               * probability(2, set(), {0}, z))
        trials.append({"z": str(z), "history_a_b_c": str(abc),
                       "history_a_c_b": str(acb), "covariant": abc == acb})
    assert trials[0]["covariant"]
    assert trials[1]["history_a_b_c"] == "2/21"
    assert trials[1]["history_a_c_b"] == "2/27"
    assert not trials[1]["covariant"]
    return {
        "check": "PASS_EXPECTED_COUNTEREXAMPLE",
        "final_order": "a precedes b; c incomparable with both",
        "rule": "normalize p0(C,P)*z^maximal_precursor_count in each parent",
        "p0": "transitive percolation p=1/2",
        "trials": trials,
        "conclusion": "Positive intrinsic past-dependent weighting and normalization do not suffice for discrete general covariance.",
        "reference": "Rideout-Sorkin, Phys.Rev.D61(2000)024002; arXiv:gr-qc/9904062; example independently derived.",
    }


def rational_solve(matrix, rhs):
    """Small independent Gauss-Jordan elimination of the target system."""
    nc = len(matrix[0])
    work = [[Fraction(v) for v in row] + [Fraction(b)]
            for row, b in zip(matrix, rhs, strict=True)]
    pivots = []
    for col in range(nc):
        k = len(pivots)
        pivot = next((i for i in range(k, len(work)) if work[i][col]), None)
        if pivot is None:
            continue
        work[k], work[pivot] = work[pivot], work[k]
        divisor = work[k][col]
        work[k] = [v / divisor for v in work[k]]
        for i in range(len(work)):
            if i != k and work[i][col]:
                factor = work[i][col]
                work[i] = [v - factor * w for v, w in zip(work[i], work[k], strict=True)]
        pivots.append(col)
    consistent = not any(not any(row[:-1]) and row[-1] for row in work)
    solution = [Fraction(0)] * nc
    if consistent:
        for i, col in enumerate(pivots):
            solution[col] = work[i][-1]
        assert all(sum(v * q for v, q in zip(row, solution, strict=True)) == b
                   for row, b in zip(matrix, rhs, strict=True))
    return {"rank": len(pivots),
            "augmented_rank": len(pivots) + int(not consistent),
            "solvable": consistent,
            "free_parameters_if_solvable": nc - len(pivots) if consistent else None,
            "solution": solution if consistent else None}


def run():
    raw = SNAPSHOT.read_bytes()
    snapshot = json.loads(gzip.decompress(raw))
    model_raw = MODEL.read_bytes()
    model = json.loads(model_raw)
    assert model["normalized_diagonal"] == -1
    assert tuple(model["coefficients"]) == LAYERS
    assert model["source_sites"] == [f"v{s}" for s in snapshot["sites"]]
    assert model["targets"] == {s: "1" for s in ("v6", "v11", "v13", "v22", "b", "c", "r")}
    assert model["diagnostic_relaxation"]["remove_target"] == "v11"
    assert set(model["fixed_prefix_values"].values()) <= {"0", 0}
    geometries = []
    receiver_certificates = []
    control_matrices = {}
    total_late_entries = 0

    for old_n in (23, 25, 26):
        data = snapshot["scalar_geometries"][str(old_n)]
        named_base = model["bases"][f"N{old_n}"]
        names = [f"v{s}" for s in range(old_n)] + ["b", "c", "r"]
        assert named_base["nodes"] == names[:-1]
        n = data["n"] + 1
        receiver = n - 1
        assert n == old_n + 3
        records = {}
        for attachment in (11, 13):
            assert set(map(tuple, named_base["receivers"][str(attachment)])) == {
                (names[a], names[b]) for a, b in data["receiver_orders"][str(attachment)]}
            relation, matrix, green = retarded_operator(
                n, data["receiver_orders"][str(attachment)])
            late = list(range(23, old_n))
            unreachable = [s for s in late if s != receiver
                           and (s, receiver) not in relation]
            incomparable = [s for s in late if (s, receiver) not in relation
                            and (receiver, s) not in relation]
            late_entries = {str(s): green[receiver][s] for s in late}
            assert unreachable == late == incomparable
            assert all(v == 0 for v in late_entries.values())
            total_late_entries += len(late)
            row = {
                "background_n": old_n,
                "attachment": attachment,
                "receiver": receiver,
                "late_archived_matter_sites": late,
                "incomparable_with_receiver": incomparable,
                "receiver_green_entries_from_late_matter": late_entries,
                "scalar_helper_sites": [old_n, old_n + 1],
                "scalar_helper_matter_metadata": "NOT_PRESENT",
                "receiver_green_entries_from_scalar_helpers": {
                    str(s): green[receiver][s] for s in (old_n, old_n + 1)},
                "inverse_identity_both_sides": "PASS",
                "causal_support": "PASS",
            }
            geometries.append(row)
            records[attachment] = (relation, matrix, green)
            control_matrices[(old_n, attachment)] = green

        # The two attachments leave their common scalar past unchanged.
        _, a, _ = records[11]
        _, b, _ = records[13]
        assert [row[:-1] for row in a[:-1]] == [row[:-1] for row in b[:-1]]
        difference = {str(s): a[receiver][s] - b[receiver][s]
                      for s in range(receiver) if a[receiver][s] != b[receiver][s]}
        assert difference == {"6": -25, "11": 1, "13": -1}
        receiver_certificates.append({
            "background_n": old_n,
            "common_past_operator": "IDENTICAL",
            "receiver_row_11_minus_13": difference,
            "exact_identity": "phi_r11-phi_r13 = -25*phi_6+phi_11-phi_13-j_r11+j_r13",
            "fixed_old_fields": {"6": 1, "11": 1, "13": 1},
            "fixed_receiver_sources": {"11": 0, "13": 0},
            "required_receiver_difference": 0,
            "forced_receiver_difference": -25,
            "equal_receiver_targets_possible_with_same_common_past": False,
            "scope": "Any identical source/history on the common past, independently of source-site count.",
        })

    # Solve independently the six target systems and their common-source stack.
    source_sites = snapshot["sites"]
    target_diagnostics = {}
    for remove in (None, 11):
        all_rows, all_rhs = [], []
        individual = []
        for (old_n, attachment), green in sorted(control_matrices.items()):
            targets = [6, 11, 13, 22, old_n, old_n + 1, old_n + 2]
            if remove is not None:
                targets.remove(remove)
            rows = [[green[t][s] for s in source_sites] for t in targets]
            rhs = [1] * len(targets)
            answer = rational_solve(rows, rhs)
            assert answer["solvable"]
            individual.append({"background_n": old_n, "attachment": attachment,
                               "rank": answer["rank"], "solvable": answer["solvable"]})
            all_rows.extend(rows)
            all_rhs.extend(rhs)
        common = rational_solve(all_rows, all_rhs)
        solution = common.pop("solution")
        result = {"individual_geometries": individual, "common_source": common}
        if remove is None:
            assert common["rank"] == 7 and common["augmented_rank"] == 8
            assert not common["solvable"]
            target_diagnostics["strict"] = result
        else:
            assert common["rank"] == 7 and common["augmented_rank"] == 7
            assert common["solvable"] and common["free_parameters_if_solvable"] == 11
            values_at_released_site = []
            for green in control_matrices.values():
                value = sum(green[11][s] * q for s, q in zip(source_sites, solution, strict=True))
                assert value == 26
                values_at_released_site.append(str(value))
            common["one_source_vector"] = {f"v{s}": str(q)
                                            for s, q in zip(source_sites, solution, strict=True)}
            common["released_phi_v11_all_six_geometries"] = values_at_released_site
            common["source_bounds_or_sign_constraints"] = "NOT_IMPOSED; signed scalar test source"
            common["interpretation"] = "Diagnostic only; original target phi_v11=1 has been removed."
            target_diagnostics["remove_only_phi_v11_target"] = result

    # Matter archive is metadata only; do not confuse these stationary snapshots
    # with one retarded evolution retaining all old density/clock values.
    material = []
    stationary_changes = []
    state_late_entries = 0
    for name, state in sorted(snapshot["states"].items()):
        old_n = state["n"]
        weights = [tuple(map(Fraction, interval)) for interval in state["w"]]
        positive = [s for s, (lo, hi) in enumerate(weights) if lo > 0]
        assert set(snapshot["sites"]) == set(positive[:]) - {0} - set(range(23, old_n))
        if old_n == 23:
            continue
        late = list(range(23, old_n))
        assert all(weights[s][0] > 0 for s in late)
        zero_responses = {}
        for attachment in (11, 13):
            green = control_matrices[(old_n, attachment)]
            receiver = old_n + 2
            zero_responses[str(attachment)] = {
                str(s): green[receiver][s] for s in late}
            assert all(v == 0 for v in zero_responses[str(attachment)].values())
            state_late_entries += len(late)
        material.append({"state": name,
                         "positive_late_sites": late,
                         "strictly_positive_interval_lower_bounds": True,
                         "receiver_responses_from_late_sources": zero_responses})

        mass = name.split("_")[1]
        base = snapshot["states"]["N23_" + mass]
        disjoint = []
        for s, old_interval in enumerate(base["w"]):
            a, b = map(Fraction, old_interval)
            c, d = weights[s]
            if b < c or d < a:
                disjoint.append(s)
        assert disjoint == [4, 5, 6, 16, 18, 19, 21]
        stationary_changes.append({"state": name,
                                   "old_density_intervals_disjoint_from_N23_same_mass": disjoint})

    assert len(material) == 32
    assert total_late_entries == 10
    assert state_late_entries == 160
    return {
        "schema": "retarded_control_independent_audit_v1",
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "named_model_sha256": hashlib.sha256(model_raw).hexdigest(),
        "named_model_matches_raw_archive": True,
        "operator": "A=-I+layers(1,-9,16,-8); ordinary counting measure; A*phi=j",
        "independent_of_main_solver": True,
        "arithmetic": "exact integers and rational numbers",
        "scope": "Fixed scalar probe geometries; archived dust is positivity metadata, not an evolved solution.",
        "audit_execution": "PASS",
        "strict_equal_receiver_target_contract": "FAIL_BY_EXACT_IDENTITY",
        "late_material_actuation_of_existing_receivers": "FAIL_CAUSAL_REACHABILITY",
        "scalar_helper_material_source_status": "HOLD_MISSING_MATERIAL_RECORD",
        "geometries": geometries,
        "receiver_certificates": receiver_certificates,
        "target_diagnostics": target_diagnostics,
        "old_source_materiality": {
            "source_site_count": len(source_sites),
            "archived_state_count": len(snapshot["states"]),
            "all_18_sources_have_strictly_positive_lower_weight_bound_in_all_34_states": True,
            "source_sites": [f"v{s}" for s in source_sites],
            "physical_source_strengths_derived_from_dust_action": False,
        },
        "late_matter_metadata": {
            "continuation_state_count": len(material),
            "distinct_geometry_source_receiver_zero_entries": total_late_entries,
            "state_source_receiver_zero_entries": state_late_entries,
            "states": material,
        },
        "stationary_archive_warning": {
            "positivity_marker_agrees_on_old_sites": True,
            "old_density_values_are_not_a_shared_retarded_history": True,
            "numeric_archived_density_used_for_commands": False,
            "states": stationary_changes,
        },
        "prefix_extension_scope": "The solution identity and unreachable-source certificates survive the specified ordinal past prefix with fixed zero fields and unchanged induced base order; this audit does not claim to enumerate the 32 prefixes.",
        "csg_covariance_negative_control": covariance_negative_control(),
        "physical_checkpoints": {"P3": "HOLD", "pilot_radii": "NOT_RUN", "P3_checkpoints": "NOT_RUN"},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", type=Path, help="Write this audit as JSON")
    args = parser.parse_args()
    result = run()
    output = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    if args.write:
        args.write.write_text(output, encoding="utf-8")
    print(json.dumps({
        "audit_execution": result["audit_execution"],
        "strict_targets": result["strict_equal_receiver_target_contract"],
        "late_material_reachability": result["late_material_actuation_of_existing_receivers"],
        "continuation_states": result["late_matter_metadata"]["continuation_state_count"],
        "exact_zero_entries": result["late_matter_metadata"]["state_source_receiver_zero_entries"],
        "csg_counterexample": result["csg_covariance_negative_control"]["check"],
    }, ensure_ascii=False, indent=2))
