"""Post-calculation exact comparison; this is not part of either derivation.

Both sealed result records are read only after independent calculation.
The default and --check reproduce this comparison without writing.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Active assertions are required; Python -O is unsupported.")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PIN = "ded9abfab3e895056fa1b426dabdad7359c6948d59dd148a50570fc89cbcb0f8"
CASE_ORDER = tuple(f"N{n}_{family}_{m}" for n in (25, 26)
                   for family in ("heavy", "light") for m in (20, 21))


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def compare(main, independent):
    assert main["execution_status"] == independent["execution_status"] == "PASS"
    assert main["source_register_sha256"] == independent["source_register_sha256"] == PIN
    assert tuple(main["case_order"]) == CASE_ORDER
    assert tuple(sorted(main["cases"])) == tuple(sorted(independent["cases"])) == CASE_ORDER
    direct_fields = ("B", "B0", "B_sha256", "det_B0", "P4", "Z", "r4", "status",
                     "family", "n", "power", "terminal_weight")
    field_map = {"row_norms": "row_sums", "det_B0_sign": "midpoint_det_sign",
                 "certified_determinant_sign": "uniform_determinant_sign",
                 "original_leibniz_interval": "old_minor_bounds",
                 "previous_minor_status": "old_minor_status"}
    rows = {}
    for name in CASE_ORDER:
        a, b = main["cases"][name], independent["cases"][name]
        for field in direct_fields:
            assert a[field] == b[field], (name, field)
        for key_main, key_independent in field_map.items():
            assert a[key_main] == b[key_independent], (name, key_main, key_independent)
        assert a["rows"] == independent["rows"] == ["p_y0", "p_y1", "p_y2", "p_y3"]
        assert a["columns"] == independent["columns"] == ["y7", "y8", "y9", "y10"]
        assert a["left_inverse_identity"] == a["right_inverse_identity"] == "PASS"
        assert b["inverse_identities"] == "P4_B0_AND_B0_P4_EXACT_IDENTITY"
        assert a["one_minus_r4"] == str(1 - F(b["r4"]))
        assert F(a["r4_decimal_outer_12"][0]) <= F(a["r4"]) <= F(a["r4_decimal_outer_12"][1])
        assert F(b["r4_decimal_outer_18"][0]) <= F(b["r4"]) <= F(b["r4_decimal_outer_18"][1])
        assert F(a["r4_decimal_outer_12"][0]) <= F(b["r4_decimal_outer_18"][0])
        assert F(b["r4_decimal_outer_18"][1]) <= F(a["r4_decimal_outer_12"][1])
        # Check the independent radius data against the unchanged endpoints.
        for i in range(4):
            for j in range(4):
                low, high = (F(x) for x in b["B"][i][j])
                assert str((high - low) / 2) == b["radius_D"][i][j]
        rows[name] = {"status": "EXACT_MATCH", "B_sha256": a["B_sha256"],
                      "r4": a["r4"], "certified_determinant_sign": a["certified_determinant_sign"],
                      "rank_decision": a["status"]}
    return {"cases": rows, "counts": {
        "cases": 8, "block_interval_entries": 128, "block_rational_endpoints": 256,
        "block_hashes": 8, "midpoint_entries": 128, "midpoint_determinants": 8,
        "inverse_entries": 128, "deviation_interval_entries": 128,
        "deviation_rational_endpoints": 256, "row_norms": 32, "r4_values": 8,
        "primary_rational_scalar_comparisons": 816,
        "rank_decisions": 8, "uniform_sign_decisions": 8,
        "preserved_original_minor_interval_endpoints": 16, "one_minus_r4_values": 8,
        "directed_decimal_enclosure_pairs": 16,
    }}


def mutation_controls(main, independent):
    # Failure controls alter only fresh in-memory objects, never source files.
    def copy(value):
        return json.loads(json.dumps(value))

    def must_reject(mutant):
        try:
            compare(mutant, independent)
        except (AssertionError, KeyError):
            return
        raise AssertionError("Altered comparison input was not rejected")

    c = copy(main); c["source_register_sha256"] = "0" * 64; must_reject(c)
    c = copy(main); del c["cases"][CASE_ORDER[0]]["P4"]; must_reject(c)
    c = copy(main); c["cases"][CASE_ORDER[0]]["Z"][0][0][0] = "0"; must_reject(c)
    c = copy(main); c["cases"][CASE_ORDER[0]]["certified_determinant_sign"] = "POSITIVE"; must_reject(c)
    return {"source_pin_mismatch": "REJECTED", "missing_required_inverse": "REJECTED",
            "changed_deviation_endpoint": "REJECTED", "changed_uniform_sign": "REJECTED"}


def build():
    paths = {"main_register": ROOT / "Blocknormregister.json",
             "independent_register": HERE / "Unabhaengiges_Register.json"}
    raw = {name: path.read_bytes() for name, path in paths.items()}
    main, independent = (json.loads(raw[name]) for name in ("main_register", "independent_register"))
    comparison = compare(main, independent)
    return {
        "schema": "fixed_block_norm_exact_comparison_v0_1", "execution_status": "PASS",
        "source_register_sha256": PIN,
        "input_sha256": {name: sha256(value).hexdigest() for name, value in raw.items()},
        "comparison_stage": "AFTER_SEPARATE_INDEPENDENT_CALCULATIONS",
        "main_method": "Full exact endpoint dot sums and Leibniz adjugate determinants",
        "independent_method": "Exact midpoint-radius propagation and recursive Laplace adjugate determinants",
        **comparison, "synthetic_mutation_controls": mutation_controls(main, independent),
        "comparison_uses_floating_point": False,
        "independence_limit": "Separate internal implementations on identical pinned scientific input; not external replication",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        assert not (ROOT / "SHA256SUMS").exists(), "Refusing to rewrite sealed study"
    paths = (ROOT / "Blocknormregister.json", HERE / "Unabhaengiges_Register.json")
    before = {path: (path.read_bytes(), path.stat().st_mtime_ns) for path in paths}
    data = build()
    blob = encode(data)
    output = HERE / "Vergleichsregister.json"
    if args.write:
        output.write_bytes(blob)
    else:
        assert output.read_bytes() == blob, "Comparison register differs"
    assert before == {path: (path.read_bytes(), path.stat().st_mtime_ns) for path in paths}
    print(json.dumps({"execution_status": "PASS", "mode": "WRITE" if args.write else "READ_ONLY_CHECK",
                      "comparison_sha256": sha256(blob).hexdigest(), **data["counts"]}, sort_keys=True))


if __name__ == "__main__":
    main()
