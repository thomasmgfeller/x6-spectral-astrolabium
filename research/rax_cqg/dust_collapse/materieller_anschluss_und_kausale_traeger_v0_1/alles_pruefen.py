"""Reproduce the five finite audits and their cross-checks without network access.

The default command is read-only and verifies the complete SHA256SUMS inventory.
--write-summary creates the integrated register during initial packaging only.
PASS certifies these conditional calculations, not a physical dust detector.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PIN = '1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3'
REGISTERS = {
    'carriers': 'audit_traeger/Traeger_Ergebnisse.json',
    'preparation': 'audit_praeparation/Ergebnisse.json',
    'coupling': 'audit_kopplung/Kopplungsregister.json',
    'canonical': 'Kanonische_Traegerkontrolle.json',
    'independent': 'audit_gegenrechnung/Gegenrechnung.json',
}
STEPS = [
    ('Kausale und positive Traeger', 'audit_traeger/traeger_pruefen.py', '--check'),
    ('Praeparation und Ressourcen', 'audit_praeparation/pruefen.py', '--check'),
    ('Materielle Reziprozitaet und Identifikation', 'audit_kopplung/kopplung_pruefen.py'),
    ('Vollstaendige kanonische Kontrolle', 'kanonische_traegerkontrolle.py', '--check'),
    ('Unabhaengige analytische Gegenrechnung', 'audit_gegenrechnung/gegenrechnung_pruefen.py', '--check'),
    ('Vollstaendiger HTML-Bericht', 'build_report.py', '--check'),
]


def read(relative):
    return json.loads((ROOT / relative).read_text(encoding='utf-8'))


def digest(relative):
    return sha256((ROOT / relative).read_bytes()).hexdigest()


def package_files():
    files = {}
    for path in ROOT.rglob('*'):
        rel = path.relative_to(ROOT)
        if '__pycache__' in rel.parts or path.suffix == '.pyc':
            continue
        assert not path.is_symlink(), f'Symlink not permitted: {rel}'
        if path.is_file() and rel.as_posix() != 'SHA256SUMS':
            files[rel.as_posix()] = path
    return files


def check_manifest(allow_missing=False):
    manifest = ROOT / 'SHA256SUMS'
    if not manifest.exists():
        if allow_missing:
            return None
        raise AssertionError('SHA256SUMS is missing; use the complete package.')
    entries = {}
    for line in manifest.read_text(encoding='utf-8').splitlines():
        match = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        assert match, 'Malformed checksum line'
        expected, rel = match.groups()
        assert rel not in entries, f'Duplicate checksum: {rel}'
        assert not Path(rel).is_absolute() and '..' not in Path(rel).parts
        entries[rel] = expected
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
    data = {key: read(path) for key, path in REGISTERS.items()}
    carriers, prep, coupling, canonical, independent = (data[key] for key in REGISTERS)
    assert carriers['status'] == prep['status'] == coupling['execution_status'] == 'PASS'
    assert canonical['status'] == 'PASS_AS_CONDITIONAL_ADDITIONAL_APPARATUS'
    assert independent['status'] == 'PASS_INDEPENDENT_ANALYTIC_REVIEW'
    assert coupling['source_commit'] == prep['provenance']['commit'] == canonical['source_commit'] == PIN
    assert read('Quellen.json')['commit'] == read('audit_traeger/Quellen.json')['commit'] == PIN
    assert all(item['commit'] == PIN for item in carriers['input_pins'])
    assert canonical['geometry_reference_sha256'] == digest(REGISTERS['carriers'])
    assert canonical['contract_sha256'] == digest('Kanonischer_Pruefvertrag.md')
    for item in carriers['input_pins']:
        name = Path(item['local_path']).name
        assert canonical['input_sha256'][name] == item['sha256'] == digest('quellen/' + name)
    for result in (prep, coupling, canonical):
        assert result['P3'] == 'HOLD'
        assert result['pilot_radii'] == '8 NOT_RUN'
        assert result['P3_checkpoints'] == '60 NOT_RUN'
    assert canonical['physical_material_transfer'] == prep['physical_device_state_derivation'] == 'NOT_DERIVED'
    assert canonical['classification'] == prep['endtype_classification'] == 'NOT_ESTABLISHED'
    assert prep['physical_shared_material_preparation'] == 'NOT_ESTABLISHED'
    assert not coupling['new_native_coupling_selected']
    assert not coupling['new_physical_symplectic_structure_derived']
    assert coupling['new_coupled_matter_run'] == 'NOT_RUN'

    pc = prep['preparation_compatibility']
    assert pc['state_count'] == carriers['counts']['stationary_preparations'] == 34
    assert pc['same_mass_comparisons'] == len(pc['comparisons']) == 32
    assert pc['old_N23_nodes_form_downset'] and pc['old_order_restriction_identical']
    incompatible = {'y': [15, 16, 17, 18, 19, 20, 21, 22], 'w': [4, 5, 6, 16, 18, 19, 21]}
    coordinate_checks = disjoint_checks = 0
    for state, comparison in pc['comparisons'].items():
        assert comparison['maximal_not_excluded_initial_ideal'] == [0, 1, 2, 3]
        assert comparison['existence_of_common_exact_preparation'] == 'NOT_PROVED'
        observed = {field: [] for field in incompatible}
        for row in comparison['coordinates']:
            coordinate_checks += 1
            if row['classification'] == 'DISJOINT':
                field, site = row['field'], row['site']
                observed[field].append(site)
                low_a, high_a = map(Q, row['N23'])
                low_b, high_b = map(Q, row['continuation'])
                gap = max(low_a, low_b) - min(high_a, high_b)
                assert gap > 0 and gap == Q(row['strict_positive_gap']), (state, field, site)
                assert row['intersection'] is None
                disjoint_checks += 1
        assert observed == incompatible, state
    assert coordinate_checks == pc['interval_coordinate_comparisons'] == 1472
    assert disjoint_checks == pc['strict_disjointness_certificates'] == 480
    for group in pc['groups'].values():
        assert group['maximal_not_excluded_initial_ideal'] == [0, 1, 2, 3]
        assert group['disjoint_against_N23_in_every_continuation'] == incompatible
        assert group['calibration_preserving_affine_clock_map']['slope'] == '1'
        assert group['calibration_preserving_affine_clock_map']['shift'] == '0'
        assert group['initial_value_solution_existence'] == 'NOT_PROVED'

    resources = prep['canonical_resources']
    free_states = resources['new_explicit_full_N19_preparation_on_existing_orders']
    reference = carriers['original_free_geometries']
    assert set(reference) == set(canonical['cases'])
    assert set(free_states) == {key.replace('_', '/') for key in reference}
    sizes = {'N23': 26, 'N25': 28, 'N26': 29}
    expected_terminal = {'N23': ('v21', -1, '273703'),
                         'N25': ('v24', 8, '19690931/2'),
                         'N26': ('v25', -18, '32671745/2')}
    second = {'N23': [], 'N25': ['v24'], 'N26': ['v25']}
    source_checks = variance_checks = free_covariance_checks = 0
    coincident_checks = strict_checks = 0
    common = {}
    for key, geometry in reference.items():
        kind = key.split('_')[0]
        case = canonical['cases'][key]
        nodes, a, g = geometry['nodes'], geometry['A'], geometry['G']
        n, m = len(nodes), len(nodes) + 2
        assert n == sizes[kind] == case['field_pairs']
        assert m == case['total_canonical_pairs'] and 2 * m == case['phase_dimension']
        assert case['source'] == geometry['source'] == 'v21'
        assert case['selection'] == geometry['selected_nodes']
        assert case['selection']['second_positive_generation'] == second[kind]
        terminal, gain, variance = expected_terminal[kind]
        assert case['selection']['terminal_including_source'] == [terminal]
        assert case['terminal_record'] == case['cases'][terminal]['arms']['on']
        assert case['terminal_record']['unit_source_mean'] == gain
        assert case['terminal_record']['pointer_variance'] == variance
        for receiver, detail in case['cases'].items():
            arms = detail['arms']
            on, off = arms['on'], arms['off']
            expected_gain = g[nodes.index(receiver)][nodes.index('v21')]
            assert on['unit_source_mean'] == expected_gain
            assert on['negative_source_mean'] == -expected_gain
            assert on['active_zero_source_mean'] == 0
            assert detail['is_positive_material_mark'] and receiver in geometry['positive_nodes']
            row = on['pointer_row']
            computed_variance = sum(Q(value * value) * (1 if name in ('probe_A', 'probe_D') else Q(1, 2))
                                    for name, value in row.items())
            assert computed_variance == Q(on['pointer_variance'])
            assert computed_variance == Q(off['pointer_variance']) + expected_gain ** 2
            assert detail['full_on_state']['covariance_rank'] == 2 * m
            assert detail['native_coupled_matter_equations'] == 'NOT_SOLVED_BY_THIS_ADDITIONAL_APPARATUS'
            late = detail['late_source_after_saved_read']
            assert late['pointer_row'] == off['pointer_row']
            assert late['pointer_variance'] == off['pointer_variance']
            if receiver == 'v21':
                assert detail['coincident_source']
                assert arms['read_before_send']['unit_source_mean'] == 0
                assert arms['read_before_send']['pointer_variance'] == '273702'
                assert arms['read_before_send']['pointer_row'] == off['pointer_row']
                assert arms['reversed']['unit_source_mean'] == -1
                coincident_checks += 1
            else:
                assert not detail['coincident_source']
                assert arms['reversed']['unit_source_mean'] == 0
                assert arms['reversed']['pointer_row'] == arms['reversed_off']['pointer_row']
                assert arms['read_before_send'] == on
                strict_checks += 1
            source_checks += 1
            variance_checks += 1

        # These are baseline field covariances BEFORE source/detector gates.
        # They are linked to the independent geometry, never confused with on states.
        state = free_states[key.replace('_', '/')]
        assert state['field_modes'] == nodes and state['field_pairs'] == n
        assert state['total_pairs'] == m and state['full_covariance_rank'] == 2 * m
        qq4, pp4 = state['four_times_Sigma_QQ'], state['four_times_Sigma_PP']
        assert len(qq4) == len(pp4) == m
        assert all(len(row) == m for row in qq4 + pp4)
        for i in range(m):
            for j in range(m):
                if i < n and j < n:
                    expected_q = 2 * sum(g[i][k] * g[j][k] for k in range(n))
                    expected_p = 2 * sum(a[k][i] * a[k][j] for k in range(n))
                else:
                    expected_q = 4 * int(i == j and i >= n)
                    expected_p = int(i == j and i >= n)
                assert qq4[i][j] == expected_q and pp4[i][j] == expected_p, (key, i, j)
                free_covariance_checks += 2
        item = {'source': 'v21', 'retrospective_terminal': terminal,
                'terminal_unit_mean': gain, 'terminal_active_variance': variance,
                'past_local_second_generation': second[kind],
                'field_pairs': n, 'total_pairs': m, 'phase_dimension': 2 * m}
        if kind in common:
            assert common[kind] == item
        common[kind] = item
    assert source_checks == variance_checks == canonical['counts']['positive_receiver_cases'] == 12
    assert coincident_checks == 2 and strict_checks == 10
    assert free_covariance_checks == resources['new_QQ_and_PP_entries'] == 10580
    assert resources['seven_fixed_scalar_values_covariance_rank'] == 0
    assert resources['seven_hypothetical_canonical_pairs_linear_output_rank_upper_bound'] == 14
    assert resources['seven_pairs_plus_two_probe_pairs_linear_output_rank_upper_bound'] == 18
    assert coupling['mathematical_check_count'] == len(coupling['checks']) == 12
    assert len(coupling['weighted_generator']['omitted_material_kick_bracket_defect']) == 8
    assert len(coupling['missing_model_inputs']) == 7
    assert coupling['source_symbols_kept_distinct'] == ['J_w', 'j_phi', 'q_A']
    independent_counts = independent['counts']
    assert independent_counts['analytic_maps'] == 84
    assert independent_counts['ordinary_arm_maps'] == 72
    assert independent_counts['late_control_maps'] == independent_counts['full_covariance_checks'] == 12
    assert independent_counts['positive_receiver_cases'] == source_checks
    assert independent_counts['coincident_read_first_zero'] == coincident_checks
    assert independent_counts['strict_future_receiver_cases'] == strict_checks

    return {
        'study': 'Materieller Anschluss und kausale Traeger v0.1',
        'source_commit': PIN, 'algebra_and_reproduction': 'PASS',
        'carriers': {'status': 'PASS', **carriers['counts'],
                     'terminal_selection': 'RETROSPECTIVE_NOT_PAST_LOCAL',
                     'second_generation': 'PAST_LOCAL_IF_SOURCE_AND_POSITIVE_MARKS_ARE_AVAILABLE',
                     'N23_later_positive_read_event': 'ABSENT_ON_GIVEN_GEOMETRY'},
        'preparation': {
            'archived_states': 34, 'same_mass_comparisons': 32,
            'coordinate_comparisons': coordinate_checks, 'strict_disjointness_certificates': disjoint_checks,
            'incompatible_old_sites_in_every_comparison': incompatible,
            'largest_initial_ideal_not_excluded_by_boxes': [0, 1, 2, 3],
            'common_exact_initial_solution': 'NOT_PROVED',
            'fixed_archive_gauge': 'Named calibration-preserving global affine clock map is the identity.',
            'shared_full_archived_N23_history': 'EXCLUDED_FOR_THE_COMPARED_ARCHIVED_STATES',
            'different_boundary_contracts_or_jointly_readjusted_solutions': 'NOT_EXCLUDED_BY_THIS_AUDIT',
        },
        'canonical_additional_apparatus': {
            'status': canonical['status'], **canonical['counts'],
            'source_results': common,
            'reference_state': 'New explicit adoption of old N19 independent pure product; hbar=1, field Vq=Vp=1/2, probe Vq=1 and Vp=1/4.',
            'full_covariance': 'Positive Gram matrices, full rank, Sigma_QQ Sigma_PP=I/4, Sigma_QP=0.',
            'N23_local_order': {'send_then_read_gain': -1, 'send_then_read_variance': '273703',
                                'read_then_send_gain': 0, 'read_then_send_variance': '273702'},
            'shared_preparation_across_different_phase_dimensions': 'NOT_DERIVED',
            'endtype_classification': 'NOT_ESTABLISHED',
        },
        'material_contact': {
            'status': coupling['physical_contact_status'],
            'symbolic_checks': coupling['mathematical_check_count'],
            'bracket_defect_entries_if_material_reactions_omitted': 8,
            'physical_gain_selected': False, 'new_native_poisson_structure_derived': False,
            'source_symbols_kept_distinct': coupling['source_symbols_kept_distinct'],
            'missing_inputs': [item['id'] for item in coupling['missing_model_inputs']],
            'new_coupled_matter_run': 'NOT_RUN',
        },
        'independent_analytic_review': {'status': independent['status'], **independent_counts},
        'cross_audit_checks': {'source_gains': source_checks, 'active_variances': variance_checks,
                               'coincident_order_controls': coincident_checks,
                               'strict_future_receiver_controls': strict_checks,
                               'free_covariance_entries_linked_to_independent_A_G': free_covariance_checks,
                               'preparation_coordinate_comparisons': coordinate_checks,
                               'rational_disjointness_certificates': disjoint_checks},
        'part_register_sha256': {path: digest(path) for path in REGISTERS.values()},
        'next_contract': {'path': 'Anschlussvertrag.md', 'sha256': digest('Anschlussvertrag.md'),
                          'task': 'Native consistency of the two existing multi-birth extensions under a frozen old N23 history.',
                          'status': 'PLANNED_NOT_RUN'},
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
                        help='Generate Validierung.json after recomputing every audit.')
    args = parser.parse_args()
    count = check_manifest(allow_missing=args.write_summary)
    print(f'SHA256SUMS: {count if count is not None else "initial build, not yet created"}', flush=True)
    run_steps()
    report = cross_report()
    content = json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + '\n'
    target = ROOT / 'Validierung.json'
    if args.write_summary:
        target.write_text(content, encoding='utf-8')
    else:
        assert target.read_text(encoding='utf-8') == content, 'Validierung.json differs'
        assert check_manifest() == count, 'Package changed during the read-only run'
    print(json.dumps({'algebra_and_reproduction': report['algebra_and_reproduction'],
                      'cross_audit_checks': report['cross_audit_checks'],
                      'physical_material_transfer': report['physical_material_transfer'],
                      'P3': report['P3']}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
