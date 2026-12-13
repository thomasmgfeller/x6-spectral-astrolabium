"""Verify the immutable complete 197-file source and pre-result local plan seal."""
from __future__ import annotations
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Active assertions are required; Python -O is unsupported.')
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'quellen/vorstudie'
SOURCE_COMMIT = 'c8f708ff55effbe9d1cd186f2aaeb5bee4dc4970'
PLAN_SHA = '3632297809c18425298e7b62fe323fc9e0053bd792a67db58ae183cdb12c59ac'
INVENTORY_SHA = 'e4cb6f8f1a069c8ed294375194c954efb66e20bf84ccc06a465d00cd6547703f'
CONTRACT_SHA = '31ee4add196cbae9c900788141a6f5e674711fd00b984fc106ae8a59943bf08f'
MANIFEST_SHA = 'cb407034f1f9c19e5a72e283624b2841ca0bb543ff54c67063b7335c27d1ca38'


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def verify():
    raw = (ROOT / 'Quellen.json').read_bytes()
    assert sha256(raw).hexdigest() == INVENTORY_SHA
    inventory = json.loads(raw)
    assert inventory['source_commit'] == SOURCE_COMMIT and inventory['source_pr'] == 468
    assert sha256((ROOT / 'Pruefplan.md').read_bytes()).hexdigest() == PLAN_SHA
    seal = json.loads((ROOT / 'Planversiegelung.json').read_text())
    assert seal['plan_sha256'] == PLAN_SHA and seal['source_inventory_sha256'] == INVENTORY_SHA
    assert seal['new_rank_runs_at_seal'] == seal['new_witness_interval_evaluations_at_seal'] == 0
    actual = {}
    for path in sorted(SOURCE.rglob('*')):
        assert not path.is_symlink(), str(path)
        if path.is_file():
            rel = path.relative_to(SOURCE).as_posix()
            assert path.suffix not in ('.pyc', '.pyo') and '__pycache__' not in path.parts
            actual[rel] = sha256(path.read_bytes()).hexdigest()
    assert actual == inventory['files'] and len(actual) == inventory['source_files'] == 197
    assert actual['Anschlussvertrag.md'] == CONTRACT_SHA
    assert actual['SHA256SUMS'] == MANIFEST_SHA
    entries = {}
    for line in (SOURCE / 'SHA256SUMS').read_text().splitlines():
        digest, name = line.split('  ', 1)
        assert name not in entries and len(digest) == 64
        entries[name] = digest
    assert entries == {k: v for k, v in actual.items() if k != 'SHA256SUMS'}
    return {'execution_status': 'PASS', 'source_files': 197, 'source_manifest_entries': 196,
            'source_commit': SOURCE_COMMIT, 'source_pr': 468, 'source_inventory_sha256': INVENTORY_SHA,
            'source_manifest_sha256': MANIFEST_SHA, 'source_contract_sha256': CONTRACT_SHA,
            'plan_sha256': PLAN_SHA, 'original_source_bytes_changed': 0}


if __name__ == '__main__':
    print(json.dumps(verify(), sort_keys=True))
