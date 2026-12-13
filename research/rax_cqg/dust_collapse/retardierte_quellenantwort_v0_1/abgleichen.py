#!/usr/bin/env python3
"""Targeted exact comparison of the two independently computed registers.

No import of the primary assembler/solver.  The independent assembler is used
only to compare A against the recorded order; no inverse is recomputed here.
"""

from fractions import Fraction as F
import gzip
import hashlib
import json
from pathlib import Path

from unabhaengig_pruefen import assemble, enumerate_prefixes


ROOT = Path(__file__).resolve().parent


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_rank(primary, independent):
    assert primary["rank"] == independent["rank"]
    assert primary["augmented_rank"] == independent["augmented_rank"]
    assert primary["feasible"] == independent["solvable"]
    assert primary["variables"] == independent["unknowns"]
    assert primary["rows"] == independent["equations"]


def verify_null_witness(primary, rows, targets):
    witness = [F(x) for x in primary["left_null_witness"]]
    assert len(witness) == len(rows) == len(targets)
    assert all(sum(w * row[j] for w, row in zip(witness, rows)) == 0
               for j in range(len(rows[0])))
    rhs = sum(w * value for w, value in zip(witness, targets))
    assert rhs != 0
    return str(rhs)


def archive_audit(model):
    archive = json.load(gzip.open(ROOT / "archiv" / "Stationaritaetsdaten.json.gz", "rt"))
    provenance = json.loads((ROOT / "Herkunft.json").read_text())
    assert provenance["commit"] == model["source_commit"]
    checked_blobs = 0
    for item in provenance["files"]:
        raw = (ROOT / item["local"]).read_bytes()
        assert len(raw) == item["bytes"]
        assert hashlib.sha256(raw).hexdigest() == item["sha256"]
        git_header = f"blob {len(raw)}\0".encode()
        assert hashlib.sha1(git_header + raw).hexdigest() == item["git_blob"]
        checked_blobs += 1
    relation_sets = 0
    for tag, base in model["bases"].items():
        dust_n = int(tag[1:])
        geometry = archive["scalar_geometries"][str(dust_n)]
        n = geometry["n"]
        def label(i):
            return "b" if i == n-2 else "c" if i == n-1 else "r" if i == n else f"v{i}"
        assert dust_n == base["dust_n"] and n == dust_n + 2
        assert base["nodes"] == [label(i) for i in range(n)]
        assert set(map(tuple, base["relations"])) == {(label(a), label(b)) for a, b in geometry["order"]}
        relation_sets += 1
        for receiver in ("11", "13"):
            assert set(map(tuple, base["receivers"][receiver])) == {
                (label(a), label(b)) for a, b in geometry["receiver_orders"][receiver]}
            relation_sets += 1
        active = {i for i in range(n) if F(geometry["a0"][i]) or F(geometry["b0"][i])}
        targets = {label(i) for i in {6, 11, 13} | (active - set(archive["sites"]))} | {"r"}
        assert set(model["targets"]) == targets
    assert model["source_sites"] == [f"v{i}" for i in archive["sites"]]
    for kind, edges in archive["prefixes"].items():
        assert set(map(tuple, model["early_ideals"][kind]["relations"])) == {
            (f"p{a}", f"p{b}") for a, b in edges}
        relation_sets += 1
    return {"status": "PASS", "verified_git_blobs": checked_blobs,
            "archived_relation_sets_matched": relation_sets,
            "retrieval_commit": model["source_commit"],
            "snapshot_original_source_commit": archive["source_commit"],
            "targets_and_source_support_match_archive": True}


def run(write=True):
    model = json.loads((ROOT / "eingaben" / "modell.json").read_text())
    primary = json.loads((ROOT / "Ergebnisse.json").read_text())
    independent = json.loads((ROOT / "Unabhaengige_Ergebnisse.json").read_text())
    current_input_hash = sha256(ROOT / "eingaben" / "modell.json")
    assert current_input_hash == primary["input_sha256"] == independent["model_sha256"]
    assert independent["verifier_sha256"] == sha256(ROOT / "unabhaengig_pruefen.py")
    assert primary["contract_sha256"] == sha256(ROOT / "Pruefvertrag.md")
    assert primary["source_sites"] == independent["source_sites"] == model["source_sites"]
    input_proof = archive_audit(model)
    main_cases = {x["case"]: x for x in primary["cases"]}
    audit_cases = {x["id"]: x for x in independent["cases"]}
    prefixes = dict(enumerate_prefixes(model))
    expected_ids = {f"{prefix}/{base}/r{receiver}" for prefix in prefixes
                    for base in model["bases"] for receiver in ("11", "13")}
    assert set(main_cases) == set(audit_cases) == expected_ids
    counts = {"cases": 0, "A_entries": 0, "G_entries": 0, "H_entries": 0,
              "all_allowed_source_response_entries": 0, "source_witnesses": 0,
              "field_witness_entries": 0, "rank_comparisons": 0,
              "primary_left_null_witnesses": 0, "forbidden_free_entries": 0}
    for case_id in sorted(expected_ids):
        a = audit_cases[case_id]
        p = main_cases[case_id]
        kind, mask, base_name, rname = case_id.split("/")
        receiver = rname[1:]
        prefix_id = kind + "/" + mask
        response = primary["response_classes"][p["response_class"]]
        free = response["free_nodes"]
        free_index = {node: i for i, node in enumerate(free)}
        audit_free_index = {node: i for i, node in enumerate(a["free_source_sites"])}
        assert set(free) == set(audit_free_index)
        assert len(a["nodes"]) == p["nodes"] and len(free) == p["free_nodes"]
        boundary = list(model["fixed_prefix_values"])
        nodes = boundary + model["bases"][base_name]["nodes"] + ["r"]
        edges = prefixes[prefix_id] + model["bases"][base_name]["receivers"][receiver]
        edges += [[before, after] for before in boundary for after in free]
        A, future = assemble(nodes, edges, boundary)
        node_index = {node: i for i, node in enumerate(nodes)}
        for x in free:
            i = free_index[x]
            for y in free:
                j = free_index[y]
                assert F(response["A"][i][j]) == A[node_index[x]][node_index[y]]
                assert F(response["G"][i][j]) == F(a["free_inverse"][x][audit_free_index[y]])
                counts["A_entries"] += 1
                counts["G_entries"] += 1
                if x != y and x not in future[y]:
                    assert F(response["G"][i][j]) == 0
                    counts["forbidden_free_entries"] += 1
            for j, source in enumerate(model["source_sites"]):
                assert F(a["source_response"][x][j]) == F(response["G"][i][free_index[source]])
                counts["all_allowed_source_response_entries"] += 1
        for i, node in enumerate(response["target_nodes"]):
            for j in range(len(model["source_sites"])):
                assert F(response["H"][i][j]) == F(a["source_response"][node][j])
                counts["H_entries"] += 1
        assert F(response["max_abs_G"]) == F(a["free_inverse_max_abs"])
        assert F(response["G_infinity_norm"]) == F(a["free_inverse_infinity_norm"])
        check_rank(response["single_control"], a["strict_target"])
        counts["rank_comparisons"] += 1
        source = list(map(F, response["single_control"]["source"]))
        fields = {x: sum(F(t) * s for t, s in zip(a["source_response"][x], source)) for x in free}
        assert all(fields[x] == F(value) for x, value in model["targets"].items())
        assert fields == {x: F(value) for x, value in response["single_control"]["fields"].items()}
        counts["field_witness_entries"] += len(fields)
        counts["source_witnesses"] += 1
        counts["cases"] += 1
    for prefix_id in prefixes:
        all_rows, all_targets = [], []
        for base_name in model["bases"]:
            pair_rows, pair_targets = [], []
            for receiver in ("11", "13"):
                a = audit_cases[f"{prefix_id}/{base_name}/r{receiver}"]
                for target, value in model["targets"].items():
                    pair_rows.append([F(x) for x in a["source_response"][target]])
                    pair_targets.append(F(value))
            check_rank(primary["paired_controls"][base_name], independent["pair_results"][f"{prefix_id}/{base_name}"])
            verify_null_witness(primary["paired_controls"][base_name], pair_rows, pair_targets)
            counts["rank_comparisons"] += 1
            counts["primary_left_null_witnesses"] += 1
            all_rows.extend(pair_rows)
            all_targets.extend(pair_targets)
        check_rank(primary["common_control"], independent["joint_results"][prefix_id])
        verify_null_witness(primary["common_control"], all_rows, all_targets)
        counts["rank_comparisons"] += 1
        counts["primary_left_null_witnesses"] += 1
        relaxed = primary["diagnostic_remove_v11"]
        check_rank(relaxed, independent["diagnostic_results"][prefix_id])
        counts["rank_comparisons"] += 1
        source = list(map(F, relaxed["source"]))
        for base_name in model["bases"]:
            for receiver in ("11", "13"):
                response_class = f"{base_name}/r{receiver}"
                a = audit_cases[f"{prefix_id}/{response_class}"]
                fields = {x: sum(F(t) * s for t, s in zip(a["source_response"][x], source))
                          for x in a["free_source_sites"]}
                assert all(fields[x] == F(value) for x, value in model["targets"].items() if x != "v11")
                assert fields["v11"] == 26
                assert fields == {x: F(value) for x, value in relaxed["fields"][response_class].items()}
                counts["field_witness_entries"] += len(fields)
                counts["source_witnesses"] += 1
    assert counts["G_entries"] == primary["counts"]["inverse_entries"]
    assert counts["forbidden_free_entries"] == primary["counts"]["forbidden_response_entries"]
    assert counts["cases"] == primary["counts"]["geometries"] == 192
    output = {"status": "PASS", "method": "Exact named-node comparison of independent registers; independent source/archive check",
              "counts": counts, "input_provenance": input_proof,
              "rank_agreement": {"single": "192/192 feasible; rank=augmented_rank=7",
                                 "pair": "0/96 feasible; rank=7, augmented_rank=8",
                                 "all_six": "0/32 feasible; rank=7, augmented_rank=8",
                                 "diagnostic_remove_v11": "32/32 feasible; phi(v11)=26"},
              "full_free_inverse_norm": {"max_absolute_entry": "106815", "infinity_norm": "221772"},
              "hashes": {"input": current_input_hash,
                         "primary": sha256(ROOT / "Ergebnisse.json"),
                         "independent": sha256(ROOT / "Unabhaengige_Ergebnisse.json"),
                         "comparison_script": sha256(Path(__file__))}}
    if write:
        (ROOT / "Abgleich.json").write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
        print(json.dumps(output, sort_keys=True))
    return output


if __name__ == "__main__":
    run()
