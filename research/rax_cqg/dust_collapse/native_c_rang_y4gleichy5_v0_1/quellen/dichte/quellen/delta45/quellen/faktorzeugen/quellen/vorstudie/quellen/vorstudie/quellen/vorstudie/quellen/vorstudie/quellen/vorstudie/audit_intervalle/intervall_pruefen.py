"""Exact bounded boundary-covector test; default invocation is read-only.

The pinned original residual/Jacobian and the previously serialized rational
preconditioners are reused to certify the original roots and their five safe
image intersections. New boundary derivatives are evaluated directly from the
complete pair action, with independent boundary slots. No root search occurs.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
import importlib.util
import json
from math import ceil, floor
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
SOURCE_COMMIT = "ca2fb584f8d97ff360415f757d4aae9c004339b1"
SOURCE_MANIFEST_HASH = "c92b86049ae89b09da38226fbfba48e2244413af366274cb5ece9caa3ba42731"
EARLY = (0, 1, 2, 3)
LATE = (7, 8, 9, 10)
HELD = EARLY + LATE
ZERO = (15, 17, 20, 22)
BOUNDARY_ORDER = ([f"y{i}" for i in EARLY] + [f"w{i}" for i in EARLY]
                  + [f"y{i}" for i in LATE] + [f"w{i}" for i in LATE] + ["tau", "W"])
OUTPUTS = ("Intervallregister.json", "SUMMARY.json", "Quellen.json")


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def upper(value, digits=18):
    return Q(ceil(value * 10**digits), 10**digits)


def decimal_outer(bounds, digits=18):
    scale = 10**digits
    lo, hi = map(Q, bounds)
    def show(integer):
        return ("-" if integer < 0 else "") + f"{abs(integer)//scale}.{abs(integer)%scale:0{digits}d}"
    return [show(floor(lo*scale)), show(ceil(hi*scale))]


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    sys.modules[name] = result
    spec.loader.exec_module(result)
    return result


def verify_source(source):
    manifest = source / "SHA256SUMS"
    assert sha256(manifest.read_bytes()).hexdigest() == SOURCE_MANIFEST_HASH
    entries = []
    for line in manifest.read_text().splitlines():
        expected, relative = line.split(None, 1)
        relative = relative.strip().lstrip("*")
        path = source / relative
        data = path.read_bytes()
        assert sha256(data).hexdigest() == expected, relative
        entries.append({"path": relative, "bytes": len(data), "sha256": expected})
    assert len(entries) == 68
    entries.append({"path": "SHA256SUMS", "bytes": manifest.stat().st_size,
                    "sha256": SOURCE_MANIFEST_HASH})
    actual = {str(p.relative_to(source)) for p in source.rglob("*") if p.is_file()}
    assert actual == {e["path"] for e in entries}, "Source file membership changed"
    return {"source_commit": SOURCE_COMMIT, "source_relative_to_package": "quellen/vorstudie",
            "source_manifest_sha256": SOURCE_MANIFEST_HASH, "verified_files": entries,
            "numerical_reuse": ["audit_herkunft/herkunft_pruefen.py: source_records and native_module",
                                "audit_herkunft/source/native/pruefen.py: fields, rows, build_order",
                                "audit_herkunft/source/native/quellen/brueche.py: exact interval arithmetic",
                                "audit_herkunft/Zertifikatsregister.json: frozen rational preconditioners"],
            "new_implementation": "all boundary action derivatives, exact cancellation, bounded cuts and output classification"}


def state(side, order, edges, y, w):
    return {"side": side, "order": [list(p) for p in sorted(order)],
            "coeff": [[i, j, str(k)] for (i, j), k in sorted(edges.items())],
            "y": [v.data() for v in y], "w": [v.data() for v in w]}


def action_point(y, w, edges):
    return 19*sum(w) + sum(k*w[j]*(y[j]-y[i])**2 for (i, j), k in edges.items())


def all_derivatives(native, y, w, edges):
    """All full-action partials divided by 38; no boundary pullback."""
    py = [native.I() for _ in y]
    pw = [native.I(Q(1, 2)) for _ in w]
    for (i, j), k in edges.items():
        dt = y[j] - y[i]
        flow = k*w[j]*dt / 19
        py[i] -= flow
        py[j] += flow
        pw[j] += k*dt*dt / 38
    return py, pw


def boundary_components(native, y, w, edges, terminal):
    py, pw = all_derivatives(native, y, w, edges)
    result = {f"y{i}": py[i] for i in HELD}
    result.update({f"w{i}": pw[i] for i in HELD})
    result["tau"], result["W"] = py[terminal], pw[terminal]
    return {name: result[name] for name in BOUNDARY_ORDER}


def early_parts(native, y, w, edges, prep):
    """Split each early clock derivative into common held-only and free terms."""
    held_only, remainder, term_register = {}, {}, {}
    for site in EARLY:
        common, free = native.I(), native.I()
        terms = []
        for (i, j), k in edges.items():
            if site not in (i, j):
                continue
            sign = Q(1 if site == j else -1, 19)
            # Every incoming early term and every held-only outgoing term
            # uses the old collar. New terminals have no early incident edge.
            if i in HELD and j in HELD:
                common += sign*k*w[j]*(y[j]-y[i])
                continue
            assert i == site and j in prep.clocks, (site, i, j)
            if j in ZERO:
                assert w[j].l == w[j].h == 0
                continue
            term = sign*k*w[j]*(y[j]-y[i])
            free += term
            terms.append({"target": j, "coefficient_over_19": str(sign*k),
                          "polynomial": f"w{j}*(y{j}-y{site})"})
        held_only[f"y{site}"] = common
        remainder[f"y{site}"] = free
        term_register[f"y{site}"] = terms
    return held_only, remainder, term_register


def finite_difference_check(native, y, w, edges, terminal):
    """Exact rational identity control only; midpoint is not a box substitute."""
    yy, ww = [v.mid() for v in y], [v.mid() for v in w]
    derivatives = boundary_components(native, list(map(native.I, yy)), list(map(native.I, ww)), edges, terminal)
    h = Q(1, 1024)
    coords = [(f"y{i}", yy, i) for i in EARLY] + [(f"w{i}", ww, i) for i in EARLY]
    coords += [(f"y{i}", yy, i) for i in LATE] + [(f"w{i}", ww, i) for i in LATE]
    coords += [("tau", yy, terminal), ("W", ww, terminal)]
    for name, values, idx in coords:
        values[idx] += h
        plus = action_point(yy, ww, edges)
        values[idx] -= 2*h
        minus = action_point(yy, ww, edges)
        values[idx] += h
        exact = (plus-minus)/(76*h)
        assert derivatives[name].l == exact == derivatives[name].h, name
    return len(coords)


def original_fields(native, pair, side, power, centre, radii, prep):
    return native.fields(pair, side, power,
                         [native.I(v-r, v+r) for v, r in zip(centre, radii, strict=True)], prep)


def case_run(native, pair, reference, name, source_record, frozen):
    label, side, power_text = name.split("_")
    n, power = int(label[1:]), int(power_text)
    prep = native.Preparation(tuple(range(23, n-1)), n-1)
    order, edges = native.build_order(pair, reference, prep)
    centre = list(map(Q, source_record["centre"]))
    assert centre == list(map(Q, frozen["stored_centre"]))
    radii = list(map(Q, frozen["original_radii"]))
    assert radii == [Q(1, 10**7)]*len(prep.clocks) + [Q(1, 10**10)]*len(prep.weights)
    pre = [[(int(j), Q(value)) for j, value in row] for row in frozen["rational_preconditioner"]]
    assert len(pre) == len(centre) == len(radii)
    centre_fields = native.fields(pair, side, power, list(map(native.I, centre)), prep)
    f, _ = native.rows(*centre_fields, edges, prep)
    residual = [native.dot(row, f).mag() for row in pre]
    initial_y, initial_w = original_fields(native, pair, side, power, centre, radii, prep)
    initial_radii = radii.copy()
    assert all((initial_y[j]-initial_y[i]).l > 0 for i, j in order)
    assert all(initial_w[i].l > 0 for i in set(range(n))-set(ZERO))
    assert all(initial_w[i].l == initial_w[i].h == 0 for i in ZERO)
    logs = []
    originally_tightened = source_record["tightening"] is not None
    assert originally_tightened == bool(frozen["replayed_tightening_steps"])
    if originally_tightened:
        assert len(source_record["tightening"]["radien"]) == 5
    initial_q = initial_b = None
    for step in range(5):
        y, w = original_fields(native, pair, side, power, centre, radii, prep)
        _, jac = native.rows(y, w, edges, prep)
        cols = list(zip(*jac, strict=True))
        error = [sum((native.I(int(i == j))-native.dot(row, col)).mag()*radii[j]
                     for j, col in enumerate(cols)) for i, row in enumerate(pre)]
        image = [a+b for a, b in zip(error, residual, strict=True)]
        q_rows = [a/r for a, r in zip(error, radii, strict=True)]
        b_rows = [a/r for a, r in zip(image, radii, strict=True)]
        if step == 0:
            assert max(q_rows) < 1 and max(b_rows) < 1, name
            initial_q, initial_b = max(q_rows), max(b_rows)
            assert upper(initial_q) == Q(frozen["contraction_upper"]), name
            assert upper(initial_b) == Q(frozen["image_upper"]), name
            assert native.interval(native.I(initial_q))[1] == source_record["certificate"]["Kontraktionsnorm_oben"]
            assert native.interval(native.I(initial_b))[1] == source_record["certificate"]["Bildnorm_oben"]
        image_outward = [Q(max(1, ceil(v*10**28)), 10**28) for v in image]
        assert all(v <= bound for v, bound in zip(image, image_outward, strict=True))
        next_radii = [min(r, bound) for r, bound in zip(radii, image_outward, strict=True)]
        assert all(0 < new <= old for old, new in zip(radii, next_radii, strict=True))
        if originally_tightened:
            assert next_radii == list(map(Q, source_record["tightening"]["radien"][step])), (name, step)
            assert next_radii == list(map(Q, frozen["replayed_tightening_steps"][step]["radii"])), (name, step)
        logs.append({"iteration": step+1, "input_radii": list(map(str, radii)),
                     "image_upper_outward": list(map(str, image_outward)),
                     "output_radii": list(map(str, next_radii)),
                     "unchanged_radius_count": sum(a == b for a, b in zip(radii, next_radii, strict=True)),
                     "proof": "For each shared p, every retained root x obeys abs(x-z0)<=abs(A F(z0,p))+abs(I-A J(X,p))*rho; intersect with the existing centered box after upward rounding.",
                     "root_retention": "PASS_UNIFORM_OVER_HELD_PARAMETER_BOX",
                     "historical_step_reproduced": originally_tightened})
        radii = next_radii
    final_y, final_w = original_fields(native, pair, side, power, centre, radii, prep)
    assert all(a.l <= b.l <= b.h <= a.h for old, new in ((initial_y, final_y), (initial_w, final_w))
               for a, b in zip(old, new, strict=True))
    final_state = state(side, order, edges, final_y, final_w)
    if originally_tightened:
        assert final_state == source_record["state"], name
        assert radii == list(map(Q, frozen["final_archive_radii"])), name
    else:
        assert state(side, order, edges, initial_y, initial_w) == source_record["state"], name
    assert all((final_y[j]-final_y[i]).l > 0 for i, j in order)
    assert all(final_w[i].l > 0 for i in set(range(n))-set(ZERO))
    assert all(final_w[i].l == final_w[i].h == 0 for i in ZERO)
    for key, sites, values in (("y", HELD, final_y), ("w", HELD+ZERO, final_w)):
        for i in sites:
            assert values[i].data() == source_record["state"][key][i]
    assert final_y[-1].data() == ["2", "2"]
    assert final_w[-1].data() == [str(Q(1, 2**power))]*2
    covectors = boundary_components(native, final_y, final_w, edges, prep.terminal)
    py, pw = all_derivatives(native, final_y, final_w, edges)
    # Compatibility controls on interval enclosures; zero containment alone is
    # not used as either a stationarity proof or a boundary equality proof.
    assert all(py[i].l <= 0 <= py[i].h for i in prep.clocks)
    assert all(pw[i].l <= 0 <= pw[i].h for i in prep.weights)
    balance = sum((covectors[f"y{i}"] for i in HELD), native.I()) + covectors["tau"]
    assert balance.l <= 0 <= balance.h
    held_only, remainder, terms = early_parts(native, final_y, final_w, edges, prep)
    derivative_controls = finite_difference_check(native, final_y, final_w, edges, prep.terminal)
    record = {"n": n, "side": side, "power": power,
              "source_group": source_record["group"],
              "source_record": {"file": source_record["source"], "pointer": source_record["source_pointer"]},
              "free_clock_sites": list(prep.clocks), "free_weight_sites": list(prep.weights),
              "held_clock_sites": list(HELD), "fixed_zero_stratum_sites": list(ZERO),
              "stored_centre": list(map(str, centre)), "original_radii": list(map(str, initial_radii)),
              "rational_preconditioner": frozen["rational_preconditioner"],
              "preconditioner_sha256": sha256(canonical(frozen["rational_preconditioner"])).hexdigest(),
              "original_contraction_upper": str(upper(initial_q)),
              "original_image_upper": str(upper(initial_b)),
              "initial_uniform_full_certificate": "PASS",
              "tightening_kind": "REPLAY_FIVE_ARCHIVED_STEPS" if originally_tightened else "FIVE_NEW_CONTRACT_AUTHORIZED_STEPS",
              "tightening_steps": logs, "final_radii": list(map(str, radii)),
              "final_state": final_state,
              "final_state_sha256": sha256(canonical(final_state)).hexdigest(),
              "covectors": {k: v.data() for k, v in covectors.items()},
              "covectors_decimal_outer_18": {k: decimal_outer(v.data()) for k, v in covectors.items()},
              "early_common_held_only": {k: v.data() for k, v in held_only.items()},
              "early_clock_remainders": {k: v.data() for k, v in remainder.items()},
              "early_remainder_terms": terms,
              "clock_balance_interval_control": balance.data(),
              "clock_balance_algebraic_identity": "sum all clock partials is identically zero; full free stationarity leaves the nine held clock partials",
              "finite_difference_exact_checks": derivative_controls,
              "finite_difference_scope": "exact identity control at a rational test point only; no interval is replaced by a midpoint",
              "quantifier": "For every held parameter tuple p in the original full Cartesian box, the unique original full stationary root lies in final_state and its boundary covector lies in each listed interval."}
    return record


def comparisons(native, cases):
    result = {}
    for side in ("heavy", "light"):
        for power in range(20, 28):
            a, b = cases[f"N25_{side}_{power}"], cases[f"N26_{side}_{power}"]
            sa, sb = a["final_state"], b["final_state"]
            shared = {}
            for field in ("y", "w"):
                for site in HELD:
                    assert sa[field][site] == sb[field][site], (side, power, field, site)
                    shared[f"{field}{site}"] = sa[field][site]
            assert sa["y"][-1] == sb["y"][-1] and sa["w"][-1] == sb["w"][-1]
            shared["tau"], shared["W"] = sa["y"][-1], sa["w"][-1]
            ea = {(i, j): Q(k) for i, j, k in sa["coeff"]}
            eb = {(i, j): Q(k) for i, j, k in sb["coeff"]}
            common_edges = {edge: k for edge, k in ea.items() if edge[0] in HELD and edge[1] in HELD}
            assert common_edges == {edge: k for edge, k in eb.items() if edge[0] in HELD and edge[1] in HELD}
            # Incoming edges to early weight slots are entirely in the same
            # early ideal. This is exact polynomial equality over shared P.
            weight_equalities = {}
            clock_differences = {}
            for i in EARLY:
                incoming_a = {(h, j): k for (h, j), k in ea.items() if j == i}
                incoming_b = {(h, j): k for (h, j), k in eb.items() if j == i}
                assert incoming_a == incoming_b
                assert all(h in EARLY for h, _ in incoming_a)
                weight_equalities[f"w{i}"] = {"status": "EXACT_EQUAL", "bounds": ["0", "0"],
                                                "proof": "identical full-action polynomial in the same early held clock slots"}
                key = f"y{i}"
                assert a["early_common_held_only"][key] == b["early_common_held_only"][key]
                rem_a = native.I(*a["early_clock_remainders"][key])
                rem_b = native.I(*b["early_clock_remainders"][key])
                delta = rem_b-rem_a
                raw = native.I(*b["covectors"][key])-native.I(*a["covectors"][key])
                assert raw.l <= delta.l <= delta.h <= raw.h
                status = "UNIFORMLY_SEPARATED" if delta.h < 0 or delta.l > 0 else "OPEN"
                margin = delta.l if delta.l > 0 else -delta.h if delta.h < 0 else Q(0)
                clock_differences[key] = {"bounds": delta.data(), "decimal_outer_18": decimal_outer(delta.data()),
                                           "status": status, "raw_uncancelled_bounds": raw.data(),
                                           "absolute_separation_lower": str(margin),
                                           "sign": "POSITIVE" if delta.l > 0 else "NEGATIVE" if delta.h < 0 else "UNRESOLVED"}
            separated = [k for k, v in clock_differences.items() if v["status"] == "UNIFORMLY_SEPARATED"]
            result[f"{side}_{power}"] = {"family": side, "power": power, "W": str(Q(1, 2**power)),
                                         "orientation": "N26 minus N25", "shared_parameter_box": shared,
                                         "fixed_zero_stratum": list(ZERO),
                                         "common_held_only_edge_coefficients": [[i, j, str(k)] for (i, j), k in sorted(common_edges.items())],
                                         "clock_differences": clock_differences, "weight_differences": weight_equalities,
                                         "pair_status": "UNIFORMLY_SEPARATED" if separated else "OPEN",
                                         "separating_components": separated,
                                         "quantifier": "For every same p in the shared held box, and the same positive scale s, the two respective stationary roots satisfy these differences. The product enclosure over X25 x X26 x P is conservative.",
                                         "no_equality_from_overlap": True}
    return result


def run(source):
    provenance = verify_source(source)
    prior = load_module("pinned_covector_source_mapping", source / "audit_herkunft/herkunft_pruefen.py")
    native = prior.native_module(source / "audit_herkunft/source")
    pair, reference, records = prior.source_records(source / "audit_herkunft/source", native)
    certificates = read(source / "audit_herkunft/Zertifikatsregister.json")["replayed_archived_certificates"]
    assert set(records) == set(certificates)
    cases = {}
    for name, record in sorted(records.items()):
        cases[name] = case_run(native, pair, reference, name, record, certificates[name])
        print("PASS boundary intervals", name, flush=True)
    pairs = comparisons(native, cases)
    clock_counts = Counter(v["status"] for pair_result in pairs.values() for v in pair_result["clock_differences"].values())
    pair_counts = Counter(p["pair_status"] for p in pairs.values())
    sign_counts = Counter(v["sign"] for p in pairs.values() for v in p["clock_differences"].values())
    margins = [Q(v["absolute_separation_lower"]) for p in pairs.values() for v in p["clock_differences"].values()
               if v["status"] == "UNIFORMLY_SEPARATED"]
    max_width = max(Q(bounds[1])-Q(bounds[0]) for c in cases.values() for bounds in c["covectors"].values())
    summary = {"schema": "early_boundary_covectors_interval_summary_v0_1", "source_commit": SOURCE_COMMIT,
               "full_certificates_replayed": len(cases), "covector_components": sum(len(c["covectors"]) for c in cases.values()),
               "pairs": len(pairs), "clock_difference_checks": sum(len(p["clock_differences"]) for p in pairs.values()),
               "exact_early_weight_equalities_by_pair": sum(len(p["weight_differences"]) for p in pairs.values()),
               "symbolic_early_weight_component_identities": 4,
               "five_steps_cases": len(cases), "total_image_steps": sum(len(c["tightening_steps"]) for c in cases.values()),
               "replayed_historical_steps": sum(step["historical_step_reproduced"] for c in cases.values() for step in c["tightening_steps"]),
               "new_contract_authorized_steps": sum(not step["historical_step_reproduced"] for c in cases.values() for step in c["tightening_steps"]),
               "clock_difference_status_counts": dict(sorted(clock_counts.items())), "pair_status_counts": dict(sorted(pair_counts.items())),
               "clock_sign_counts": dict(sorted(sign_counts.items())),
               "minimum_separation_lower_exact": str(min(margins)) if margins else None,
               "minimum_separation_lower_decimal_18": decimal_outer([min(margins)]*2)[0] if margins else None,
               "maximum_covector_interval_width": str(max_width),
               "finite_difference_exact_checks": sum(c["finite_difference_exact_checks"] for c in cases.values()),
               "clock_balance_interval_controls": len(cases),
               "source_files_verified": len(provenance["verified_files"]),
               "root_search": "NOT_RUN", "adaptive_refinement": "NOT_RUN", "new_scale_choice": "NONE",
               "kernel": "archived_pairs only; six original modifications remain model assumptions",
               "P3": "HOLD", "pilot_radii": "8 NOT_RUN", "P3_checkpoints": "60 NOT_RUN",
               "physical_initial_preparation": "NOT_DERIVED", "physical_momentum": "NOT_DERIVED", "retarded_dynamics": "NOT_DERIVED"}
    assert summary["covector_components"] == 576 and summary["clock_difference_checks"] == 64
    assert summary["replayed_historical_steps"] == 45 and summary["new_contract_authorized_steps"] == 115
    registry = {"schema": "early_boundary_covectors_interval_register_v0_1", "source_commit": SOURCE_COMMIT,
                "boundary_order": BOUNDARY_ORDER, "normalization": "p_y=partial_y Q/38; p_w=partial_w Q/38; p_T=p_y/s, same s>0; s^2=2/(19a)",
                "orientation": "N26 minus N25", "clock_balance": "sum p_y at old held clock slots plus p_tau = 0 on the full stationary branch",
                "rounding": "all operations rational; upward image radius rounding on grid 10^-28; stored covector endpoints exact fractions",
                "cases": cases, "comparisons": pairs, "summary": summary}
    return registry, summary, provenance


def main():
    if not __debug__:
        raise SystemExit("Run without -O: exact assertions are required.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, default=ROOT.parent / "quellen/vorstudie")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    values = run(args.source_root)
    for filename, value in zip(OUTPUTS, values, strict=True):
        data = json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2) + "\n"
        path = ROOT / filename
        if args.write:
            path.write_text(data, encoding="utf-8")
        else:
            assert path.read_text(encoding="utf-8") == data, filename
    print(json.dumps(values[1], ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
