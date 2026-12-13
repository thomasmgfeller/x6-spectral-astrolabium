"""Replay the archived native certificates without proposing a new root.

The new code maps all source records and boundary roles.  The pinned original
interval rows and rational-preconditioner proposal are used only to replay the
already published finite contraction inequalities at their stored centres.
"""
from __future__ import annotations

import argparse
import ast
from collections import Counter
from fractions import Fraction as Q
import gzip
from hashlib import sha256, sha1
import importlib.util
import json
from math import ceil
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
COMMIT = "5edbfaad828886c1a181a6f34ce89f82b4d56d83"
SNAPSHOT_HASH = "d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f"
KERNELS = ("archived_pairs", "pure_BD")
OUTPUTS = ("Zertifikatsregister.json", "Randparameterregister.json", "SUMMARY.json")


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()


def read(path):
    data = path.read_bytes()
    return json.loads(gzip.decompress(data) if path.name.endswith(".gz") else data)


def verify_sources(source):
    registry = read(ROOT / "Quellen.json")
    assert registry["commit"] == COMMIT
    for entry in registry["files"]:
        data = (source / entry["local"]).read_bytes()
        assert len(data) == entry["bytes"]
        assert sha256(data).hexdigest() == entry["sha256"], entry["local"]
        assert sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() == entry["git_blob_sha1"]
    return registry


def native_module(source):
    path = source / "native"
    sys.path.insert(0, str(path))
    spec = importlib.util.spec_from_file_location("native_provenance_replay", path / "pruefen.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def locator(source, relative, symbol):
    for node in ast.walk(ast.parse((source / relative).read_text())):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name == symbol:
            return {"source": relative, "symbol": symbol, "first_line": node.lineno, "last_line": node.end_lineno}
    raise AssertionError((relative, symbol))


def outward(value, digits=18):
    return str(Q(ceil(value * 10**digits), 10**digits))


def state(native, side, order, edges, fields):
    y, w = fields
    return {"side": side, "order": [list(p) for p in sorted(order)],
            "coeff": [[a, b, str(k)] for (a, b), k in sorted(edges.items())],
            "y": [v.data() for v in y], "w": [v.data() for v in w]}


def source_records(source, native):
    records = {}
    results = read(source / "native/Ergebnisse.json")
    pair, ref = native.archived("N22.json"), native.archived("N23.json")
    for n, filename in ((25, "startpunkte.json"), (26, "startpunkte_gabel.json")):
        prep = native.Preparation(tuple(range(23, n - 1)), n - 1)
        order, edges = native.build_order(pair, ref, prep)
        seeds = read(source / "native" / filename)
        for label, centre in sorted(seeds.items()):
            side, power = label.split("_")
            power = int(power)
            assert power in (20, 21)
            radii = [Q(1, 10**7)] * len(prep.clocks) + [Q(1, 10**10)] * len(prep.weights)
            fields = native.fields(pair, side, power,
                                   [native.I(v) + native.I(-r, r) for v, r in zip(centre, radii, strict=True)], prep)
            name = f"N{n}_{side}_{power}"
            records[name] = {"group": "native_20_21", "source": "native/Ergebnisse.json",
                             "source_pointer": f"Versuche/N{n}/Faelle/{label}",
                             "centre_source": "native/" + filename,
                             "centre_pointer": label, "centre": centre,
                             "certificate": results["Versuche"][f"N{n}"]["Faelle"][label],
                             "state": state(native, side, order, edges, fields), "tightening": None}
    for filename, group in (("Neue_Praeparationen.json.gz", "transfer_22_23"),
                            ("Folgepraeparationen.json.gz", "transfer_24_25")):
        for name, row in sorted(read(source / "transfer" / filename).items()):
            records[name] = {"group": group, "source": "transfer/" + filename,
                             "source_pointer": name, "centre_source": "transfer/" + filename,
                             "centre_pointer": name + "/zentrum", "centre": row["zentrum"],
                             "certificate": row["zertifikat"], "state": row["quelle"], "tightening": None}
    late = read(source / "grenze/Grenzregister.json.gz")["stationaere_berechnungen"]
    overwritten = []
    for name, row in sorted(late.items()):
        if name in records:
            overwritten.append(name)
            assert name == "N26_heavy_25"
            assert records[name]["centre"] == row["zentrum"]
            assert records[name]["certificate"] == row["stationaer"]
            for field in ("y", "w"):
                assert all(Q(a) <= Q(c) <= Q(d) <= Q(b)
                           for (a, b), (c, d) in zip(records[name]["state"][field], row["zustand"][field], strict=True))
        records[name] = {"group": "grenze_25_override_26_27", "source": "grenze/Grenzregister.json.gz",
                         "source_pointer": "stationaere_berechnungen/" + name,
                         "centre_source": "grenze/Grenzregister.json.gz",
                         "centre_pointer": "stationaere_berechnungen/" + name + "/zentrum",
                         "centre": row["zentrum"], "certificate": row["stationaer"],
                         "state": row["zustand"], "tightening": row["kontraktion"]}
    assert overwritten == ["N26_heavy_25"]
    assert len(records) == 32
    assert Counter(r["group"] for r in records.values()) == {
        "native_20_21": 8, "transfer_22_23": 8, "transfer_24_25": 7, "grenze_25_override_26_27": 9}
    return pair, ref, records


def held_register(source, native, pair, snap):
    assert read(source / "n22/Vergleichspaar.json") == pair
    older = read(source / "n22/Ergebnisse.json")
    assert older["selected_pair"] == pair
    by_name = {r["name"]: r for r in older["cases"]}
    assert by_name["Referenz"]["mode"] == "QB"
    assert by_name["Y2_-1"]["mode"] == "einzeln"
    witness, = (r for r in read(source / "n22/fruehe_randwerte.json")["witnesses"]
                if r["fixed"] == ["y10", "w10"] and Q(r["source"]) == 0)
    # This recreates a documented historical choice only.  It is never used as
    # a replacement for any held interval in the present native replay.
    historical_point = {field: [(Q(lo) + Q(hi)) / 2 for lo, hi in witness[field]] for field in ("y", "w")}
    held_clocks = sorted(set(range(23)) - set(native.FREE))
    held_weights = sorted(set(range(23)) - set(native.POS))
    assert held_clocks == [0, 1, 2, 3, 7, 8, 9, 10]
    assert held_weights == [0, 1, 2, 3, 7, 8, 9, 10, 15, 17, 20, 22]
    assert tuple(snap["free_clock_sites_N23"]) == tuple(native.FREE)
    assert tuple(snap["free_weight_sites_N23"]) == tuple(native.POS)
    old_order = set(map(tuple, snap["old_orders"]["23"]))
    early, late = {0, 1, 2, 3}, {7, 8, 9, 10}
    assert all(a in early for a, b in old_order if b in early)
    missing_predecessors = sorted((a, b) for a, b in old_order
                                  if b in set(held_clocks) and a not in set(held_clocks))
    assert missing_predecessors
    late_witnesses = {str(b): min(a for a, j in missing_predecessors if j == b) for b in sorted(late)}
    assert all(a in native.FREE for a in late_witnesses.values())
    output = {"old_held_clock_sites": held_clocks, "old_held_weight_sites": held_weights,
              "old_fixed_zero_weight_sites": list(native.ZERO),
              "free_clock_sites": list(native.FREE), "free_weight_sites": list(native.POS),
              "coordinate_scope": "raw dimensionless y; T=s*y, s^2=2/(19*a), a>0 is not numerically fixed",
              "current_proof_parameters": "Full Cartesian product of the archived held intervals; correlations can be discarded because the contraction bound is uniform on this product.",
              "historical_midpoints": "Reconstructed only to describe the earlier documented choice; never substituted for any present certificate parameter interval.",
              "physical_boundary_preparation": "NOT_DERIVED",
              "held_collar_order_role": {
                  "early_sites": sorted(early), "early_sites_form_initial_ideal": True,
                  "late_sites": sorted(late), "all_held_sites_form_initial_ideal": False,
                  "free_predecessor_witness_for_each_late_site": late_witnesses,
                  "missing_predecessor_pairs": [list(p) for p in missing_predecessors],
                  "interpretation": "The held collar contains future boundary data. Uniform stationary existence at this collar is not a causal initial-value theorem."},
              "preparations": {}, "terminal_by_case": {}}
    for side in ("heavy", "light"):
        representative = snap["states"][f"N25_{side}_20"]
        entries = []
        for field, sites in (("y", held_clocks), ("w", held_weights)):
            for site in sites:
                bounds = representative[field][site]
                lo, hi = map(Q, bounds)
                origin = "historically_fixed_rational_enclosed_in_export"
                fixed = None
                if field == "y" and side == "heavy" and site in (0, 1):
                    origin = "earlier_N22_QB_solution_coordinate_enclosure"
                    assert lo < hi
                elif field == "w" and site in native.ZERO:
                    origin = "exact_fixed_zero_stratum"
                    fixed = Q(0)
                else:
                    fixed = historical_point[field][site]
                    if field == "y" and side == "light" and site == 2:
                        fixed -= Q(1, 1024)
                    if field == "w" and side == "light" and site not in (0, 1, 2, 3):
                        fixed /= 16
                    if lo == hi:
                        origin = "explicit_exact_singleton_in_archived_contract"
                    assert lo <= fixed <= hi, (side, field, site)
                for name, st in snap["states"].items():
                    if name.startswith(("N25_" + side, "N26_" + side)):
                        assert list(map(Q, st[field][site])) == [lo, hi]
                entries.append({"field": field, "site": site, "archive_bounds": list(map(str, (lo, hi))),
                                "current_kind": "exact_singleton" if lo == hi else "inherited_enclosure_used_as_uniform_parameter_interval",
                                "historical_origin": origin,
                                "historical_explicit_fixed_rational": str(fixed) if fixed is not None else None,
                                "physical_preparation_status": "NOT_DERIVED"})
        nondegenerate = sum(Q(e["archive_bounds"][0]) < Q(e["archive_bounds"][1]) for e in entries)
        assert nondegenerate == (9 if side == "heavy" else 7)
        output["preparations"][side] = {"historical_case": "Referenz" if side == "heavy" else "Y2_-1",
                                         "nondegenerate_parameter_intervals": nondegenerate,
                                         "extension_cases_sharing_exactly_this_held_old_box": 16,
                                         "simultaneous_existence_quantifier": "For every fixed parameter tuple in this old collar box, all 16 archived_pairs cases have their respective full stationary root; their free old states need not coincide.",
                                         "old_held_coordinates": entries}
    for name, st in sorted(snap["states"].items()):
        if st["n"] == 23:
            continue
        n, side, power = name.split("_")
        terminal = int(n[1:]) - 1
        q = Q(1, 2**int(power))
        assert list(map(Q, st["y"][terminal])) == [2, 2]
        assert list(map(Q, st["w"][terminal])) == [q, q]
        assert st["y"][terminal] == st["y"][7]
        output["terminal_by_case"][name] = {
            "old_preparation_reference": side, "site": terminal,
            "y": ["2", "2"], "w": [str(q), str(q)],
            "kind": "explicit_exact_terminal_values",
            "clock_link": "y_terminal = y7 as held values; no identification of free variations"}
    return output


def replay(native, pair, ref, name, rec, snapshot):
    label, side, power = name.split("_")
    n, power = int(label[1:]), int(power)
    prep = native.Preparation(tuple(range(23, n - 1)), n - 1)
    order, edges = native.build_order(pair, ref, prep)
    old = snapshot["old_coefficients"][str(n)]
    # Snapshot coefficients are the full archived pair family, not pure BD.
    if isinstance(old, dict):
        raise AssertionError("Unexpected source coefficient representation")
    assert [[a, b, str(k)] for (a, b), k in sorted(edges.items())] == old
    z = [native.I(Q(v)) for v in rec["centre"]]
    radii = [Q(1, 10**7)] * len(prep.clocks) + [Q(1, 10**10)] * len(prep.weights)
    assert len(z) == len(radii) == (28 if n == 25 else 30)
    center_y, center_w = native.fields(pair, side, power, z, prep)
    f, jm = native.rows(center_y, center_w, edges, prep)
    domain = [a + native.I(-r, r) for a, r in zip(z, radii, strict=True)]
    full_y, full_w = native.fields(pair, side, power, domain, prep)
    _, jb = native.rows(full_y, full_w, edges, prep)
    pre = native.inverse_seed(jm)
    # Every fixed interval is preserved at centre and throughout the box.
    for field, indices in (("y", sorted(set(range(23))-set(native.FREE))),
                           ("w", sorted(set(range(23))-set(native.POS)))):
        fields = (center_y, full_y) if field == "y" else (center_w, full_w)
        for i in indices:
            assert all(v[i].data() == rec["state"][field][i] for v in fields)
    columns = list(zip(*jb, strict=True))
    row_norms = [sum((native.I(int(i == j)) - native.dot(row, col)).mag() * radii[j]
                     for j, col in enumerate(columns)) / radii[i] for i, row in enumerate(pre)]
    residual_bounds = [native.dot(row, f).mag() for row in pre]
    image_bounds = [q + v/r for q, v, r in zip(row_norms, residual_bounds, radii, strict=True)]
    assert max(row_norms) < 1 and max(image_bounds) < 1, name
    cert = rec["certificate"]
    assert native.interval(native.I(max(row_norms)))[1] == cert["Kontraktionsnorm_oben"], name
    assert native.interval(native.I(max(image_bounds)))[1] == cert["Bildnorm_oben"], name
    assert cert["freie_Uhren"] == len(prep.clocks)
    assert cert["freie_positive_Gewichte"] == len(prep.weights)
    assert Q(cert["Randgewicht"]) == Q(1, 2**power)
    assert all((full_y[b] - full_y[a]).l > 0 for a, b in order)
    assert all(0 < full_w[i].l <= full_w[i].h < 1 for i in set(range(n)) - set(native.ZERO))
    assert all(full_w[i].l == full_w[i].h == 0 for i in native.ZERO)
    tight_steps = []
    final_radii = radii.copy()
    if rec["tightening"] is not None:
        saved = rec["tightening"]
        assert list(map(Q, saved["anfang"])) == radii
        assert len(saved["radien"]) == 5
        for step in range(5):
            current = [a + native.I(-r, r) for a, r in zip(z, final_radii, strict=True)]
            _, enclosure = native.rows(*native.fields(pair, side, power, current, prep), edges, prep)
            cols = list(zip(*enclosure, strict=True))
            changes = [sum((native.I(int(i == j)) - native.dot(row, col)).mag() * final_radii[j]
                           for j, col in enumerate(cols)) for i, row in enumerate(pre)]
            images = [v + e for v, e in zip(changes, residual_bounds, strict=True)]
            # Replay the five published outward-rounded image intersections.
            scale = 10**28
            final_radii = [min(r, Q(max(1, ceil(v*scale)), scale))
                           for r, v in zip(final_radii, images, strict=True)]
            assert final_radii == list(map(Q, saved["radien"][step])), (name, step)
            tight_steps.append({"iteration": step+1, "radii": list(map(str, final_radii))})
    final_fields = native.fields(pair, side, power,
                                 [a + native.I(-r, r) for a, r in zip(z, final_radii, strict=True)], prep)
    recreated = state(native, side, order, edges, final_fields)
    assert recreated == rec["state"], name
    assert all(a.l <= b.l <= b.h <= a.h for old, new in zip((full_y, full_w), final_fields, strict=True)
               for a, b in zip(old, new, strict=True))
    digest = sha256(canonical(recreated)).hexdigest()
    st = snapshot["states"][name]
    assert digest == st["source_state_sha256"], name
    assert st["n"] == n and st["y"] == recreated["y"] and st["w"] == recreated["w"]
    y, w = final_fields
    min_gap = min((y[b] - y[a]).l for a, b in order)
    min_weight = min(w[i].l for i in set(range(n)) - set(native.ZERO))
    assert min_gap > 0 and min_weight > 0
    sparse_pre = [[[j, str(v)] for j, v in row] for row in pre]
    return {"archive_case": name, "source_group": rec["group"],
            "snapshot_box_kind": "five_archived_outward_image_intersections_of_original_contraction_box" if rec["tightening"] is not None else "original_full_contraction_box",
            "record_source": rec["source"], "record_pointer": rec["source_pointer"],
            "centre_source": rec["centre_source"], "centre_pointer": rec["centre_pointer"],
            "source_state_sha256": digest, "snapshot_byte_identity": True,
            "free_clock_sites": list(prep.clocks), "free_weight_sites": list(prep.weights),
            "variable_order": [["y", i] for i in prep.clocks] + [["w", i] for i in prep.weights],
            "residual_order": [["D", i] for i in prep.weights] + [["G", i] for i in prep.clocks],
            "stored_centre": list(map(str, map(Q, rec["centre"]))),
            "original_radii": list(map(str, radii)), "final_archive_radii": list(map(str, final_radii)),
            "original_inner_clock_boxes": {str(i): full_y[i].data() for i in prep.receivers},
            "original_inner_weight_boxes": {str(i): full_w[i].data() for i in prep.receivers},
            "archive_box_subset_of_original_full_box": True,
            "rational_preconditioner": sparse_pre,
            "row_contraction_upper": list(map(outward, row_norms)),
            "row_image_upper": list(map(outward, image_bounds)),
            "contraction_upper": outward(max(row_norms)), "image_upper": outward(max(image_bounds)),
            "original_printed_contraction_upper": cert["Kontraktionsnorm_oben"],
            "original_printed_image_upper": cert["Bildnorm_oben"],
            "replayed_tightening_steps": tight_steps,
            "minimum_strict_order_gap": str(min_gap), "minimum_positive_weight": str(min_weight),
            "uniform_parameter_preparation": side,
            "proof_status": "REPLAYED_UNIFORM_FULL_SYSTEM_EXISTENCE_AND_UNIQUENESS_IN_ORIGINAL_CONTRACTION_BOX",
            "archive_box_root_retention": "PASS"}


def run(source, snapshot_path):
    manifest = verify_sources(source)
    assert sha256(snapshot_path.read_bytes()).hexdigest() == SNAPSHOT_HASH
    snapshot = read(snapshot_path)
    native = native_module(source)
    pair, ref, records = source_records(source, native)
    boundary = held_register(source, native, pair, snapshot)
    evidence = [locator(source, path, symbol) for path, symbol in (
        ("native/pruefen.py", "Preparation"), ("native/pruefen.py", "fields"),
        ("native/pruefen.py", "rows"), ("native/pruefen.py", "certify"),
        ("native/quellen/brueche.py", "inverse_seed"), ("export/basislauf.py", "worker"),
        ("export/pruefen_kausal.py", "sources"), ("transfer/generieren.py", "generate"),
        ("transfer/folgetest.py", "generate_more"), ("grenze/einschliessen.py", "tighten"),
        ("grenze/pruefen_grenze.py", "run"), ("n22/anfangsbasis.py", "experiment"),
        ("n22/stationaer.py", "solve"), ("n22/pruefen.py", "run"))]
    replayed = {}
    for name, rec in sorted(records.items()):
        replayed[name] = replay(native, pair, ref, name, rec, snapshot)
        print("PASS archived certificate", name, flush=True)
    cases = {}
    for name, result in replayed.items():
        for kernel in KERNELS:
            applicable = kernel == "archived_pairs"
            cases[name + "/" + kernel] = {
                "archive_case": name, "old_kernel": kernel,
                "prior_certificate": name,
                "prior_certificate_applicable": applicable,
                "status": "CERTIFIED_UNIFORM_REDUCED_EXISTENCE_BY_PROJECTION" if applicable else "NO_TRANSFER_OF_ARCHIVED_KERNEL_CERTIFICATE",
                "reason": "The complete archived equations, held interval parameters and variable masks are identical." if applicable else "Six old pair coefficients differ; identical new-block differences do not identify old free equations.",
                "reduced_existence": "for every held parameter tuple in the stated box, at least one old solution in the archived old projection" if applicable else "not inferred from this certificate",
                "reduced_uniqueness_scope": "at most one reduced solution whose reconstructed unique inner block lies in the original full contraction domain; also unique in the archived full-box compatibility subset" if applicable else "not inferred",
                "whole_old_projection_reduced_uniqueness": "NOT_PROVED_BY_THIS_REPLAY",
                "global_physical_preparation": "NOT_DERIVED"}
    assert len(cases) == 64
    registry = {"schema": "native_reduced_gluing_certificate_provenance_v0_1", "source_commit": COMMIT,
                "source_manifest_sha256": sha256((ROOT / "Quellen.json").read_bytes()).hexdigest(),
                "snapshot_sha256": SNAPSHOT_HASH, "evidence_locators": evidence,
                "proof_contract": {
                    "variables": "stored full free old/new clock and weight coordinates; held data are full archived intervals",
                    "map": "G_p(z)=z-R*F(z,p)",
                    "conditions": "weighted infinity norm ||I-R*J(X,P)||<1 and each normalized centre image plus contraction bound<1",
                    "quantifiers": "for every p in the fixed Cartesian product P, exactly one full root in the original contraction box X",
                    "preconditioner_invertibility": "||I-R*J||<1 makes R*J invertible, hence square R invertible; fixed points are precisely F=0",
                    "tightening": "only replay the five already archived image intersections for the nine override/low-weight records",
                    "no_new_root_search": True,
                    "no_new_parameter_choice": True,
                    "no_new_interval_subdivision": True,
                    "reduced_uniqueness_warning": "Whole old-box image containment was not established by the preceding overlap audit. Full-box uniqueness transfers only on the compatible lifted subset."},
                "replayed_archived_certificates": replayed, "variant_cases": cases,
                "P3": "HOLD", "pilot_radii": "8 NOT_RUN", "P3_checkpoints": "60 NOT_RUN"}
    summary = {"source_commit": COMMIT, "source_files": len(manifest["files"]),
               "archive_cases": len(records), "kernel_variant_cases": len(cases),
               "source_groups": dict(sorted(Counter(r["group"] for r in records.values()).items())),
               "overridden_case": "N26_heavy_25", "full_certificates_replayed": len(replayed),
               "uniform_reduced_existence_by_projection": 32,
               "inapplicable_to_pure_BD": 32,
               "whole_old_projection_reduced_uniqueness": "NOT_PROVED_BY_THIS_REPLAY",
               "exact_held_parameter_rows": sum(sum(e["current_kind"] == "exact_singleton" for e in p["old_held_coordinates"])
                                                 for p in boundary["preparations"].values()),
               "exact_held_parameter_rows_scope": "Deduplicated old held rows across heavy and light, 40 rows total; excludes the 64 exact terminal coordinate rows across 32 cases.",
               "held_coordinates_per_case": 22,
               "identical_old_collar_across_cases_per_preparation": 16,
               "held_collar_is_initial_ideal": False,
               "nondegenerate_held_parameter_intervals_by_preparation": {k: v["nondegenerate_parameter_intervals"] for k, v in boundary["preparations"].items()},
               "maximum_contraction_upper": str(max(Q(r["contraction_upper"]) for r in replayed.values())),
               "maximum_image_upper": str(max(Q(r["image_upper"]) for r in replayed.values())),
               "tightening_records": sum(bool(r["replayed_tightening_steps"]) for r in replayed.values()),
               "root_search": "NOT_RUN", "new_physical_parameter_choice": "NONE",
               "physical_boundary_preparation": "NOT_DERIVED", "P3": "HOLD", "pilot_radii": "8 NOT_RUN", "P3_checkpoints": "60 NOT_RUN"}
    return registry, boundary, summary


def main():
    if not __debug__:
        raise SystemExit("Run without -O; all exact assertions must remain enabled.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, default=ROOT / "source")
    parser.add_argument("--snapshot", type=Path)
    parser.add_argument("--check", action="store_true", help="read-only replay (default)")
    parser.add_argument("--write", action="store_true", help="explicitly write generated registers")
    args = parser.parse_args()
    if args.write and args.check:
        parser.error("Choose --write or --check")
    result = run(args.source_root, args.snapshot or args.source_root / "Stationaritaetsdaten.json.gz")
    for filename, value in zip(OUTPUTS, result, strict=True):
        data = json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2) + "\n"
        if args.write:
            (ROOT / filename).write_text(data, encoding="utf-8")
        else:
            assert (ROOT / filename).read_text(encoding="utf-8") == data, filename
    print(json.dumps(result[-1], ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
