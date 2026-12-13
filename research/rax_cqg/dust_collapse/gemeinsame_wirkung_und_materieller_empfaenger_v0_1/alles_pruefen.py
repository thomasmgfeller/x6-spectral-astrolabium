"""Recompute all four finite audits and their cross-checks, entirely offline.

Run without -O. The usual invocation is read-only and checks SHA256SUMS.
--write-summary is the initial packaging step, not an alternative physics test.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PIN = '6989647968c1ba7aa244e3f6a40b1adf58f6e8c6'
REGISTERS = {
    'geometry': 'audit_geometrie/Geometrie_Ergebnisse.json',
    'action': 'audit_wirkung/Wirkungsregister.json',
    'apparatus': 'audit_detektor/Ergebnisse.json',
    'canonical': 'Kanonische_Ergebnisse.json',
}
STEPS = [
    ('Geometrie', 'audit_geometrie/geometrie_pruefen.py', '--check'),
    ('Gemeinsame Wirkung', 'audit_wirkung/wirkung_pruefen.py'),
    ('Vorhandene Geraete', 'audit_detektor/pruefen.py', '--check'),
    ('Kanonische Uebertragung', 'kanonische_uebertragung.py', '--check'),
    ('Vollstaendiger HTML-Bericht', 'build_report.py', '--check'),
]


def package_files():
    result = {}
    for path in ROOT.rglob('*'):
        rel = path.relative_to(ROOT)
        if '__pycache__' in rel.parts or path.suffix == '.pyc':
            continue
        assert not path.is_symlink(), f'Symlink not permitted: {rel}'
        if path.is_file() and rel.as_posix() != 'SHA256SUMS':
            result[rel.as_posix()] = path
    return result


def check_manifest(allow_missing=False):
    manifest = ROOT / 'SHA256SUMS'
    if not manifest.exists():
        if allow_missing:
            return None
        raise AssertionError('SHA256SUMS is missing; use the complete published package.')
    entries = {}
    for line in manifest.read_text(encoding='utf-8').splitlines():
        match = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        assert match, 'Malformed checksum line'
        digest, rel = match.groups()
        assert rel not in entries, f'Duplicate checksum: {rel}'
        assert not Path(rel).is_absolute() and '..' not in Path(rel).parts
        entries[rel] = digest
    files = package_files()
    assert set(entries) == set(files), {
        'unlisted': sorted(set(files) - set(entries)),
        'missing': sorted(set(entries) - set(files)),
    }
    for rel, path in files.items():
        assert sha256(path.read_bytes()).hexdigest() == entries[rel], rel
    return len(files)


def run_steps():
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONHASHSEED='0')
    for title, script, *args in STEPS:
        print(f'Pruefe: {title}', flush=True)
        result = subprocess.run([sys.executable, '-B', str(ROOT / script), *args],
                                cwd=ROOT, env=env, capture_output=True, text=True,
                                timeout=300)
        if result.returncode:
            print(result.stdout, end='')
            print(result.stderr, file=sys.stderr, end='')
            raise AssertionError(f'{script} returned {result.returncode}')
        print(f'PASS: {title}', flush=True)


def cross_report():
    data = {k: json.loads((ROOT / v).read_text(encoding='utf-8'))
            for k, v in REGISTERS.items()}
    geometry, action, apparatus, canonical = (data[k] for k in REGISTERS)
    assert geometry['status'] == apparatus['status'] == canonical['status'] == 'PASS'
    assert action['execution_status'] == 'PASS'
    assert (geometry['publication_base_commit'] == action['source_commit'] ==
            apparatus['provenance']['commit'] == canonical['source_commit'] == PIN)
    for result in (action, apparatus, canonical):
        assert result['P3'] == 'HOLD'
        assert result['pilot_radii'] == '8 NOT_RUN'
        assert result['P3_checkpoints'] == '60 NOT_RUN'
    assert action['direct_dust_scalar_coupling'] == 0
    assert apparatus['physical_scalar_to_native_matter_transfer'] == 'NOT_DERIVED'
    assert canonical['geometric_reference_sha256'] == sha256(
        (ROOT / REGISTERS['geometry']).read_bytes()).hexdigest()
    assert canonical['input_sha256'] == geometry['inputs_sha256']
    assert action['source_snapshot_sha256'] == geometry['inputs_sha256'][
        'Stationaritaetsdaten.json.gz']

    expected = {
        'N23': {'v21': -1, 'r_star': -1},
        'N25': {'v21': -1, 'v23': -1, 'v24': 8, 'r_star': 1},
        'N26': {'v21': -1, 'v23': -1, 'v24': -1, 'v25': -18, 'r_star': 8},
    }
    variances = {'N23': '1134995520691/2', 'N25': '547174701704',
                 'N26': '543268700512'}
    free_clock_checks = source_checks = variance_checks = 0
    common = {}
    assert set(geometry['cases']) == set(canonical['cases'])
    for key, g in geometry['cases'].items():
        kind = key.split('/')[0]
        a, c = action['cases'][kind], canonical['cases'][key]
        nodes = g['nodes']
        rec = nodes.index('r_star')
        assert set(g['receiver_past']) == {f'v{i}' for i in a['precursor_down_M']}
        assert set(c['positive_material_support']) == {f'v{i}' for i in a['material_M']}
        for site in a['free_old_clock_sites']:
            assert g['A'][rec][nodes.index(f'v{site}')] == a['receiver_coefficients'][site]
            free_clock_checks += 1
        observed = {x: g['G'][nodes.index(x)][nodes.index('v21')]
                    for x in expected[kind]}
        assert observed == expected[kind]
        for source, arms in c['cases'].items():
            gain = g['G'][rec][nodes.index(source)]
            assert arms['on']['unit_source_mean'] == gain
            assert arms['on']['negative_source_mean'] == -gain
            assert arms['on']['active_zero_mean'] == 0
            row = arms['on']['row']
            assert row['probe_D'] == 1 and row.get('probe_A', 0) == gain
            var = sum(Fraction(value * value) * (
                Fraction(1) if name in ('probe_A', 'probe_D') else Fraction(1, 2))
                for name, value in row.items())
            assert str(var) == arms['on']['reference_variance']
            assert var == Fraction(arms['off']['reference_variance']) + gain * gain
            source_checks += 1
            variance_checks += 1
        on = c['cases']['v21']['on']
        assert on['reference_variance'] == variances[kind]
        item = {'common_source': 'v21', 'gain': observed['r_star'],
                'intermediate_source_differences': observed,
                'active_pointer_variance': on['reference_variance'],
                'field_pairs': c['field_pairs'],
                'phase_dimension': c['phase_dimension']}
        if kind in common:
            assert common[kind] == item, 'Old receiver attachment changed the new record'
        common[kind] = item
    assert free_clock_checks == 96
    assert source_checks == variance_checks == canonical['counts']['primary_source_cases'] == 16

    witnesses = {}
    for kind, a in action['cases'].items():
        w = a['positive_material_unmodified_history_witness']
        assert w['old_clock_is_free'] and w['strict_clock_gap_and_positive_weight_imply_nonzero']
        assert w['coefficient_c'] != 0
        assert w['old_site'] in a['free_old_clock_sites']
        assert a['scalar_hessian_symmetric'] and a['raw_coordinate_bridge_exact']
        witnesses[kind] = {'free_old_clock': f"v{w['old_site']}",
                           'normalized_row_coefficient': w['coefficient_c'],
                           'gradient_increment': w['physical_gradient_change']}
    nulls = apparatus['full_device_variation_and_null_transfer']['checks']
    assert nulls['mixed_scalar_device_derivatives_zero'] == 14
    assert nulls['record_scalar_source_derivatives_zero'] == 6
    assert nulls['three_scalar_arms_same_material_record'] is True
    return {
        'study': 'Gemeinsame Wirkung und materieller Empfaenger v0.1',
        'source_commit': PIN,
        'algebra_and_reproduction': 'PASS',
        'geometry': {'status': 'PASS', **geometry['counts']},
        'joint_action': {
            'direct_dust_scalar_coupling': 0,
            'mixed_derivative_checks_exact_zero': action['mixed_derivative_checks'],
            'old_clock_gradient_checks': action['old_clock_gradient_checks'],
            'exact_central_difference_checks': action['central_difference_checks'],
            'scalar_hessian': 'SYMMETRIC',
            'scope': 'Fixed geometry and fixed boundary preparation; no claim about history sums.',
        },
        'material_device': {
            'original_action_checks': apparatus['material_clock_apparatus']['action'],
            'full_variation_checks': nulls,
            'independent_scalar_to_material_record': 'EXACT_ZERO_UNDER_FIXED_PREPARATION',
            'physical_scalar_to_native_matter_transfer': 'NOT_DERIVED',
        },
        'native_positive_single_birth': {
            'status': 'EXCLUDED_UNDER_STATED_CONTRACT',
            'assumptions': ['one new maximal native dust point', 'positive new weight',
                            'receiver past P=down(M) as defined in this study',
                            'positive normalization a=4/(sqrt(6)*ell^2)',
                            'strict clock increase', 'unchanged old clocks and weights',
                            'all old free equations retained', 'no added compensating forces'],
            'witnesses': witnesses,
            'jointly_readjusted_histories': 'NOT_EXCLUDED_BY_THIS_TEST',
        },
        'canonical_device': {
            'status': 'PASS_AS_ADDITIONAL_MODEL', **canonical['counts'],
            'alternative_order_count_meaning': '92 comparisons with one alternative linear extension each; not 92 distinct independent orders.',
            'common_source_results': common,
            'reference_preparation': 'Independent field q variances 1/2, source and pointer variances 1; source mean 1.',
            'classification_under_reference_preparation': 'NOT_ESTABLISHED',
            'material_derivation': 'NOT_DERIVED',
        },
        'cross_audit_checks': {'free_clock_coefficients': free_clock_checks,
                               'source_gains': source_checks,
                               'reference_variances': variance_checks},
        'source_provenance': {
            'direct_original_files_action': action['provenance']['direct_original_files'],
            'exact_extracted_action_members': action['provenance']['exact_extracted_members'],
            'direct_original_files_devices': apparatus['provenance']['original_files_verified'],
        },
        'part_register_sha256': {path: sha256((ROOT / path).read_bytes()).hexdigest()
                                 for path in REGISTERS.values()},
        'physical_material_transfer': 'NOT_DERIVED',
        'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN',
        'external_paid_computation': 'NONE',
    }


def main():
    if not __debug__:
        raise SystemExit('Do not use -O: exact assertions are part of this audit.')
    if sys.version_info < (3, 10):
        raise SystemExit('Python 3.10 or later is required.')
    import sympy
    if sympy.__version__ != '1.14.0':
        raise SystemExit('The pinned dependency is sympy==1.14.0; see requirements.txt.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-summary', action='store_true',
                        help='Generate Validierung.json after recomputing all audits.')
    args = parser.parse_args()
    count = check_manifest(allow_missing=args.write_summary)
    print(f'SHA256SUMS: {count if count is not None else "initial build, not yet created"}', flush=True)
    run_steps()
    report = cross_report()
    content = json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + '\n'
    path = ROOT / 'Validierung.json'
    if args.write_summary:
        path.write_text(content, encoding='utf-8')
    else:
        assert path.read_text(encoding='utf-8') == content, 'Validierung.json differs'
        assert check_manifest() == count, 'Package changed during the read-only run'
    print(json.dumps({'algebra_and_reproduction': 'PASS',
                      'cross_audit_checks': report['cross_audit_checks'],
                      'physical_material_transfer': report['physical_material_transfer'],
                      'P3': report['P3']}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
