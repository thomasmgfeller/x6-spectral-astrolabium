#!/usr/bin/env python3
"""Independent closed-form A/G -> Q/P audit of the existing control records.

No gate implementation is imported. The default and --check are read-only.
--write regenerates only this directory's deterministic Gegenrechnung.json.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STUDY = ROOT.parent
SOURCE = "v21"
COEFFICIENTS = (1, -9, 16, -8)
INPUT_PINS = {
    "audit_traeger/Traeger_Ergebnisse.json": {
        "bytes": 442239,
        "sha256": "8bb970a331535594fe4b5a2148a509e317c19afc226efc8c3b84e593340d1bd0",
    },
    "Kanonische_Traegerkontrolle.json": {
        "bytes": 1052365,
        "sha256": "d65a2deb651affa824511e3a2d6ffec0bbea2c1600a5ea5fc17937d2501b9e82",
    },
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def multiply(left, right):
    return [[sum(x*y for x, y in zip(row, col)) for col in transpose(right)] for row in left]


def unit(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def inverse(matrix):
    """Rational Gauss-Jordan; no use of either gate implementation."""
    n = len(matrix)
    work = [[Fraction(x) for x in row] + [Fraction(i == j) for j in range(n)]
            for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = next(row for row in range(col, n) if work[row][col])
        work[col], work[pivot] = work[pivot], work[col]
        divisor = work[col][col]
        work[col] = [x/divisor for x in work[col]]
        for row in range(n):
            if row != col and work[row][col]:
                factor = work[row][col]
                work[row] = [x-factor*y for x, y in zip(work[row], work[col])]
    result = [row[n:] for row in work]
    require(all(x.denominator == 1 for row in result for x in row), "inverse is not integral")
    result = [[int(x) for x in row] for row in result]
    require(multiply(matrix, result) == unit(n), "left inverse identity failed")
    require(multiply(result, matrix) == unit(n), "right inverse identity failed")
    return result


def operator(nodes, relation):
    ids = {x: i for i, x in enumerate(nodes)}
    result = [[-int(i == j) for j in range(len(nodes))] for i in range(len(nodes))]
    for lower, upper in relation:
        intervals = sum((lower, z) in relation and (z, upper) in relation for z in nodes)
        result[ids[upper]][ids[lower]] = COEFFICIENTS[intervals] if intervals < 4 else 0
    return result


def matrix_digest(matrix):
    return sha256(json.dumps(matrix, separators=(",", ":")).encode()).hexdigest()


def sparse(modes, row):
    return {x: v for x, v in zip(modes, row) if v}


def analytical_maps(nodes, green, source, receiver, transmit=True, listen=True,
                    read_before_send=False):
    """Closed form, including the collision correction at source == receiver."""
    n = len(nodes)
    s, r = nodes.index(source), nodes.index(receiver)
    q_map = unit(n+2)
    for i in range(n):
        q_map[i][:n] = [-x for x in green[i]]
        q_map[i][n] = green[i][s] if transmit else 0
    if listen:
        q_map[n+1][:n] = [-x for x in green[r]]
        q_map[n+1][n] = green[r][s] if transmit and not (read_before_send and source == receiver) else 0
    p_map = transpose(inverse(q_map))
    require(multiply(q_map, transpose(p_map)) == unit(n+2), "symplectic block identity")
    return q_map, p_map


def reference_weights(n):
    # Integer fourfold variances: field pairs (1/2,1/2), probes (1,1/4).
    return [2]*n + [4, 4], [2]*n + [1, 1]


def predicted_statistics(modes, q_map, p_map):
    wq, wp = reference_weights(len(modes)-2)
    gain = q_map[-1][-2]
    variance = Fraction(sum(v*v*w for v, w in zip(q_map[-1], wq)), 4)
    return {
        "pointer_row": sparse(modes, q_map[-1]),
        "unit_source_mean": gain,
        "negative_source_mean": -gain,
        "active_zero_source_mean": 0,
        "pointer_variance": str(variance),
        "sender_momentum_variance": str(Fraction(sum(v*v*w for v, w in zip(p_map[-2], wp)), 4)),
        "pointer_momentum_variance": str(Fraction(sum(v*v*w for v, w in zip(p_map[-1], wp)), 4)),
        "squared_unit_mean_to_variance": str(Fraction(gain*gain)/variance),
        "q_map_sha256": matrix_digest(q_map),
        "p_map_sha256": matrix_digest(p_map),
    }


def load_inputs():
    records, values = [], {}
    for path, expected in sorted(INPUT_PINS.items()):
        raw = (STUDY/path).read_bytes()
        actual = {"bytes": len(raw), "sha256": sha256(raw).hexdigest()}
        require(actual == expected, f"input pin mismatch: {path}")
        records.append({"path_from_study_root": path, **actual})
        values[path] = json.loads(raw)
    return values["audit_traeger/Traeger_Ergebnisse.json"], values["Kanonische_Traegerkontrolle.json"], records


def check_statistics(record, modes, q_map, p_map):
    predicted = predicted_statistics(modes, q_map, p_map)
    require(record == predicted, "statistics or full map digest mismatch")
    return predicted


def covariance_check(full, modes, q_map, p_map, receiver):
    n = len(modes)-2
    require(full["modes"] == modes, "stored mode order")
    require(full["q_map"] == q_map and full["p_map"] == p_map, "stored complete maps")
    wq, wp = reference_weights(n)
    require(all(a*b == 4 for a, b in zip(wq, wp)), "initial pure reference state")
    qq4 = multiply([[x*w for x, w in zip(row, wq)] for row in q_map], transpose(q_map))
    pp4 = multiply([[x*w for x, w in zip(row, wp)] for row in p_map], transpose(p_map))
    require(full["four_times_covariance_QQ"] == qq4, "stored QQ matrix")
    require(full["four_times_covariance_PP"] == pp4, "stored PP matrix")
    require(multiply(qq4, pp4) == [[4*int(i == j) for j in range(n+2)] for i in range(n+2)],
            "full Gaussian purity identity")
    require(full["covariance_QP"] == "EXACT_ZERO", "QP record")
    require(full["covariance_rank"] == 2*(n+2), "full covariance rank")
    require(full["receiver_final_momentum"] == sparse(modes, p_map[modes.index(receiver)]), "receiver momentum row")
    require(full["sender_final_momentum"] == sparse(modes, p_map[-2]), "sender momentum row")
    # Invertibility was checked above; positive diagonal weights give positive
    # definite Gram matrices. Block-diagonal canonical maps preserve QP=0.
    return {
        "status": "PASS",
        "four_times_QQ_sha256": matrix_digest(qq4),
        "four_times_PP_sha256": matrix_digest(pp4),
        "purity_identity": "(4 Sigma_QQ)(4 Sigma_PP) = 4 I",
        "covariance_QP": "EXACT_ZERO",
        "covariance_rank": 2*(n+2),
        "positive_definiteness": "positive reference weights and invertible Gram factors",
        "receiver_final_momentum": sparse(modes, p_map[modes.index(receiver)]),
        "sender_final_momentum": sparse(modes, p_map[-2]),
    }


def compute_report():
    geometry, canonical, pins = load_inputs()
    require(geometry["status"] == "PASS", "geometry status")
    require(canonical["status"] == "PASS_AS_CONDITIONAL_ADDITIONAL_APPARATUS", "canonical status")
    require(canonical["geometry_reference_sha256"] == INPUT_PINS["audit_traeger/Traeger_Ergebnisse.json"]["sha256"],
            "geometry reference pin")
    require(canonical["physical_material_transfer"] == "NOT_DERIVED", "physical scope changed")
    require(canonical["classification"] == "NOT_ESTABLISHED", "classification scope changed")
    require(canonical["P3"] == "HOLD" and canonical["pilot_radii"] == "8 NOT_RUN"
            and canonical["P3_checkpoints"] == "60 NOT_RUN", "scope gates changed")
    counts = {
        "geometries": 0,
        "distinct_geometry_position_entries": 0,
        "positive_receiver_cases": 0,
        "analytic_maps": 0,
        "ordinary_arm_maps": 0,
        "late_control_maps": 0,
        "full_covariance_checks": 0,
        "coincident_read_first_zero": 0,
        "strict_future_receiver_cases": 0,
        "true_late_controls": 0,
    }
    reports = {}
    for key, case in sorted(canonical["cases"].items()):
        ref = geometry["original_free_geometries"][key]
        nodes, green = ref["nodes"], ref["G"]
        relation = set(map(tuple, ref["relations"]))
        n = len(nodes)
        require(operator(nodes, relation) == ref["A"], "original operator from intervals")
        require(multiply(ref["A"], green) == unit(n) and multiply(green, ref["A"]) == unit(n), "input inverse")
        require(case["source"] == SOURCE, "common source changed")
        require(case["field_pairs"] == n and case["total_canonical_pairs"] == n+2
                and case["phase_dimension"] == 2*(n+2), "phase dimension")
        require(case["selection"] == ref["selected_nodes"], "generation selection mismatch")
        selected = ref["selected_nodes"]
        receiver_set = set().union(*(set(selected[r]) for r in
                                   ("terminal_including_source", "first_positive_generation", "second_positive_generation")))
        require(receiver_set == set(case["cases"]), "selected receiver inventory")
        modes = nodes + ["probe_A", "probe_D"]
        receiver_reports = {}
        for receiver, record in sorted(case["cases"].items()):
            require(receiver in ref["positive_nodes"] and record["is_positive_material_mark"], "positive mark")
            require(record["coincident_source"] == (receiver == SOURCE), "coincident flag")
            require(record["native_coupled_matter_equations"] == "NOT_SOLVED_BY_THIS_ADDITIONAL_APPARATUS", "native scope")
            expected_roles = [r for r in selected if r in
                              ("terminal_including_source", "first_positive_generation", "second_positive_generation")
                              and receiver in selected[r]]
            require(set(record["receiver_roles"]) == set(expected_roles), "receiver roles")
            specs = {
                "on": (SOURCE, receiver, True, True, False),
                "off": (SOURCE, receiver, False, True, False),
                "disconnected": (SOURCE, receiver, True, False, False),
                "reversed": (receiver, SOURCE, True, True, False),
                "reversed_off": (receiver, SOURCE, False, True, False),
                "read_before_send": (SOURCE, receiver, True, True, True),
            }
            arm_reports, maps = {}, {}
            for arm, args in specs.items():
                q_map, p_map = analytical_maps(nodes, green, *args)
                arm_reports[arm] = check_statistics(record["arms"][arm], modes, q_map, p_map)
                maps[arm] = (q_map, p_map)
                counts["analytic_maps"] += 1
                counts["ordinary_arm_maps"] += 1
                if arm == "on":
                    covariance = covariance_check(record["full_on_state"], modes, q_map, p_map, receiver)
                    counts["full_covariance_checks"] += 1
            require(arm_reports["disconnected"]["pointer_row"] == {"probe_D": 1}, "disconnected pointer")
            require(Fraction(arm_reports["on"]["pointer_variance"]) ==
                    Fraction(arm_reports["off"]["pointer_variance"]) + arm_reports["on"]["unit_source_mean"]**2,
                    "source variance increment")
            if receiver == SOURCE:
                require(arm_reports["on"]["unit_source_mean"] == -1, "coincident send first")
                require(arm_reports["read_before_send"]["unit_source_mean"] == 0, "coincident read first")
                require(arm_reports["read_before_send"]["pointer_row"] == arm_reports["off"]["pointer_row"], "coincident saved pointer")
                require(maps["on"] != maps["read_before_send"], "collision must distinguish full maps")
                require(arm_reports["reversed"]["unit_source_mean"] == -1, "reversed coincident roles")
                counts["coincident_read_first_zero"] += 1
            else:
                require((SOURCE, receiver) in relation, "receiver not in strict future")
                require(arm_reports["reversed"]["unit_source_mean"] == 0, "reverse causality")
                require(arm_reports["reversed"]["pointer_row"] == arm_reports["reversed_off"]["pointer_row"], "reverse null")
                require(maps["on"] == maps["read_before_send"], "distinct events local priority")
                counts["strict_future_receiver_cases"] += 1
            tail = "control_after_read"
            past = {receiver} | {x for x, y in relation if y == receiver}
            tail_nodes = nodes + [tail]
            tail_relation = relation | {(x, tail) for x in past}
            tail_a = operator(tail_nodes, tail_relation)
            tail_g = inverse(tail_a)
            require([row[:-1] for row in tail_a[:-1]] == ref["A"], "late extension changed old operator")
            require([row[:-1] for row in tail_g[:-1]] == green, "late extension changed old inverse")
            require(all(row[-1] == 0 for row in tail_g[:-1]), "late inverse has backward response")
            q_map, p_map = analytical_maps(tail_nodes, tail_g, tail, receiver)
            late = check_statistics(record["late_source_after_saved_read"],
                                    tail_nodes + ["probe_A", "probe_D"], q_map, p_map)
            require(q_map[-1][-2] == 0 and q_map[-1][n] == 0, "saved pointer receives late source/noise")
            require(late["pointer_row"] == arm_reports["off"]["pointer_row"], "late control saved pointer")
            require(late["pointer_variance"] == arm_reports["off"]["pointer_variance"], "late control variance")
            counts["analytic_maps"] += 1
            counts["late_control_maps"] += 1
            counts["true_late_controls"] += 1
            counts["positive_receiver_cases"] += 1
            receiver_reports[receiver] = {
                "positive_material_mark": True,
                "coincident_source": receiver == SOURCE,
                "receiver_roles": sorted(expected_roles),
                "arms": arm_reports,
                "full_on_covariance": covariance,
                "true_late_control": {
                    "new_node": tail,
                    "strict_future_of_receiver": True,
                    "past": sorted(past),
                    "old_A_and_G_preserved": True,
                    "native_positive_birth_claim": False,
                    "statistics": late,
                },
            }
        terminal, = selected["terminal_including_source"]
        require(case["terminal_record"] == receiver_reports[terminal]["arms"]["on"], "terminal record mismatch")
        reports[key] = {
            "field_pairs": n,
            "total_canonical_pairs": n+2,
            "phase_dimension": 2*(n+2),
            "selection": selected,
            "terminal_record": receiver_reports[terminal]["arms"]["on"],
            "receivers": receiver_reports,
        }
        counts["geometries"] += 1
        counts["distinct_geometry_position_entries"] += n*n
    expected_counts = {
        "geometries": 6, "distinct_geometry_position_entries": 4602,
        "positive_receiver_cases": 12, "analytic_maps": 84,
        "ordinary_arm_maps": 72, "late_control_maps": 12,
        "full_covariance_checks": 12, "coincident_read_first_zero": 2,
        "strict_future_receiver_cases": 10, "true_late_controls": 12,
    }
    require(counts == expected_counts, "independent audit counts changed")
    source_counts = {
        "geometries": counts["geometries"],
        "position_coefficients": counts["distinct_geometry_position_entries"],
        "momentum_coefficients": counts["distinct_geometry_position_entries"],
        "positive_receiver_cases": counts["positive_receiver_cases"],
        "coincident_receiver_cases": counts["coincident_read_first_zero"],
        "strict_future_receiver_cases": counts["strict_future_receiver_cases"],
        "symplectic_circuits": counts["geometries"] + counts["ordinary_arm_maps"]*2 + counts["true_late_controls"]*4,
        "full_covariance_certificates": counts["geometries"] + counts["ordinary_arm_maps"]*2 + counts["true_late_controls"]*4,
        "alternative_order_comparisons": counts["ordinary_arm_maps"] + counts["true_late_controls"]*2,
        "true_late_source_controls": counts["true_late_controls"],
    }
    require(canonical["counts"] == source_counts, "declared source count arithmetic")
    expected_terminal = {"N23": (-1, "273703"), "N25": (8, "19690931/2"), "N26": (-18, "32671745/2")}
    for kind, (gain, variance) in expected_terminal.items():
        left, right = reports[kind+"_r11"], reports[kind+"_r13"]
        require(left["terminal_record"]["unit_source_mean"] == gain and left["terminal_record"]["pointer_variance"] == variance,
                "terminal gain/variance")
        for receiver in left["receivers"]:
            for arm in left["receivers"][receiver]["arms"]:
                for field in ("pointer_row", "unit_source_mean", "pointer_variance"):
                    require(left["receivers"][receiver]["arms"][arm][field] ==
                            right["receivers"][receiver]["arms"][arm][field], "attachment independence")
    return {
        "schema_version": 1,
        "status": "PASS_INDEPENDENT_ANALYTIC_REVIEW",
        "source_commit": canonical["source_commit"],
        "input_pins": pins,
        "method": {
            "root_gate_implementation_imported": False,
            "geometry_audit_code_imported": False,
            "Q_field": "-G",
            "Q_field_source": "G[:,s] when transmitting",
            "Q_pointer_field": "-G[r,:] when listening",
            "Q_pointer_source": "G[r,s], except 0 for read-before-send at s=r",
            "P_map": "inverse(Q_map).T via rational Gauss-Jordan",
            "initial_fourfold_field_variances": [2, 2],
            "initial_fourfold_probe_variances": [4, 1],
            "full_root_circuit_suite_rerun": False,
            "scope": "persisted independent review of existing records, not a new model study",
        },
        "counts": counts,
        "source_declared_counts_arithmetically_confirmed": source_counts,
        "cases": reports,
        "physical_material_transfer": "NOT_DERIVED",
        "classification": "NOT_ESTABLISHED",
        "P3": "HOLD",
        "pilot_radii": "8 NOT_RUN",
        "P3_checkpoints": "60 NOT_RUN",
    }


def encoded(report):
    return (json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="recompute and compare without writes (default)")
    mode.add_argument("--write", action="store_true", help="regenerate this audit's deterministic register")
    args = parser.parse_args()
    report = compute_report()
    target = ROOT/"Gegenrechnung.json"
    data = encoded(report)
    if args.write:
        target.write_bytes(data)
    else:
        require(target.read_bytes() == data, "Gegenrechnung.json differs from independent recomputation")
    print(json.dumps({"status": report["status"], "read_only": not args.write,
                      "counts": report["counts"]}, sort_keys=True))


if __name__ == "__main__":
    main()
