#!/usr/bin/env python3
"""Complete read-only replay of the sealed flow/weight difference study and its ancestor."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
STEPS = [
    ('source_audit', ['audit_quellen/quellen_pruefen.py', '--check'], 120),
    ('complete_inherited_c_rank_study', ['quellen/c_rang/alles_pruefen.py'], 1500),
    ('primary_synthetic_controls', ['hauptrechnung.py', 'controls', '--output', 'Haupt_Kontrollen.json', '--check'], 30),
    ('independent_synthetic_controls', ['audit_unabhaengig/unabhaengig_pruefen.py', 'controls', '--output', 'audit_unabhaengig/Kontrollen.json', '--check'], 30),
    ('logical_rule_synthetic_controls', ['integration_pruefen.py', 'controls', '--output', 'Schlussregeln_Kontrollen.json', '--check'], 30),
    ('primary_symbolic_replay', ['hauptrechnung.py', 'symbolic', '--output', 'Symbolregister.json', '--check'], 540),
    ('independent_symbolic_replay', ['audit_unabhaengig/unabhaengig_pruefen.py', 'symbolic', '--output', 'audit_unabhaengig/Symbolregister.json', '--check'], 540),
    ('complete_symbolic_comparison', ['integration_pruefen.py', 'symbolic', '--output', 'Symbolvergleich.json', '--check'], 120),
    ('primary_interval_replay', ['hauptrechnung.py', 'intervals', '--output', 'Intervallregister.json', '--check'], 240),
    ('independent_interval_replay', ['audit_unabhaengig/unabhaengig_pruefen.py', 'intervals', '--output', 'audit_unabhaengig/Intervallregister.json', '--check'], 240),
    ('complete_interval_comparison_and_logical_classification', ['integration_pruefen.py', 'intervals', '--output', 'Integrationsregister.json', '--check'], 120),
    ('report_reproduction', ['bericht_bauen.py', '--check'], 120),
]


def snapshot():
    result = {}
    for path in sorted(ROOT.rglob('*')):
        assert not path.is_symlink(), 'symlinks unsupported'
        if path.is_file():
            assert '__pycache__' not in path.parts and path.suffix not in ('.pyc', '.pyo')
            st = path.stat()
            result[path.relative_to(ROOT).as_posix()] = {
                'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                'bytes': st.st_size, 'mtime_ns': st.st_mtime_ns, 'mode': st.st_mode}
    return result


def verify(snapshot_data):
    entries = {}
    for line in (ROOT / 'SHA256SUMS').read_text().splitlines():
        expected, path = line.split('  ', 1)
        assert path not in entries and not Path(path).is_absolute() and '..' not in Path(path).parts
        entries[path] = expected
    assert set(entries) == set(snapshot_data) - {'SHA256SUMS'}
    for path, expected in entries.items():
        assert snapshot_data[path]['sha256'] == expected, ('final manifest', path)
    for name in ['Planversiegelung.json', 'Symbol_Erstversiegelung.json',
                 'Symbolversiegelung.json', 'Intervall_Erstversiegelung.json']:
        value = json.loads((ROOT / name).read_text())
        assert value['file_count'] == len(value['files'])
        for path, expected in value['files'].items():
            assert snapshot_data[path]['sha256'] == expected, (name, path)


def main():
    assert __debug__, 'python -O unsupported'
    before = snapshot()
    verify(before)
    environment = os.environ.copy()
    environment.update(PYTHONDONTWRITEBYTECODE='1', PYTHONHASHSEED='0')
    records = []
    for label, arguments, timeout in STEPS:
        process = subprocess.run([sys.executable, '-B', *arguments], cwd=ROOT, env=environment,
                                 capture_output=True, timeout=timeout)
        if process.returncode or process.stderr:
            sys.stdout.buffer.write(process.stdout)
            sys.stderr.buffer.write(process.stderr)
            raise RuntimeError(f'replay stage failed: {label}, exit {process.returncode}')
        records.append({'stage': label, 'exit_code': process.returncode,
                        'stdout': process.stdout.decode(), 'stderr': process.stderr.decode(),
                        'stdout_sha256': hashlib.sha256(process.stdout).hexdigest()})
    after = snapshot()
    assert before == after, 'package membership, bytes or metadata changed'
    verify(after)
    result = {'schema': 'native_weight_difference_complete_read_only_replay_v0_1', 'execution_status': 'PASS',
              'stages_passed': len(records), 'stages': records, 'files_unchanged': len(before),
              'membership_bytes_mtimes_modes_unchanged': True, 'copied_source_files_preserved': 498,
              'manifest_sha256': before['SHA256SUMS']['sha256'],
              'scientific_result': json.loads((ROOT / 'Integrationsregister.json').read_text())['summary']}
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))


if __name__ == '__main__':
    main()
