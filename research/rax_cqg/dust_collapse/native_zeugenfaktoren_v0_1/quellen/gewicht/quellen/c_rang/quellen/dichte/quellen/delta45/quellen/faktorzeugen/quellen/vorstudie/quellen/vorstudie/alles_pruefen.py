"""Read-only eight-stage replay including the complete unchanged previous study.

--write-reference only assembles a deterministic expected validation record.
It does not run these stages and is never evidence of an observed replay.
The default execution checks the full seal, runs all eight stages and checks
all bytes, file membership and mtimes before emitting an observed PASS.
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
    raise RuntimeError('Active assertions are required; Python -O is unsupported.')
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parent
STEPS=(
 ('164 unveraenderte Quellen und veroeffentlichter Vertrag','quellen_pruefen.py',[],60),
 ('Vollstaendige vorherige Blocknorm- und Randantwortstudie','quellen/vorstudie/alles_pruefen.py',[],900),
 ('Zwei vollstaendige symbolische gemischte Randkarten','gemischte_karte_pruefen.py',['--check'],180),
 ('Unabhaengige Fraction-Polynome und Kantenrechnung','audit_unabhaengig/unabhaengig_pruefen.py',['--check'],120),
 ('Vollstaendiger Vergleich nach getrennter Erstversiegelung','audit_unabhaengig/vergleichen.py',['--check'],60),
 ('Getrennte Blocktheorie und Variationspruefung','audit_theorie/theorie_pruefen.py',['--check'],180),
 ('Lokale Regularitaet, Datenbilanz und Geltungsgrenzen','integration_pruefen.py',['--check'],60),
 ('Vollstaendiger HTML-Bericht und lokale Beleglinks','bericht_bauen.py',['--check'],60),
)


def encoded(value):
    return (json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()


def safe_name(name):
    assert isinstance(name,str) and name and not any(c in name for c in '\n\r\\')
    p=Path(name);assert not p.is_absolute() and '..' not in p.parts and p.as_posix()==name


def files():
    result={}
    for directory,dirs,names in os.walk(ROOT,followlinks=False):
        folder=Path(directory)
        for name in (*dirs,*names):assert not (folder/name).is_symlink(),'No symlinks in the study'
        for name in names:
            path=folder/name;rel=path.relative_to(ROOT)
            assert '__pycache__' not in rel.parts and path.suffix not in ('.pyc','.pyo')
            safe_name(rel.as_posix())
            if rel==Path('SHA256SUMS'):continue
            result[rel.as_posix()]=path.read_bytes()
    return dict(sorted(result.items()))


def metadata():
    return {name:(ROOT/name).stat().st_mtime_ns for name in files()}


def manifest_check():
    values=files();path=ROOT/'SHA256SUMS'
    assert path.is_file() and not path.is_symlink(),'A complete seal is required'
    manifest=path.read_bytes();entries={}
    for line in manifest.decode().splitlines():
        match=re.fullmatch(r'([0-9a-f]{64})  (.+)',line);assert match
        digest,name=match.groups();safe_name(name);assert name not in entries
        entries[name]=digest
    assert set(entries)==set(values),'Manifest membership differs'
    for name,raw in values.items():assert sha256(raw).hexdigest()==entries[name],name
    return manifest,values


def reference():
    integrated=json.loads((ROOT/'Integrationsregister.json').read_text())
    assert integrated['execution_status']=='PASS'
    assert integrated['actual_equations']==66 and integrated['locally_regular_mixed_charts']==32
    environment=json.loads((ROOT/'Laufumgebung.json').read_text())
    import sympy,mpmath
    assert sympy.__version__==environment['sympy_version']=='1.14.0'
    assert mpmath.__version__==environment['mpmath_version']=='1.3.0'
    spec=importlib.util.spec_from_file_location('mixed_map_html_reference',ROOT/'bericht_bauen.py')
    renderer=importlib.util.module_from_spec(spec);spec.loader.exec_module(renderer)
    raw_html,qa=renderer.build()
    assert (ROOT/renderer.NAME).read_bytes()==raw_html
    assert 'NEXT_CONTRACT_NOT_RUN' in (ROOT/'Anschlussvertrag.md').read_text()
    artifact_hashes={name:sha256(raw).hexdigest() for name,raw in files().items() if name!='Validierung.json'}
    return {'schema':'mixed_boundary_map_validation_reference_v0_1',
      'record_role':'DETERMINISTIC_REFERENCE_FOR_READ_ONLY_REPLAY',
      'execution_note':'Expected verified results only; observed execution status is emitted after all eight stages complete.',
      'expected_execution_status':'PASS','completed_contract':integrated['completed_contract'],
      'source_commit':integrated['source_commit'],'source_pr':467,
      'symbolic_systems':2,'actual_equations':66,'mixed_unknown_jacobian_entries':2180,
      'mixed_input_jacobian_entries':1188,'preserved_full_hessian_entries':4420,
      'independent_exact_comparison':integrated['independent_exact_comparison'],
      'inherited_stationary_cases':32,'locally_regular_mixed_charts':32,
      'theory_abstract_matrix_identities':22,'data_balance':integrated['data_balance'],
      'source_integrity':{'source_files':164,'source_manifest_entries':163},
      'reproduction_steps':[{'title':title,'script':script,'required_status':'PASS'} for title,script,_,_ in STEPS],
      'html_quality_assurance':qa,'artifact_sha256':artifact_hashes,
      'independent_comparison_sha256':sha256((ROOT/'audit_unabhaengig/Vergleichsregister.json').read_bytes()).hexdigest(),
      'physical_boundary_impulse':'NOT_DERIVED','physical_material_transfer':'NOT_DERIVED',
      'retarded_dynamics':'NOT_DERIVED','common_physical_initial_preparation':'NOT_PROVED',
      'common_image_overlap':'NOT_PROVED','finite_inverse_neighborhood':'NOT_CERTIFIED',
      'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN',
      'next_contract':'NEXT_CONTRACT_NOT_RUN','next_contract_sha256':sha256((ROOT/'Anschlussvertrag.md').read_bytes()).hexdigest(),
      'independence_limit':'Separate internal SymPy and Fraction implementations on shared pinned raw data; no external replication or proof assistant.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--write-reference',action='store_true');args=parser.parse_args()
    if args.write_reference:
        assert not (ROOT/'SHA256SUMS').exists(),'Do not change a sealed study'
        raw=encoded(reference());(ROOT/'Validierung.json').write_bytes(raw)
        print(json.dumps({'assembly':'REFERENCE_WRITTEN','full_replay':'NOT_RUN_BY_THIS_COMMAND','reference_sha256':sha256(raw).hexdigest()},sort_keys=True))
        return
    before_manifest,before=manifest_check();before_meta=metadata();manifest_mtime=(ROOT/'SHA256SUMS').stat().st_mtime_ns
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0')
    for title,script,extra,timeout in STEPS:
        print('Pruefe: '+title,flush=True)
        result=subprocess.run([sys.executable,'-B',str(ROOT/script),*extra],cwd=ROOT,env=env,capture_output=True,text=True,timeout=timeout)
        if result.returncode:
            print(result.stdout,end='');print(result.stderr,end='',file=sys.stderr)
            raise AssertionError('Replay failed: '+script)
        print('PASS: '+title,flush=True)
    expected=encoded(reference());assert (ROOT/'Validierung.json').read_bytes()==expected,'Validation reference differs'
    after_manifest,after=manifest_check();after_meta=metadata()
    assert before_manifest==after_manifest and before==after,'Replay changed bytes or membership'
    assert before_meta==after_meta and manifest_mtime==(ROOT/'SHA256SUMS').stat().st_mtime_ns,'Replay changed mtimes'
    print(json.dumps({'schema':'mixed_boundary_map_observed_replay_v0_1','execution_status':'PASS',
      'replay_mode':'READ_ONLY_ALL_EIGHT_STAGES','stages':len(STEPS),'package_files':len(after)+1,
      'source_files':164,'symbolic_systems':2,'equations':66,'locally_regular_mixed_charts':32,
      'polynomial_cells_compared':7406,'rational_coefficient_terms_compared':5535,
      'bytes_membership_and_mtimes':'UNCHANGED','P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN',
      'validation_reference_sha256':sha256(expected).hexdigest(),'manifest_sha256':sha256(after_manifest).hexdigest()},sort_keys=True))


if __name__=='__main__':main()
