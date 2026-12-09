"""Read-only check of every published source byte and the fixed execution plan."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re
import sys

if not __debug__:
    raise RuntimeError('Python -O is unsupported: active assertions are required.')
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
PLAN_SHA = 'de024efff0329c5004d3c137b461e217ac0ccdc54cec58f2e5f015f9ad2d3153'
SOURCES_SHA = 'c5431cfa90ecb73cc8bb81484860fc3b2d3f86fe74828aee8279cd6307def5c3'
SOURCE_COMMIT = 'f330e163ec69ea144f2d42253ccb54fbdcf57520'


def verify():
    source = ROOT/'quellen/vorstudie'
    raw = (ROOT/'Quellen.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SOURCES_SHA
    record = json.loads(raw)
    assert record['source_commit'] == SOURCE_COMMIT
    assert record['source_file_count'] == 164
    values = {}
    for path in source.rglob('*'):
        assert not path.is_symlink()
        if path.is_file():
            values[path.relative_to(source).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    assert values == record['source_sha256'], 'Published source bytes or membership changed'
    assert len(values) == 164
    entries = {}
    for line in (source/'SHA256SUMS').read_text().splitlines():
        match = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        assert match
        digest, name = match.groups()
        assert name not in entries and not Path(name).is_absolute() and '..' not in Path(name).parts
        entries[name] = digest
    assert entries == {k:v for k,v in values.items() if k != 'SHA256SUMS'}
    assert len(entries) == 163
    assert values['SHA256SUMS'] == '8768281c6d28fc70edf2d47f7a2a371d446e2198b5c88936c80ffe53877acdfd'
    assert values['Anschlussvertrag.md'] == record['source_contract_sha256'] == 'cd7bc66c753e1034eed669180cbf9f03414bc8eb4182826d9d39b0ebd0af8881'
    assert hashlib.sha256((ROOT/'Pruefplan.md').read_bytes()).hexdigest() == PLAN_SHA
    assert (ROOT/'PLAN.sha256').read_text() == PLAN_SHA+'  Pruefplan.md\n'
    return {'execution_status':'PASS','source_commit':SOURCE_COMMIT,'source_files':164,
            'source_manifest_entries':163,'plan_sha256':PLAN_SHA,'sources_sha256':SOURCES_SHA}


if __name__ == '__main__':
    print(json.dumps(verify(),sort_keys=True))
