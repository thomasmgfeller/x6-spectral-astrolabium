"""Read-only source and internal precommitment verification for fixed factors."""
from __future__ import annotations
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

if not __debug__:
    raise RuntimeError('Active assertions required; Python -O unsupported.')
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
SOURCE_COMMIT = '199cfd6da49e71d0f7cda11a4b8ad1e5b3cda8cf'
SOURCE_TREE = '78ba539598cfb00d87c0edd9098c2ce67dc3f4d7'
SOURCE_CONTRACT_SHA = '1f6e9b0186ab8caf7ad16a0c4950e1597ef929d224b9ade44c16914c065afd81'
SOURCE_MANIFEST_SHA = 'f3d5503342a20fd9d961d5ac8090b3b065d48ced05fef3b87ca22aa197cbed4a'
PINS = {
    'Abhaengigkeitsregister.json': '6cb60bd92b85f24e5f489f3f6665b2010592bf21f762155bd43b2dc9db6a8938',
    'Eingabenregister.json': '7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5',
    'Zeugen_Intervallregister.json': '0829ea43a735416f78ece70f4324d03328da9198ff008af9e2532a721a5fa952',
}
WITNESS_PINS = {'N25': '913daf17fa59293b2a7759697debbd933b466588b59b3cfc184abd00173d33fe',
                'N26': 'e53eaaafe8ab467d3f36a385631f48d72b17063955639a81d5bbb3e520a912be'}
REQUIRED_PLAN_FILES = {
    'Pruefplan.md', 'Quellen.json', 'quellen_pruefen.py', 'ressourcenwache.py',
    'faktorisieren.py', 'faktorintervalle_pruefen.py',
    'audit_unabhaengig/fraction_core.py', 'audit_unabhaengig/produkt_pruefen.py',
    'audit_unabhaengig/intervalle_pruefen.py', 'audit_unabhaengig/PLAN.md',
}
REQUIRED_FACTOR_FILES = REQUIRED_PLAN_FILES | {
    'Planversiegelung.json', 'Faktorisierungsregister.json',
    'Faktorisierung_Erstversiegelung.json', 'audit_unabhaengig/Produktregister.json',
    'audit_unabhaengig/PRODUKT_ERSTVERSIEGELUNG.json',
    'quellen/vorstudie/Anschlussvertrag.md',
    'quellen/vorstudie/Abhaengigkeitsregister.json',
    'quellen/vorstudie/Eingabenregister.json',
    'quellen/vorstudie/Zeugen_Intervallregister.json',
}


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def compact(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def safe_name(name):
    assert isinstance(name, str) and name and not any(x in name for x in ('\n', '\r', '\\'))
    path = Path(name)
    assert not path.is_absolute() and '..' not in path.parts and path.as_posix() == name


def verify_sources():
    source = ROOT / 'quellen/vorstudie'
    inventory = json.loads((ROOT / 'Quellen.json').read_bytes())
    assert inventory['source_commit'] == SOURCE_COMMIT and inventory['source_tree'] == SOURCE_TREE
    assert inventory['source_pr'] == 469 and inventory['source_files'] == 252
    assert inventory['source_directory'] == 'quellen/vorstudie'
    assert inventory['source_contract_sha256'] == SOURCE_CONTRACT_SHA
    assert inventory['source_manifest_sha256'] == SOURCE_MANIFEST_SHA
    actual = {}
    for path in sorted(source.rglob('*')):
        assert not path.is_symlink()
        if path.is_file():
            rel = path.relative_to(source).as_posix()
            safe_name(rel)
            assert '__pycache__' not in path.parts and path.suffix not in ('.pyc', '.pyo')
            actual[rel] = digest(path)
    assert actual == inventory['files'] and len(actual) == 252
    assert actual['Anschlussvertrag.md'] == SOURCE_CONTRACT_SHA
    assert actual['SHA256SUMS'] == SOURCE_MANIFEST_SHA
    manifest = {}
    for line in (source / 'SHA256SUMS').read_text().splitlines():
        match = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        assert match
        value, name = match.groups()
        safe_name(name)
        assert name not in manifest
        manifest[name] = value
    assert len(manifest) == 251
    assert manifest == {k: v for k, v in actual.items() if k != 'SHA256SUMS'}
    for name, value in PINS.items():
        assert actual[name] == value
    rank = json.loads((source / 'Abhaengigkeitsregister.json').read_bytes())
    for key, pin in WITNESS_PINS.items():
        witness = rank['rank_witnesses'][key]
        assert sha256(encoded(witness['witness_polynomial'])).hexdigest() == pin
        assert witness['witness_polynomial_sha256'] == pin
        assert witness['generic_rank'] == witness['global_symbolic_rank_upper_bound'] == 6
        assert witness['direct_original_subdeterminant_check'] == 'PASS'
        assert witness['selected_row_indices'] == ([14,15,16,18,12,13] if key == 'N25' else [15,16,17,19,13,14])
        assert witness['selected_column_indices'] == list(range(6))
    return {'execution_status': 'PASS', 'source_commit': SOURCE_COMMIT,
            'source_files': 252, 'source_manifest_entries': 251,
            'source_contract_sha256': SOURCE_CONTRACT_SHA,
            'source_manifest_sha256': SOURCE_MANIFEST_SHA,
            'source_inventory_sha256': digest(ROOT / 'Quellen.json'),
            'source_bytes_changed': 0}


def verify_seal(name, role):
    seal = json.loads((ROOT / name).read_bytes())
    assert seal['role'] == role
    assert seal['plan_sha256'] == digest(ROOT / 'Pruefplan.md')
    assert isinstance(seal['created_utc'], str)
    if role == 'FIXED_FACTORS_CODES_AND_INPUTS_BEFORE_FIRST_FACTOR_INTERVAL_EVALUATION':
        assert REQUIRED_FACTOR_FILES <= set(seal['files']), 'Incomplete factor/input/code seal'
    for rel, value in seal['files'].items():
        safe_name(rel)
        assert digest(ROOT / rel) == value, rel
    return seal


def verify_plan():
    seal = verify_seal('Planversiegelung.json', 'CODE_AND_PLAN_BEFORE_TWO_CANONICAL_FACTORIZATIONS')
    assert seal['new_factorization_runs_at_seal'] == 0
    assert seal['new_factor_interval_evaluations_at_seal'] == 0
    assert REQUIRED_PLAN_FILES <= set(seal['files']), 'Incomplete plan/code seal'
    return seal


if __name__ == '__main__':
    result = verify_sources()
    verify_plan()
    print(json.dumps(result, sort_keys=True))
