"""Integrate new exact certificates without changing any archived decision."""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Active assertions are required.")
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
STATUS = "UNIFORM_RANK_FOUR_VIA_FIXED_BLOCK_NORM"


def read(name):
    return json.loads((ROOT/name).read_text())


def build():
    main = read("Blocknormregister.json")
    independent = read("audit_unabhaengig/Unabhaengiges_Register.json")
    old = read("quellen/vorstudie/audit_intervalle/Antwortregister.json")
    assert main["execution_status"] == independent["execution_status"] == "PASS"
    assert set(main["cases"]) == set(independent["cases"]) == {k for k,v in old["cases"].items() if v["minor_status"]=="OPEN"}
    mappings = {"B":"B", "B_sha256":"B_sha256", "B0":"B0", "det_B0":"det_B0", "P4":"P4", "Z":"Z",
                "row_norms":"row_sums", "r4":"r4", "status":"status", "det_B0_sign":"midpoint_det_sign",
                "certified_determinant_sign":"uniform_determinant_sign"}
    for name,c in main["cases"].items():
        check = independent["cases"][name]
        for key, other in mappings.items():
            assert c[key] == check[other], (name,key)
        assert c["B"] == [r[:4] for r in old["cases"][name]["response_bounds"]]
        assert c["original_leibniz_interval"] == old["cases"][name]["minor_bounds"]
        assert c["status"] == STATUS and 0 <= Fraction(c["r4"]) < 1
        assert Fraction(c["r4_decimal_outer_12"][0]) <= Fraction(c["r4"]) <= Fraction(c["r4_decimal_outer_12"][1])
    combined = {}
    for name,c in old["cases"].items():
        if c["minor_status"] == "UNIFORM_RANK_FOUR":
            combined[name] = {"certificate":"ORIGINAL_FIXED_LEIBNIZ_INTERVAL", "sign":c["minor_sign"], "rank":4}
        else:
            new = main["cases"][name]
            combined[name] = {"certificate":STATUS,"sign":new["certified_determinant_sign"], "rank":4}
    signs = dict(sorted(Counter(c["sign"] for c in combined.values()).items()))
    assert signs == {"NEGATIVE":18,"POSITIVE":14}
    max_case = max(main["cases"],key=lambda k:Fraction(main["cases"][k]["r4"]))
    minimum_margin_case = min(main["cases"],key=lambda k:Fraction(main["cases"][k]["one_minus_r4"]))
    assert max_case == minimum_margin_case == "N25_light_20"
    for m in (20,21):
        assert combined[f"N26_light_{m}"]["sign"] == "NEGATIVE"
    for m in range(22,28):
        assert combined[f"N26_light_{m}"]["sign"] == "POSITIVE"
    for key in ("old_response_intervals_changed","new_response_intervals","new_image_cuts","new_parameter_points","new_roots","other_minors","numeric_scale_choices","new_quantitative_determinant_bounds"):
        assert main["summary"][key] == 0
    return {
        "schema":"fixed_block_norm_integration_v0_1", "execution_status":"PASS",
        "source_commit":main["source_commit"], "source_pr":466,
        "completed_contract":"FIXED_EIGHT_CASE_P4_BLOCK_NORM_EXECUTED",
        "previous_rank_counts":{"UNIFORM_RANK_FOUR":24,"OPEN":8},
        "new_rank_counts":{STATUS:8},
        "combined_rank_counts":{"UNIFORM_RANK_FOUR":32,"OPEN":0},
        "combined_sign_counts":signs, "combined_cases":combined,
        "max_r4_case":max_case,"max_r4":main["cases"][max_case]["r4"],
        "max_r4_decimal_outer_12":main["cases"][max_case]["r4_decimal_outer_12"],
        "minimum_one_minus_r4":main["cases"][max_case]["one_minus_r4"],
        "exact_cross_checks":{"B_intervals":128,"B0_entries":128,"auxiliary_determinants":8,
                              "P4_entries":128,"Z_intervals":128,"row_sums":32,"norm_decisions":8,"canonical_B_hashes":8},
        "counts":main["summary"],
        "source_files":136,
        "sign_qualification":"N26_light m=20,21 negative; m=22,...,27 positive. No connected stationary continuation or intermediate singularity established.",
        "normalization":"All four-clock blocks scale by s^-2 for fixed s>0; rank and determinant sign are invariant. No numerical s selected.",
        "scope":"Only named stationary archived_pairs boxes and eight discrete terminal weights. Formal local derivatives do not enlarge singleton parameter domains.",
        "next_contract":"NEXT_CONTRACT_NOT_RUN",
        "physical_boundary_impulse":"NOT_DERIVED","physical_material_transfer":"NOT_DERIVED",
        "common_physical_initial_preparation":"NOT_PROVED","retarded_dynamics":"NOT_DERIVED",
        "P3":"HOLD","pilot_radii":"8 NOT_RUN","P3_checkpoints":"60 NOT_RUN"
    }


def main():
    p=argparse.ArgumentParser(description=__doc__)
    mode=p.add_mutually_exclusive_group();mode.add_argument("--write",action="store_true");mode.add_argument("--check",action="store_true")
    args=p.parse_args()
    if args.write:
        assert not (ROOT/"SHA256SUMS").exists()
    result=build(); raw=(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+"\n").encode()
    path=ROOT/"Integrationsregister.json"
    if args.write:
        path.write_bytes(raw)
    else:
        assert path.read_bytes()==raw
    print(json.dumps({"execution_status":"PASS","combined_rank_counts":result["combined_rank_counts"],
                      "combined_sign_counts":result["combined_sign_counts"],"max_r4_outer":result["max_r4_decimal_outer_12"],
                      "register_sha256":sha256(raw).hexdigest()},sort_keys=True))


if __name__=="__main__":
    main()
