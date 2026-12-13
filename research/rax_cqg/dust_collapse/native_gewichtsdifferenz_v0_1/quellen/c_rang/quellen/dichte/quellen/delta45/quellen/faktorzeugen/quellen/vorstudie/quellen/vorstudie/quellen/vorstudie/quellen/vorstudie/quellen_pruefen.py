"""Verify the immutable 102-file predecessor and frozen response contract.

Default execution is read-only. --write assembles Quellen.json before sealing.
All paths are relative to this package and all hashes refer to actual file bytes.
"""
from __future__ import annotations

import argparse
from hashlib import sha256, sha1
import json
import os
from pathlib import Path
import re
import sys

if not __debug__:
    raise RuntimeError('Active assertions are required; do not use Python -O.')
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'quellen/vorstudie'
COMMIT = 'c33e9d85711ee13654dcc49cbf4957b2d3f1df43'
ROOT_TREE = '8a50a92810f5cb9b7549c51f228af13403a19f2d'
PLAN = '318099ba239af992ecaca7f957e287261664759b90bc923dcfb66081fcf4f257'
ARITHMETIC = '08d694af1a467b2db2564347fcf9873523aee32e122c635a0a165772c9fd2792'
CONTRACT = '9d30a81ce240324fcc1e0f8cd90cc6bb918b725191e0d3a31c8fc83189d46010'
VALIDATION = '5271d8643c062b1082f7a944a247889ce49b516c9af6b2456a3eee5cacbb2e26'
ZIP_SHA = '99fc1670a4b9502d71ddc7e9bf81e68d2e0a453b4fdb81d45e63268abda71c45'
REPO_PATH = 'research/rax_cqg/dust_collapse/native_fruehe_randkovektoren_v0_1'


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def source_inventory():
    rows = []
    for folder, dirs, names in os.walk(SOURCE, followlinks=False):
        base = Path(folder)
        for name in (*dirs, *names):
            assert not (base/name).is_symlink(), 'No source symlinks are allowed'
        for name in names:
            path = base/name
            assert path.is_file()
            rel = path.relative_to(SOURCE).as_posix()
            assert '__pycache__' not in path.parts and path.suffix != '.pyc', rel
            assert '\n' not in rel and '\r' not in rel and '\\' not in rel
            raw = path.read_bytes()
            blob = b'blob '+str(len(raw)).encode()+b'\0'+raw
            rows.append({'path':path.relative_to(ROOT).as_posix(),
                         'source_relative_path':rel, 'bytes':len(raw),
                         'sha256':sha256(raw).hexdigest(), 'git_blob_sha1':sha1(blob).hexdigest()})
    rows.sort(key=lambda row: row['path'])
    assert len(rows) == 102, 'The predecessor inventory must contain exactly 102 files'
    return rows


def build():
    assert digest(ROOT/'Pruefplan.md') == PLAN
    assert digest(ROOT/'Implementationsfestlegung.md') == ARITHMETIC
    assert digest(SOURCE/'Anschlussvertrag.md') == CONTRACT
    assert digest(SOURCE/'Validierung.json') == VALIDATION
    assert (ROOT/'PLAN.sha256').read_text() == PLAN+'  Pruefplan.md\n'
    assert (ROOT/'IMPLEMENTATION.sha256').read_text() == ARITHMETIC+'  Implementationsfestlegung.md\n'
    freeze = json.loads((ROOT/'Pruefplan_Register.json').read_text())
    assert freeze['plan_sha256'] == PLAN and freeze['arithmetic_sha256'] == ARITHMETIC
    assert freeze['new_numerical_evaluation_started_only_after_both_hashes'] is True
    rows = source_inventory()
    by_name = {row['source_relative_path']:row for row in rows}
    entries = {}
    for line in (SOURCE/'SHA256SUMS').read_text().splitlines():
        match = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        assert match, 'Malformed predecessor manifest'
        value, name = match.groups()
        p = Path(name)
        assert not p.is_absolute() and '..' not in p.parts and p.as_posix() == name
        assert name not in entries and name in by_name
        assert by_name[name]['sha256'] == value, name
        entries[name] = value
    assert len(entries) == 101
    assert set(entries) == set(by_name)-{'SHA256SUMS'}
    validation = json.loads((SOURCE/'Validierung.json').read_text())
    assert validation['execution_status'] == 'PASS'
    assert validation['counts']['cases'] == 32
    assert validation['early_clock_comparisons'] == {'UNIFORMLY_SEPARATED':64}
    assert validation['P3'] == 'HOLD'
    assert len(validation['artifact_sha256']) == 100
    for name, value in validation['artifact_sha256'].items():
        assert by_name[name]['sha256'] == value, name
    return {
        'schema':'boundary_response_sources_v0_1',
        'source_bytes_status':'PASS_EXACT_PREDECESSOR_MANIFEST_AND_VALIDATION_HASHES',
        'source_publication_commit':COMMIT, 'source_pr':465, 'source_repository_tree':ROOT_TREE,
        'source_repository':'thomasmgfeller/x6-spectral-astrolabium',
        'source_repository_path':REPO_PATH,
        'source_url':'https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/'+COMMIT+'/'+REPO_PATH,
        'source_files':rows, 'source_file_count':len(rows),
        'source_manifest_entries':len(entries),
        'source_validation_artifact_hashes':len(validation['artifact_sha256']),
        'source_contract_sha256':CONTRACT, 'source_validation_sha256':VALIDATION,
        'original_predecessor_archive_sha256':ZIP_SHA,
        'archive_scope':'Archive digest is provenance; all 102 extracted file bytes are included and checked. The complete predecessor replay is executed by alles_pruefen.py.',
        'plan_sha256':PLAN, 'arithmetic_sha256':ARITHMETIC,
        'source_physical_status':{'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN'}
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--write', action='store_true')
    group.add_argument('--check', action='store_true')
    args = parser.parse_args()
    value = build()
    raw = (json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    target = ROOT/'Quellen.json'
    if args.write:
        assert not (ROOT/'SHA256SUMS').exists(), 'Do not mutate a sealed package'
        target.write_bytes(raw)
    else:
        assert target.read_bytes() == raw, 'Source record differs'
    print(json.dumps({'source_bytes_status':value['source_bytes_status'],
                      'files':value['source_file_count'],'manifest_entries':value['source_manifest_entries'],
                      'validation_hashes':value['source_validation_artifact_hashes']},sort_keys=True))


if __name__ == '__main__':
    main()
