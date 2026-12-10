#!/usr/bin/env python3
"""Complete read-only replay: preserved ancestor plus both exact implementations."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
STEPS = [
    ('source_audit', ['audit_quellen/quellen_pruefen.py', '--check'], 120),
    ('complete_inherited_delta45_study', ['quellen/delta45/alles_pruefen.py'], 1200),
    ('primary_synthetic_controls', ['hauptrechnung.py', 'controls'], 30),
    ('independent_synthetic_controls', ['audit_unabhaengig/kontrollen.py', '--output', 'audit_unabhaengig/Kontrollen.json', '--check'], 30),
    ('logical_rule_synthetic_controls', ['integration_pruefen.py', 'controls'], 30),
    ('primary_symbolic_replay', ['hauptrechnung.py', 'symbolic', '--output', 'Symbolregister.json', '--check'], 510),
    ('independent_symbolic_replay', ['audit_unabhaengig/unabhaengig_pruefen.py', 'symbolic', '--output', 'audit_unabhaengig/Symbolregister.json', '--check'], 510),
    ('complete_symbolic_comparison', ['integration_pruefen.py', 'symbolic', '--output', 'Symbolvergleich.json', '--check'], 60),
    ('primary_interval_replay', ['hauptrechnung.py', 'intervals', '--output', 'Intervallregister.json', '--check'], 120),
    ('independent_interval_replay', ['audit_unabhaengig/unabhaengig_pruefen.py', 'intervals', '--output', 'audit_unabhaengig/Intervallregister.json', '--check'], 120),
    ('complete_interval_comparison_and_logical_classification', ['integration_pruefen.py', 'intervals', '--output', 'Integrationsregister.json', '--check'], 60),
    ('report_reproduction', ['bericht_bauen.py', '--check'], 60),
]


def snapshot():
    result = {}
    for p in sorted(ROOT.rglob('*')):
        assert not p.is_symlink(), 'symlinks unsupported'
        if p.is_file():
            rel=p.relative_to(ROOT).as_posix()
            assert '__pycache__' not in p.parts and p.suffix not in ('.pyc','.pyo')
            st=p.stat()
            result[rel]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
                         'bytes':st.st_size,'mtime_ns':st.st_mtime_ns,'mode':st.st_mode}
    return result


def verify_manifest(snap):
    entries={}
    for line in (ROOT/'SHA256SUMS').read_text().splitlines():
        h,path=line.split('  ',1)
        assert path not in entries and not Path(path).is_absolute() and '..' not in Path(path).parts
        entries[path]=h
    assert set(entries)==set(snap)-{'SHA256SUMS'}, 'final manifest membership'
    for path,h in entries.items():
        assert snap[path]['sha256']==h, ('final hash',path)
    for name in ['Planversiegelung.json','Symbol_Erstversiegelung.json','Symbolversiegelung.json','Intervall_Erstversiegelung.json']:
        for path,h in json.loads((ROOT/name).read_text())['files'].items():
            assert snap[path]['sha256']==h,(name,path)


def main():
    assert __debug__, 'python -O unsupported'
    before=snapshot();verify_manifest(before)
    env=os.environ.copy()
    env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0')
    records=[]
    for label,args,timeout in STEPS:
        r=subprocess.run([sys.executable,'-B',*args],cwd=ROOT,env=env,capture_output=True,timeout=timeout)
        if r.returncode:
            sys.stdout.buffer.write(r.stdout)
            sys.stderr.buffer.write(r.stderr)
            raise RuntimeError(f'replay stage failed: {label}, exit {r.returncode}')
        assert not r.stderr,(label,'unexpected stderr')
        records.append({'stage':label,'exit_code':r.returncode,'stdout':r.stdout.decode(),
                        'stderr':r.stderr.decode(),'stdout_sha256':hashlib.sha256(r.stdout).hexdigest()})
    after=snapshot();assert before==after,'package content, membership or metadata changed'
    verify_manifest(after)
    result={'schema':'observed_complete_read_only_replay_v0_1','execution_status':'PASS',
            'stages_passed':len(records),'stages':records,'files_unchanged':len(before),
            'membership_bytes_mtimes_modes_unchanged':True,
            'source_files_preserved':369,'manifest_sha256':before['SHA256SUMS']['sha256'],
            'scientific_result':json.loads((ROOT/'Integrationsregister.json').read_text())['summary']}
    print(json.dumps(result,sort_keys=True,ensure_ascii=False))


if __name__=='__main__':main()
