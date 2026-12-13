"""Read-only full replay, including the byte-preserved previous study.

--write-reference assembles the deterministic validation reference before
sealing. It does not run the full replay and never claims an observed replay.
Ordinary execution verifies all stages, matches the reference, and emits the
actual PASS result without modifying any file or mtime.
"""
from __future__ import annotations
import argparse
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Active assertions are required; Python -O is unsupported.")
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
STEPS = (
    ("136 unveraenderte Quellen und veroeffentlichter Vertrag", "quellen_pruefen.py", [], 60),
    ("Vollstaendige vorherige Randantwortstudie", "quellen/vorstudie/alles_pruefen.py", [], 900),
    ("Acht exakte direkte Blocknormrechnungen", "blocknorm_pruefen.py", ["--check"], 60),
    ("Getrennte Mittelpunkt-Radius-Gegenrechnung", "audit_unabhaengig/unabhaengig_pruefen.py", ["--check"], 60),
    ("Exakter nachgelagerter Registervergleich", "audit_unabhaengig/vergleichen.py", ["--check"], 60),
    ("Gemeinsame Bilanz und Geltungsgrenzen", "integration_pruefen.py", ["--check"], 60),
    ("Vollstaendiger eigenstaendiger HTML-Bericht", "bericht_bauen.py", ["--check"], 60),
)


def safe_name(name):
    assert isinstance(name,str) and name and not any(c in name for c in "\n\r\\")
    p=Path(name)
    assert not p.is_absolute() and ".." not in p.parts and p.as_posix()==name


def files():
    result={}
    for folder, dirs, names in os.walk(ROOT,followlinks=False):
        base=Path(folder)
        for name in (*dirs,*names):
            assert not (base/name).is_symlink(), "No symlinks in the study"
        for name in names:
            p=base/name;rel=p.relative_to(ROOT)
            assert "__pycache__" not in rel.parts and p.suffix not in (".pyc",".pyo")
            safe_name(rel.as_posix())
            if rel==Path("SHA256SUMS"):
                continue
            result[rel.as_posix()]=p.read_bytes()
    return dict(sorted(result.items()))


def metadata():
    return {name:(ROOT/name).stat().st_mtime_ns for name in files()}


def manifest_check():
    values=files();path=ROOT/"SHA256SUMS"
    assert path.is_file() and not path.is_symlink(), "A full seal is required"
    manifest=path.read_bytes();entries={}
    for line in manifest.decode().splitlines():
        match=re.fullmatch(r"([0-9a-f]{64})  (.+)",line)
        assert match
        digest,name=match.groups();safe_name(name)
        assert name not in entries
        entries[name]=digest
    assert set(entries)==set(values), "Manifest membership differs"
    for name,raw in values.items():
        assert sha256(raw).hexdigest()==entries[name],name
    return manifest, values


def read(name):
    return json.loads((ROOT/name).read_text())


def reference():
    integrated=read("Integrationsregister.json")
    assert integrated["execution_status"]=="PASS"
    assert integrated["combined_rank_counts"]=={"UNIFORM_RANK_FOUR":32,"OPEN":0}
    assert integrated["combined_sign_counts"]=={"NEGATIVE":18,"POSITIVE":14}
    environment=read("Laufumgebung.json")
    import sympy,mpmath
    assert sympy.__version__==environment["sympy_version"]=="1.14.0"
    assert mpmath.__version__==environment["mpmath_version"]=="1.3.0"
    spec=importlib.util.spec_from_file_location("blocknorm_html_reference",ROOT/"bericht_bauen.py")
    renderer=importlib.util.module_from_spec(spec);spec.loader.exec_module(renderer)
    _,html_check=renderer.build()
    comparison=read("audit_unabhaengig/Vergleichsregister.json")
    contract=(ROOT/"Anschlussvertrag.md").read_text()
    assert "NEXT_CONTRACT_NOT_RUN" in contract
    artifact_hashes={name:sha256(raw).hexdigest() for name,raw in files().items() if name!="Validierung.json"}
    return {
        "schema":"fixed_block_norm_validation_reference_v0_1",
        "record_role":"DETERMINISTIC_REFERENCE_FOR_READ_ONLY_REPLAY",
        "execution_note":"This file describes expected verified results. Actual execution status is emitted only after all seven replay stages succeed.",
        "expected_execution_status":"PASS",
        "completed_contract":integrated["completed_contract"],
        "source_commit":integrated["source_commit"],"source_pr":466,
        "previous_rank_counts":integrated["previous_rank_counts"],
        "new_rank_counts":integrated["new_rank_counts"],
        "combined_rank_counts":integrated["combined_rank_counts"],
        "combined_sign_counts":integrated["combined_sign_counts"],
        "max_r4_case":integrated["max_r4_case"],"max_r4":integrated["max_r4"],
        "max_r4_decimal_outer_12":integrated["max_r4_decimal_outer_12"],
        "exact_cross_checks":integrated["exact_cross_checks"],
        "counts":integrated["counts"],
        "source_integrity":{"source_files":136,"source_manifest_entries":135},
        "reproduction_steps":[{"title":title,"script":script,"required_status":"PASS"} for title,script,_,_ in STEPS],
        "html_quality_assurance":html_check,
        "independent_comparison_sha256":sha256((ROOT/"audit_unabhaengig/Vergleichsregister.json").read_bytes()).hexdigest(),
        "artifact_sha256":artifact_hashes,
        "physical_boundary_impulse":"NOT_DERIVED","physical_material_transfer":"NOT_DERIVED",
        "retarded_dynamics":"NOT_DERIVED","common_physical_initial_preparation":"NOT_PROVED",
        "P3":"HOLD","pilot_radii":"8 NOT_RUN","P3_checkpoints":"60 NOT_RUN",
        "next_contract":"NEXT_CONTRACT_NOT_RUN",
        "next_contract_sha256":sha256((ROOT/"Anschlussvertrag.md").read_bytes()).hexdigest(),
        "independence_limit":"Separate internal implementations on shared pinned data and Python Fraction arithmetic; no external replication or proof assistant."
    }


def encoded(value):
    return (json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+"\n").encode()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-reference",action="store_true")
    args=parser.parse_args()
    if args.write_reference:
        assert not (ROOT/"SHA256SUMS").exists(), "Do not change a sealed study"
        raw=encoded(reference())
        (ROOT/"Validierung.json").write_bytes(raw)
        print(json.dumps({"assembly":"REFERENCE_WRITTEN","full_replay":"NOT_RUN_BY_THIS_COMMAND",
                          "reference_sha256":sha256(raw).hexdigest()},sort_keys=True))
        return
    before_manifest,before=manifest_check();before_meta=metadata()
    manifest_mtime=(ROOT/"SHA256SUMS").stat().st_mtime_ns
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",PYTHONHASHSEED="0")
    for title,script,extra,timeout in STEPS:
        print("Pruefe: "+title,flush=True)
        result=subprocess.run([sys.executable,"-B",str(ROOT/script),*extra],cwd=ROOT,env=env,
                              capture_output=True,text=True,timeout=timeout)
        if result.returncode:
            print(result.stdout,end="");print(result.stderr,end="",file=sys.stderr)
            raise AssertionError("Replay failed: "+script)
        print("PASS: "+title,flush=True)
    expected=encoded(reference())
    assert (ROOT/"Validierung.json").read_bytes()==expected,"Validation reference differs"
    after_manifest,after=manifest_check();after_meta=metadata()
    assert before_manifest==after_manifest and before==after, "Replay changed bytes or file membership"
    assert before_meta==after_meta and manifest_mtime==(ROOT/"SHA256SUMS").stat().st_mtime_ns, "Replay changed mtimes"
    print(json.dumps({"schema":"fixed_block_norm_observed_replay_v0_1","execution_status":"PASS",
                      "replay_mode":"READ_ONLY_ALL_SEVEN_STAGES","stages":len(STEPS),
                      "package_files":len(after)+1,"source_files":136,
                      "scientific_cases":8,"new_rank_four":8,"combined_rank_four":32,
                      "bytes_membership_and_mtimes":"UNCHANGED","P3":"HOLD",
                      "pilot_radii":"8 NOT_RUN","P3_checkpoints":"60 NOT_RUN",
                      "validation_reference_sha256":sha256(expected).hexdigest(),
                      "manifest_sha256":sha256(after_manifest).hexdigest()},sort_keys=True))


if __name__=="__main__":
    main()
