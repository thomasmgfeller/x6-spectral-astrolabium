"""Read-only complete replay of the finite early-boundary-covector contract.

The only assembly option --write-summary is permitted before SHA256SUMS exists.
Ordinary execution requires the manifest, reproduces all computations and checks
every package byte before and after. No network, new root or refinement is used.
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
    raise RuntimeError('Run without Python -O: active assertions are required.')
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parent
STEPS=(
    ('Unveraenderte vollstaendige Vorstudie','quellen/vorstudie/alles_pruefen.py',[],600),
    ('Vollstaendige Theorie und Normierung','audit_theorie/theorie_pruefen.py',['--check'],300),
    ('32 Vollzertifikate, 160 Bildschnitte, 576 Randkomponenten','audit_intervalle/intervall_pruefen.py',['--check'],600),
    ('Unabhaengige Intervalle, Polynome und Fehlerkontrollen','audit_unabhaengig/unabhaengig_pruefen.py',['--check'],600),
    ('Registerintegration und endlicher Trennungssatz','integration_pruefen.py',['--check'],60),
    ('Vollstaendiger eigenstaendiger HTML-Bericht','bericht_bauen.py',['--check'],60),
)


def safe_name(name):
    assert isinstance(name,str) and name and not any(c in name for c in '\n\r\\')
    p=Path(name)
    assert not p.is_absolute() and '..' not in p.parts and p.as_posix()==name
    return p


def files():
    values={}
    for folder,dirs,names in os.walk(ROOT,followlinks=False):
        base=Path(folder)
        for name in (*dirs,*names):assert not (base/name).is_symlink(),'Symlink in package'
        for name in names:
            path=base/name; rel=path.relative_to(ROOT)
            if rel==Path('SHA256SUMS') or '__pycache__' in rel.parts or rel.suffix=='.pyc':continue
            assert path.is_file(); safe_name(rel.as_posix())
            values[rel.as_posix()]=path.read_bytes()
    return dict(sorted(values.items()))


def manifest_check(allow_missing=False):
    values=files(); path=ROOT/'SHA256SUMS'
    if not path.exists():
        assert allow_missing,'SHA256SUMS required for ordinary replay'
        return None,values
    assert path.is_file() and not path.is_symlink()
    raw=path.read_bytes(); entries={}
    for line in raw.decode().splitlines():
        match=re.fullmatch(r'([0-9a-f]{64})  (.+)',line)
        assert match,'Malformed manifest'; expected,name=match.groups();safe_name(name)
        assert name not in entries,'Duplicate manifest entry';entries[name]=expected
    assert set(entries)==set(values),str({'missing':sorted(set(entries)-set(values)),'unlisted':sorted(set(values)-set(entries))})
    for name,value in values.items():assert sha256(value).hexdigest()==entries[name],name
    return raw,values


def read(name):return json.loads((ROOT/name).read_text(encoding='utf-8'))


def report_data():
    spec=importlib.util.spec_from_file_location('report_summary_only',ROOT/'bericht_bauen.py')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    _,data=mod.build();return data


def summary():
    integrated=read('Integrationsregister.json')
    assert integrated['execution_status']=='PASS'
    assert integrated['early_clock_comparison_counts']=={'UNIFORMLY_SEPARATED':64}
    assert integrated['pair_comparison_counts']=={'UNIFORMLY_SEPARATED':16}
    assert integrated['common_clock_sign_vector']==['−','+','−','+']
    assert integrated['minimum_separation']['case_pair']=='light_27'
    assert integrated['minimum_separation']['component']=='y3'
    assert integrated['minimum_separation']['decimal_lower_bound']=='0.000000054604921204'
    source=read('Quellen_Reproduktion.json')
    assert source['execution_status']=='PASS' and source['source_files_verified']==69
    environment=read('Laufumgebung.json')
    import sympy,mpmath
    assert sympy.__version__==environment['sympy_version']=='1.14.0'
    assert mpmath.__version__==environment['mpmath_version']=='1.3.0'
    readonly_artifacts={name:sha256(raw).hexdigest() for name,raw in files().items() if name!='Validierung.json'}
    return {'schema':'early_boundary_covectors_validation_v0_1','execution_status':'PASS',
            'completed_contract':'EARLY_MATHEMATICAL_BOUNDARY_COVECTORS_EXECUTED',
            'source_commit':integrated['source_publication_commit'],'source_pr':464,
            'counts':integrated['counts'],'early_clock_comparisons':integrated['early_clock_comparison_counts'],
            'pair_comparisons':integrated['pair_comparison_counts'],
            'sign_vector':integrated['common_clock_sign_vector'],'minimum_separation':integrated['minimum_separation'],
            'normalization':'p_b=-d_b S_on, Q=-38 S(s y,w); p_y=Q_y/38, p_w=Q_w/38, p_T=p_y/s; no numerical scale chosen',
            'scope':integrated['scope'],'negative_controls':integrated['negative_controls'],
            'reproduction_steps':[{'title':title,'script':script,'status':'PASS'} for title,script,_,_ in STEPS],
            'html_quality_assurance':report_data(),
            'artifact_sha256':readonly_artifacts,
            'physical_boundary_impulse':'NOT_DERIVED','physical_material_transfer':'NOT_DERIVED',
            'common_physical_initial_preparation':'NOT_PROVED','retarded_dynamics':'NOT_DERIVED',
            'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN',
            'next_contract':'NEXT_CONTRACT_NOT_RUN',
            'next_contract_sha256':sha256((ROOT/'Anschlussvertrag.md').read_bytes()).hexdigest(),
            'independence_limit':'Internal separate implementations using the same pinned source data; no external personnel replication or proof-assistant verification.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-summary',action='store_true')
    args=parser.parse_args()
    if args.write_summary:assert not (ROOT/'SHA256SUMS').exists(),'Do not mutate a sealed package'
    before_manifest,before=manifest_check(allow_missing=args.write_summary)
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0')
    for title,script,extra,timeout in STEPS:
        print('Pruefe: '+title,flush=True)
        result=subprocess.run([sys.executable,'-B',str(ROOT/script),*extra],cwd=ROOT,env=env,capture_output=True,text=True,timeout=timeout)
        if result.returncode:
            print(result.stdout,end='');print(result.stderr,end='',file=sys.stderr)
            raise AssertionError('Replay failed: '+script)
        print('PASS: '+title,flush=True)
    value=summary(); encoded=(json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    if args.write_summary:(ROOT/'Validierung.json').write_bytes(encoded)
    else:assert (ROOT/'Validierung.json').read_bytes()==encoded,'Validation record differs'
    after_manifest,after=manifest_check(allow_missing=args.write_summary)
    if args.write_summary:
        before.pop('Validierung.json',None);after.pop('Validierung.json',None)
    assert before_manifest==after_manifest and before==after,'Replay modified package bytes'
    print(json.dumps({'execution_status':'PASS','source_files':69,'package_files':len(files())+(1 if after_manifest else 0),
                      'covector_intervals':576,'early_clock_comparisons':64,'uniformly_separated':64,
                      'minimum_separation_lower':'0.000000054604921204','P3':'HOLD',
                      'validation_sha256':sha256(encoded).hexdigest()},ensure_ascii=False,sort_keys=True))


if __name__=='__main__':main()
