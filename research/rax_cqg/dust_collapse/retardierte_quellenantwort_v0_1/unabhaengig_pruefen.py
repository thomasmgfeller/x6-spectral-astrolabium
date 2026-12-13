#!/usr/bin/env python3
"""Independent exact audit of the normalized retarded source experiment.

This file deliberately imports neither the main assembler nor its solver.
The order is recovered by graph searches, interval sizes by set intersections,
and linear systems by generic Fraction Gauss-Jordan elimination.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import random


COEFFICIENTS = (1, -9, 16, -8)


def strict_future(nodes, edges):
    """Return strict future sets; reject loops, unknown nodes, and cycles."""
    allowed = set(nodes)
    if len(allowed) != len(nodes):
        raise ValueError("Duplicate node labels")
    adjacency = {x: set() for x in nodes}
    for before, after in edges:
        if before not in allowed or after not in allowed or before == after:
            raise ValueError("Invalid relation")
        adjacency[before].add(after)
    future = {}
    for origin in nodes:
        visited = set()
        todo = list(adjacency[origin])
        while todo:
            item = todo.pop()
            if item == origin:
                raise ValueError("Causal cycle")
            if item not in visited:
                visited.add(item)
                todo.extend(adjacency[item] - visited)
        future[origin] = visited
    return future


def assemble(nodes, edges, boundary):
    """Construct A and its boundary-row replacement directly from order."""
    future = strict_future(nodes, edges)
    past = {x: {y for y in nodes if x in future[y]} for x in nodes}
    initial = set(boundary)
    if not initial <= set(nodes):
        raise ValueError("Unknown boundary node")
    if any(not past[x] <= initial for x in initial):
        raise ValueError("Boundary is not an initial ideal")
    matrix = []
    for x in nodes:
        row = []
        for y in nodes:
            if x == y:
                value = 1 if x in initial else -1
            elif x in initial or y not in past[x]:
                value = 0
            else:
                interval_size = len(future[y] & past[x])
                value = COEFFICIENTS[interval_size] if interval_size < 4 else 0
            row.append(Fraction(value))
        matrix.append(row)
    return matrix, future


def solve_multiple(matrix, right):
    """Generic Gauss-Jordan elimination, without using triangularity."""
    size = len(matrix)
    if len(right) != size or any(len(row) != size for row in matrix):
        raise ValueError("Invalid linear-system shape")
    columns = len(right[0])
    if any(len(row) != columns for row in right):
        raise ValueError("Ragged right-hand side")
    work = [list(map(Fraction, row)) + list(map(Fraction, rhs))
            for row, rhs in zip(matrix, right)]
    for col in range(size):
        pivot = next((r for r in range(col, size) if work[r][col]), None)
        if pivot is None:
            raise ValueError("Singular boundary problem")
        work[col], work[pivot] = work[pivot], work[col]
        divisor = work[col][col]
        work[col] = [item / divisor for item in work[col]]
        for row in range(size):
            if row == col or not work[row][col]:
                continue
            factor = work[row][col]
            work[row] = [a - factor * b for a, b in zip(work[row], work[col])]
    result = [row[size:] for row in work]
    for row in range(size):
        for col in range(columns):
            residual = sum(matrix[row][k] * result[k][col] for k in range(size))
            if residual != right[row][col]:
                raise AssertionError("Exact inverse residual")
    return result


def invert(matrix):
    size = len(matrix)
    return solve_multiple(matrix, [[Fraction(i == j) for j in range(size)]
                                   for i in range(size)])


def feasibility(matrix, target, labels=None):
    """Give exact ranks and either a solution or a left-null obstruction."""
    if not matrix or len(matrix) != len(target):
        raise ValueError("Empty or mismatched target system")
    rows, cols = len(matrix), len(matrix[0])
    original = [list(map(Fraction, row)) for row in matrix]
    rhs = list(map(Fraction, target))
    work = [row[:] + [value] for row, value in zip(original, rhs)]
    transport = [[Fraction(i == j) for j in range(rows)] for i in range(rows)]
    pivots = []
    next_row = 0
    for col in range(cols):
        found = next((r for r in range(next_row, rows) if work[r][col]), None)
        if found is None:
            continue
        work[next_row], work[found] = work[found], work[next_row]
        transport[next_row], transport[found] = transport[found], transport[next_row]
        divisor = work[next_row][col]
        work[next_row] = [x / divisor for x in work[next_row]]
        transport[next_row] = [x / divisor for x in transport[next_row]]
        for row in range(rows):
            if row == next_row or not work[row][col]:
                continue
            factor = work[row][col]
            work[row] = [a - factor * b for a, b in zip(work[row], work[next_row])]
            transport[row] = [a - factor * b for a, b in
                              zip(transport[row], transport[next_row])]
        pivots.append(col)
        next_row += 1
        if next_row == rows:
            break
    bad = next((i for i, row in enumerate(work) if not any(row[:cols]) and row[-1]), None)
    result = {"equations": rows, "unknowns": cols,
              "rank": len(pivots), "augmented_rank": len(pivots) + int(bad is not None),
              "solvable": bad is None, "nullity": cols - len(pivots)}
    if bad is None:
        solution = [Fraction(0) for _ in range(cols)]
        for row, col in enumerate(pivots):
            solution[col] = work[row][-1]
        assert all(sum(a * x for a, x in zip(row, solution)) == value
                   for row, value in zip(original, rhs))
        result["particular_solution"] = [str(x) for x in solution]
    else:
        witness = transport[bad]
        assert all(sum(witness[r] * original[r][c] for r in range(rows)) == 0
                   for c in range(cols))
        contradiction = sum(x * y for x, y in zip(witness, rhs))
        assert contradiction != 0
        result["left_null_witness"] = [
            {"row": i, "label": labels[i] if labels is not None else str(i),
             "coefficient": str(value)}
            for i, value in enumerate(witness) if value
        ]
        result["contradiction_rhs"] = str(contradiction)
    return result


def digest(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    return hashlib.sha256(raw).hexdigest()


def fraction_matrix(matrix):
    return [[str(x) for x in row] for row in matrix]


def enumerate_prefixes(model):
    """Enumerate the downsets directly, not from a supplied prefix list."""
    result = []
    for kind, ideal in model["early_ideals"].items():
        nodes = ideal["nodes"]
        future = strict_future(nodes, ideal["relations"])
        for mask in range(1 << len(nodes)):
            chosen = {x for i, x in enumerate(nodes) if mask & (1 << i)}
            if any(x in chosen and y not in chosen
                   for y in nodes for x in future[y]):
                continue
            edges = ideal["relations"] + [[x, "p6"] for x in chosen]
            result.append((f"k{kind}/m{mask}", edges))
    return result


def check_covariance(nodes, edges, boundary, matrix, inverse, seed):
    """Rename events and scramble their storage order before rebuilding."""
    rng = random.Random(seed)
    shuffled = nodes[:]
    rng.shuffle(shuffled)
    names = {node: f"renamed_{len(nodes) - i:03d}" for i, node in enumerate(nodes)}
    renamed_nodes = [names[x] for x in shuffled]
    renamed_edges = [[names[x], names[y]] for x, y in reversed(edges)]
    renamed_boundary = [names[x] for x in boundary]
    other, _ = assemble(renamed_nodes, renamed_edges, renamed_boundary)
    positions = {x: i for i, x in enumerate(nodes)}
    for i, x in enumerate(shuffled):
        for j, y in enumerate(shuffled):
            assert other[i][j] == matrix[positions[x]][positions[y]]
    # Solve anew after the permutation; merely comparing the matrix is insufficient.
    other_inverse = invert(other)
    for i, x in enumerate(shuffled):
        for j, y in enumerate(shuffled):
            assert other_inverse[i][j] == inverse[positions[x]][positions[y]]


def make_target_system(cases, targets, excluded=None):
    equations, values, labels = [], [], []
    for case in cases:
        for event, value in targets.items():
            if event == excluded:
                continue
            equations.append(case["response_fractions"][event])
            values.append(Fraction(value))
            labels.append(case["id"] + ":" + event)
    return equations, values, labels


def audit(model):
    if model["schema_version"] != 1 or model["dimension"] != 4:
        raise ValueError("Unsupported model")
    if model["normalized_diagonal"] != -1 or tuple(model["coefficients"]) != COEFFICIENTS:
        raise ValueError("Operator convention changed")
    boundary = list(model["fixed_prefix_values"])
    if set(boundary) != {f"p{i}" for i in range(7)}:
        raise ValueError("Unexpected initial ideal")
    if any(Fraction(x) for x in model["fixed_prefix_values"].values()):
        raise ValueError("This audit expects the declared zero initial data")
    source_sites = model["source_sites"]
    assert len(source_sites) == len(set(source_sites)) == 18
    assert not set(source_sites) & set(boundary)
    assert "r" not in source_sites
    targets = model["targets"]
    assert set(targets) == {"v6", "v11", "v13", "v22", "b", "c", "r"}
    assert all(Fraction(value) == 1 for value in targets.values())
    prefixes = enumerate_prefixes(model)
    assert len(prefixes) == 32
    cases = []
    matrix_residual_checks = 0
    support_entries_checked = 0
    relabel_count = 0
    common_stem_checks = 0
    attachment_checks = 0
    prefix_response_checks = 0
    receiver_endtype_checks = 0
    representatives = {}
    global_source_response = {}
    analytic_obstructions = []
    for prefix_number, (prefix_id, prefix_edges) in enumerate(prefixes):
        family = []
        old_block_reference = None
        for base_name, base in model["bases"].items():
            local = []
            for receiver_name, base_edges in base["receivers"].items():
                nodes = boundary + base["nodes"] + ["r"]
                edges = prefix_edges + base_edges + [
                    [p, x] for p in boundary for x in base["nodes"] + ["r"]
                ]
                case_id = f"{prefix_id}/{base_name}/r{receiver_name}"
                matrix, future = assemble(nodes, edges, boundary)
                inverse = invert(matrix)
                matrix_residual_checks += len(nodes) ** 2
                index = {x: i for i, x in enumerate(nodes)}
                for i, x in enumerate(nodes):
                    for j, y in enumerate(nodes):
                        support_entries_checked += 1
                        if x != y and x not in future[y]:
                            assert inverse[i][j] == 0, (case_id, x, y)
                response = {
                    x: [inverse[index[x]][index[source]] for source in source_sites]
                    for x in nodes
                }
                free_nodes = base["nodes"] + ["r"]
                free_response = {
                    x: [inverse[index[x]][index[source]] for source in free_nodes]
                    for x in free_nodes
                }
                assert all(not any(response[x]) for x in boundary)
                check_covariance(nodes, edges, boundary, matrix, inverse, case_id)
                relabel_count += 1
                matrix_residual_checks += len(nodes) ** 2
                # Verify the declared common stem really is an induced downset.
                common = set(boundary + model["common_stem"])
                assert all(not (future[x] & common) for x in nodes if x not in common)
                stem_matrix = [[matrix[index[x]][index[y]] for y in sorted(common)]
                               for x in sorted(common)]
                stem_response = {x: response[x] for x in sorted(common)}
                if old_block_reference is None:
                    old_block_reference = (stem_matrix, stem_response)
                else:
                    assert (stem_matrix, stem_response) == old_block_reference
                    common_stem_checks += 1
                signature = {x: [str(t) for t in response[x]]
                             for x in base["nodes"] + ["r"]}
                geometry_key = base_name + "/r" + receiver_name
                if geometry_key in global_source_response:
                    assert signature == global_source_response[geometry_key]
                    prefix_response_checks += 1
                else:
                    global_source_response[geometry_key] = signature
                one = {"id": case_id, "base": base_name, "receiver": receiver_name,
                       "nodes": nodes, "n": len(nodes),
                       "free_source_sites": free_nodes,
                       "free_inverse": {x: [str(t) for t in row]
                                        for x, row in free_response.items()},
                       "free_inverse_max_abs": str(max(abs(t) for row in free_response.values() for t in row)),
                       "free_inverse_infinity_norm": str(max(sum(abs(t) for t in row) for row in free_response.values())),
                       "source_response": {x: [str(t) for t in row]
                                           for x, row in response.items()},
                       "response_fractions": response,
                       "matrix_fractions": matrix,
                       "positions": index,
                       "response_sha256": digest({x: [str(t) for t in row]
                                                  for x, row in response.items()}),
                       "max_abs_source_response": str(max(abs(t) for row in response.values() for t in row)),
                       "source_response_infinity_norm": str(max(sum(abs(t) for t in row) for row in response.values())),
                       "positive_entries": sum(t > 0 for row in response.values() for t in row),
                       "negative_entries": sum(t < 0 for row in response.values() for t in row)}
                equations, rhs, labels = make_target_system([one], targets)
                one["strict_target"] = feasibility(equations, rhs, labels)
                cases.append(one)
                family.append(one)
                local.append(one)
                if prefix_number == 0:
                    representatives[geometry_key] = one
            assert len(local) == 2
            a, b = local
            # No future receiver may affect fields on the shared pre-receiver causet.
            for node in boundary + base["nodes"]:
                assert a["response_fractions"][node] == b["response_fractions"][node]
                attachment_checks += 1
            i, j = a["positions"]["r"], b["positions"]["r"]
            row_difference = {
                node: a["matrix_fractions"][i][a["positions"][node]]
                      - b["matrix_fractions"][j][b["positions"][node]]
                for node in nodes
            }
            nonzero = {x: value for x, value in row_difference.items() if value}
            assert nonzero == {"v6": Fraction(-25), "v11": Fraction(1), "v13": Fraction(-1)}
            obstruction_value = sum(value * Fraction(targets[node]) for node, value in nonzero.items())
            assert obstruction_value == -25
            analytic_obstructions.append({"prefix": prefix_id, "base": base_name,
                                          "receiver_row_difference": {x: str(v) for x, v in nonzero.items()},
                                          "target_residual": str(obstruction_value)})
        for receiver in ("11", "13"):
            matching = [x for x in family if x["receiver"] == receiver]
            assert len(matching) == 3
            reference = matching[0]["response_fractions"]["r"]
            for case in matching[1:]:
                assert case["response_fractions"]["r"] == reference
                receiver_endtype_checks += 1
        print(f"Independent audit {prefix_number + 1}/{len(prefixes)} complete", flush=True)
    pair_results, joint_results, diagnostic_results = {}, {}, {}
    for prefix_id, _ in prefixes:
        family = [x for x in cases if x["id"].startswith(prefix_id + "/")]
        assert len(family) == 6
        for base_name in model["bases"]:
            pair = [x for x in family if x["base"] == base_name]
            equations, rhs, labels = make_target_system(pair, targets)
            pair_results[prefix_id + "/" + base_name] = feasibility(equations, rhs, labels)
        equations, rhs, labels = make_target_system(family, targets)
        joint_results[prefix_id] = feasibility(equations, rhs, labels)
        equations, rhs, labels = make_target_system(
            family, targets, model["diagnostic_relaxation"]["remove_target"])
        relaxed = feasibility(equations, rhs, labels)
        if relaxed["solvable"]:
            solution = list(map(Fraction, relaxed["particular_solution"]))
            relaxed["removed_target_values"] = {
                case["id"]: str(sum(t * s for t, s in zip(case["response_fractions"]["v11"], solution)))
                for case in family
            }
        diagnostic_results[prefix_id] = relaxed
    public_cases = []
    for case in cases:
        public_cases.append({k: v for k, v in case.items()
                             if k not in {"response_fractions", "matrix_fractions", "positions"}})
    def totals(values):
        values = list(values)
        return {"count": len(values), "solvable": sum(x["solvable"] for x in values),
                "unsolvable": sum(not x["solvable"] for x in values),
                "rank_pairs": sorted({(x["rank"], x["augmented_rank"]) for x in values})}
    return {
        "schema_version": 1,
        "audit_method": "Independent graph DFS, set-interval counts, Fraction Gauss-Jordan; no main-code imports",
        "checks": {"exact_inverse_identity_equations": matrix_residual_checks,
                   "causal_support_entries": support_entries_checked,
                   "relabelled_problem_solves": relabel_count,
                   "common_stem_comparisons": common_stem_checks,
                   "receiver_extension_unchanged_rows": attachment_checks,
                   "zero_prefix_independence_comparisons": prefix_response_checks,
                   "receiver_endtype_independence_comparisons": receiver_endtype_checks,
                   "status": "PASS"},
        "summary": {
            "prefixes": len(prefixes), "single_attachment": totals(x["strict_target"] for x in cases),
            "both_attachments_per_endtype": totals(pair_results.values()),
            "all_six_shared_sources": totals(joint_results.values()),
            "diagnostic_remove_v11_only": totals(diagnostic_results.values())},
        "source_sites": source_sites,
        "cases": public_cases,
        "pair_results": pair_results,
        "joint_results": joint_results,
        "diagnostic_results": diagnostic_results,
        "analytic_obstructions": analytic_obstructions,
        "interpretation": {
            "source_response_independent_of_all_32_zero_prefixes": True,
            "receiver_response_independent_of_all_three_endtypes_at_fixed_attachment": True,
            "strict_target_joint_receiver_obstruction": "-25*phi(v6)+phi(v11)-phi(v13)=-25, incompatible with equal passive receiver targets",
            "diagonal_invertibility_is_not_a_stability_or_gravity_proof": True,
            "diagnostic_is_changed_target_contract": True,
            "dimension_label_does_not_certify_manifold_approximation": True,
            "P3": "NOT_RUN"}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    root = Path(__file__).resolve().parent
    parser.add_argument("--input", type=Path, default=root / "eingaben" / "modell.json")
    parser.add_argument("--output", type=Path, default=root / "Unabhaengige_Ergebnisse.json")
    args = parser.parse_args()
    raw = args.input.read_bytes()
    result = audit(json.loads(raw))
    result["model_sha256"] = hashlib.sha256(raw).hexdigest()
    result["verifier_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
    print(json.dumps(result["summary"], sort_keys=True))


if __name__ == "__main__":
    main()

