"""Read-only complete factor-study replay, including every unchanged prior study.

--write-reference assembles expected results only; it does not execute a replay.
Observed PASS requires all stages and unchanged membership, bytes and mtimes.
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
    raise RuntimeError('Active assertions required; Python -O unsupported.')
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
STEPS = (
    ('252 unveraenderte Quellen und vorab versiegelter Faktorvertrag','quellen_pruefen.py',[],60),
    ('Vollstaendige unveraenderte Sechsargument-Studie einschliesslich ihrer Vorstudien','quellen/vorstudie/alles_pruefen.py',[],1200),
    ('Synthetische positive und negative Kontrollen des Ressourcenmonitors','ressourcenwache.py',[],120),
    ('Zwei unveraenderte kanonische QQ-Faktorisierungen und Haupt-Produktidentitaeten','faktorisieren.py',['--check'],510),
    ('Getrennte Fraction-Normalisierung und vollstaendige Produktidentitaeten','audit_unabhaengig/produkt_pruefen.py',['--check'],120),
    ('32 feste Hauptbewertungen auf unveraenderten Zustandsboxen','faktorintervalle_pruefen.py',['--check'],120),
    ('32 getrennte Fraction-Faktorintervallreproduktionen','audit_unabhaengig/intervalle_pruefen.py',['--check'],120),
    ('Vollstaendiger Vergleich nach getrennten Erstversiegelungen','audit_unabhaengig/vergleichen.py',['--check'],120),
    ('Beschreibender Nachaudit aus gespeicherten Endpunkten und echten Erstlaufbelegen','audit_unabhaengig/nachpruefen.py',['--check'],120),
    ('Getrennter Theorieaudit und Grenzen der Rangbehauptungen','audit_theorie/theorie_pruefen.py',['--check'],120),
    ('Integration von Faktoren, Zeugenstatus, Rangstatus und Quellen','integration_pruefen.py',['--check'],120),
    ('Vollstaendiger deutscher HTML-Bericht und lokale Belegverweise','bericht_bauen.py',['--check'],120),
)


def encoded(value):
    return (json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()


def safe_name(name):
    assert isinstance(name,str) and name and not any(c in name for c in '\n\r\\')
    path=Path(name)
    assert not path.is_absolute() and '..' not in path.parts and path.as_posix()==name


def files():
    result={}
    for directory,dirs,names in os.walk(ROOT,followlinks=False):
        folder=Path(directory)
        for name in (*dirs,*names):assert not (folder/name).is_symlink()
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
    assert path.is_file() and not path.is_symlink()
    manifest=path.read_bytes();entries={}
    for line in manifest.decode().splitlines():
        match=re.fullmatch(r'([0-9a-f]{64})  (.+)',line);assert match
        digest,name=match.groups();safe_name(name);assert name not in entries
        entries[name]=digest
    assert set(entries)==set(values),'Manifest membership differs'
    for name,raw in values.items():assert sha256(raw).hexdigest()==entries[name],name
    return manifest,values


def reference():
    integrated=json.loads((ROOT/'Integrationsregister.json').read_bytes())
    assert integrated['execution_status']=='PASS'
    environment=json.loads((ROOT/'Laufumgebung.json').read_bytes())
    import sympy,mpmath
    assert sympy.__version__==environment['sympy_version']=='1.14.0'
    assert mpmath.__version__==environment['mpmath_version']=='1.3.0'
    spec=importlib.util.spec_from_file_location('fixed_factor_report_reference',ROOT/'bericht_bauen.py')
    renderer=importlib.util.module_from_spec(spec);spec.loader.exec_module(renderer)
    html,qa=renderer.build()
    assert (ROOT/renderer.NAME).read_bytes()==html
    assert 'NEXT_CONTRACT_NOT_RUN' in (ROOT/'Anschlussvertrag.md').read_text()
    hashes={name:sha256(raw).hexdigest() for name,raw in files().items() if name!='Validierung.json'}
    return {'schema':'fixed_factor_validation_reference_v0_1',
            'record_role':'DETERMINISTIC_REFERENCE_FOR_READ_ONLY_REPLAY',
            'execution_note':'Expected verified results only; observed PASS requires all twelve stages to finish.',
            'expected_execution_status':'PASS','source_commit':integrated['source_commit'],'source_pr':469,
            'scientific_summary':integrated['summary'],
            'reproduction_steps':[{'title':title,'script':script,'required_execution_status':'PASS'} for title,script,_,_ in STEPS],
            'source_integrity':{'source_files':252,'source_manifest_entries':251},
            'html_quality_assurance':qa,'artifact_sha256':hashes,
            'resource_scope':'Operational conservative Python-container monitor; no formal global peak proof.',
            'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN',
            'physical_boundary_impulse':'NOT_DERIVED','physical_material_transfer':'NOT_DERIVED',
            'retarded_dynamics':'NOT_DERIVED','common_physical_initial_preparation':'NOT_PROVED',
            'common_image_overlap':'NOT_PROVED','next_contract':'NEXT_CONTRACT_NOT_RUN',
            'next_contract_sha256':sha256((ROOT/'Anschlussvertrag.md').read_bytes()).hexdigest(),
            'independence_limit':'Separate internal implementations with common immutable raw sources; no external replication or proof assistant.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-reference',action='store_true')
    args=parser.parse_args()
    if args.write_reference:
        assert not (ROOT/'SHA256SUMS').exists()
        raw=encoded(reference());(ROOT/'Validierung.json').write_bytes(raw)
        print(json.dumps({'assembly':'REFERENCE_WRITTEN','full_replay':'NOT_RUN_BY_THIS_COMMAND','reference_sha256':sha256(raw).hexdigest()},sort_keys=True))
        return
    before_manifest,before=manifest_check();before_meta=metadata()
    manifest_mtime=(ROOT/'SHA256SUMS').stat().st_mtime_ns
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0',SYMPY_GROUND_TYPES='python',SYMPY_USE_CACHE='no')
    for title,script,extra,timeout in STEPS:
        print('Pruefe: '+title,flush=True)
        step_env=dict(env)
        if script.startswith('quellen/vorstudie/'):
            # Preserve the unchanged predecessor's ordinary historical cache
            # mode. Only the new monitored factorization requires cache=no.
            step_env['SYMPY_USE_CACHE']='yes'
        result=subprocess.run([sys.executable,'-B',str(ROOT/script),*extra],cwd=ROOT,env=step_env,
                              capture_output=True,text=True,timeout=timeout)
        if result.returncode:
            print(result.stdout,end='');print(result.stderr,end='',file=sys.stderr)
            raise AssertionError('Replay failed: '+script)
        print('PASS: '+title,flush=True)
    expected=encoded(reference());assert (ROOT/'Validierung.json').read_bytes()==expected
    after_manifest,after=manifest_check();after_meta=metadata()
    assert before_manifest==after_manifest and before==after,'Replay changed membership or bytes'
    assert before_meta==after_meta and manifest_mtime==(ROOT/'SHA256SUMS').stat().st_mtime_ns,'Replay changed mtimes'
    integrated=json.loads((ROOT/'Integrationsregister.json').read_bytes())
    print(json.dumps({'schema':'fixed_factor_observed_replay_v0_1','execution_status':'PASS',
                      'replay_mode':'READ_ONLY_ALL_TWELVE_STAGES','stages':len(STEPS),
                      'package_files':len(after)+1,'source_files':252,
                      'scientific_summary':integrated['summary'],
                      'bytes_membership_and_mtimes':'UNCHANGED',
                      'validation_reference_sha256':sha256(expected).hexdigest(),
                      'manifest_sha256':sha256(after_manifest).hexdigest(),
                      'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN'},sort_keys=True))


if __name__=='__main__':main()
