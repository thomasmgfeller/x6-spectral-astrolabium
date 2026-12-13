#!/usr/bin/env python3
"""Create an exclusive phase seal from the fixed source and first-record inventory."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def verify_existing(name):
    value = json.loads((ROOT / name).read_text())
    assert value['file_count'] == len(value['files'])
    for path, expected in value['files'].items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected, (name, path)


def pair(name):
    path = Path(name)
    return [name, str(path.with_name(path.stem + '_Start.json'))]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('phase', choices=['plan', 'symbol_first', 'symbol', 'interval_first'])
    args = parser.parse_args()
    assert not (ROOT / 'SHA256SUMS').exists(), 'final package is immutable'
    if args.phase != 'plan':
        verify_existing('Planversiegelung.json')
    if args.phase in ('symbol', 'interval_first'):
        verify_existing('Symbol_Erstversiegelung.json')
    if args.phase == 'interval_first':
        verify_existing('Symbolversiegelung.json')
    if args.phase == 'plan':
        filename = 'Planversiegelung.json'
        assert not (ROOT / 'Symbolregister.json').exists()
        assert not (ROOT / 'audit_unabhaengig/Symbolregister.json').exists()
        files = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file())
        assert sum(path.startswith('quellen/') for path in files) == 498
        assert all('__pycache__' not in path and not path.endswith(('.pyc', '.pyo')) for path in files)
        scope = 'All 498 inherited sources and every new code, plan, schema, environment and prelaunch audit before science.'
    elif args.phase == 'symbol_first':
        filename = 'Symbol_Erstversiegelung.json'
        files = ['Planversiegelung.json', 'Symbolregister.json', 'audit_unabhaengig/Symbolregister.json',
                 *pair('Haupt_Symbol_Prozess.json'), *pair('Unabhaengig_Symbol_Prozess.json')]
        assert not (ROOT / 'Symbolvergleich.json').exists()
        scope = 'Separate immutable first symbolic registers and actual observed processes, before any comparison.'
    elif args.phase == 'symbol':
        filename = 'Symbolversiegelung.json'
        comparison = json.loads((ROOT / 'Symbolvergleich.json').read_text())
        assert comparison['execution_status'] == 'PASS' and comparison['differences'] == 0
        files = ['Planversiegelung.json', 'Symbol_Erstversiegelung.json', 'Symbolregister.json',
                 'audit_unabhaengig/Symbolregister.json', 'Symbolvergleich.json',
                 *pair('Haupt_Symbol_Prozess.json'), *pair('Unabhaengig_Symbol_Prozess.json'),
                 *pair('Symbolvergleich_Prozess.json')]
        assert not (ROOT / 'Intervallregister.json').exists()
        assert not (ROOT / 'audit_unabhaengig/Intervallregister.json').exists()
        scope = 'Complete original flow rows, H/T/B/E, fixed K comparisons and exact comparison before all intervals.'
    else:
        filename = 'Intervall_Erstversiegelung.json'
        files = ['Planversiegelung.json', 'Symbolversiegelung.json', 'Intervallregister.json',
                 'audit_unabhaengig/Intervallregister.json',
                 *pair('Haupt_Intervall_Prozess.json'), *pair('Unabhaengig_Intervall_Prozess.json')]
        assert not (ROOT / 'Integrationsregister.json').exists()
        scope = 'Both independent first interval registers and observed processes before their complete comparison.'
    target = ROOT / filename
    assert not target.exists(), 'seal already exists'
    data = {'schema': 'native_weight_difference_phase_seal_v0_1', 'phase': args.phase,
            'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'scope': scope, 'external_preregistration_claimed': False,
            'files': {path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest() for path in sorted(files)},
            'file_count': len(files)}
    with target.open('x') as handle:
        json.dump(data, handle, ensure_ascii=False, sort_keys=True, indent=2)
        handle.write('\n')
    print(json.dumps({'phase': args.phase, 'file_count': len(files),
                      'sha256': hashlib.sha256(target.read_bytes()).hexdigest()}, sort_keys=True))


if __name__ == '__main__':
    main()
