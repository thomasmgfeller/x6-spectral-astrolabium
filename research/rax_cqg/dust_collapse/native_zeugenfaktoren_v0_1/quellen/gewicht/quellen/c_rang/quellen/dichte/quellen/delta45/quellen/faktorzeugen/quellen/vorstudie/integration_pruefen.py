"""Integrate the fixed generic rank result and all 32 OPEN stationary attempts."""
from __future__ import annotations
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Active assertions are required.')
sys.dont_write_bytecode = True
from quellen_pruefen import verify, encoded, PLAN_SHA, SOURCE_COMMIT
ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / 'Integrationsregister.json'


def read(name):
    return json.loads((ROOT / name).read_text())


def build():
    source = verify()
    paths = ['Abhaengigkeitsregister.json', 'Eingabenregister.json', 'Zeugen_Intervallregister.json',
             'audit_unabhaengig/Symbolisches_Register.json', 'audit_unabhaengig/Rangregister.json',
             'audit_unabhaengig/Vergleichsregister.json', 'audit_unabhaengig/Intervallregister.json',
             'audit_unabhaengig/Intervallvergleichsregister.json', 'audit_theorie/Theorieregister.json',
             'quellen/vorstudie/Integrationsregister.json']
    records = [read(name) for name in paths]
    assert all(r['execution_status'] == 'PASS' for r in records)
    main, inputs, intervals, independent, ranks, comparison, independent_intervals, interval_comparison, theory, old = records
    assert main['plan_sha256'] == inputs['plan_sha256'] == intervals['plan_sha256'] == theory['plan_sha256'] == PLAN_SHA
    assert old['locally_regular_mixed_charts'] == 32
    expected_cases = {f'N{n}_{family}_{m}' for n in (25, 26) for family in ('heavy', 'light') for m in range(20, 28)}
    assert set(inputs['cases']) == set(intervals['cases']) == set(independent_intervals['cases']) == set(old['case_register']) == expected_cases
    counts = {'C_polynomial_cells': 0, 'C_nonzero_cells': 0, 'C_rational_coefficient_terms': 0,
              'pivots_compared': 0, 'fixed_witnesses': 2, 'witness_terms': 0,
              'term_interval_pairs_compared': 0, 'final_interval_pairs_compared': 0}
    for name in ('N25', 'N26'):
        c = main['families'][name]['C']
        assert c == independent['families'][name]['C']
        assert c['column_labels'] == ['w7', 'w8', 'w9', 'w10', 'tau', 'W']
        a = main['rank_witnesses'][name]
        b = ranks['families'][name]
        assert a['generic_rank'] == a['global_symbolic_rank_upper_bound'] == b['generic_rank'] == 6
        assert a['selected_row_indices'] == b['original_pivot_row_indices']
        assert a['selected_column_indices'] == b['original_pivot_column_indices'] == list(range(6))
        assert a['witness_polynomial'] == b['witness_polynomial']
        assert a['witness_polynomial_sha256'] == b['witness_sha256']
        assert a['witness_terms'] == 32
        assert a['witness_total_degree'] == 6
        assert comparison['families'][name]['status'] == 'PASS'
        assert comparison['families'][name]['C_full_record_exact']
        assert comparison['families'][name]['witness_exact']
        counts['C_polynomial_cells'] += c['shape'][0] * c['shape'][1]
        counts['C_nonzero_cells'] += sum(bool(cell) for row in c['entries'] for cell in row)
        counts['C_rational_coefficient_terms'] += sum(len(cell) for row in c['entries'] for cell in row)
        counts['pivots_compared'] += comparison['families'][name]['pivots_compared']
        counts['witness_terms'] += len(a['witness_polynomial'])
    cases = {}
    for name in intervals['case_order']:
        a = intervals['cases'][name]
        b = independent_intervals['cases'][name]
        assert a['term_bounds'] == b['term_bounds']
        assert a['witness_interval'] == b['witness_bound']
        assert a['source_final_state_sha256'] == b['source_final_state_sha256'] == inputs['cases'][name]['source_final_state_sha256']
        assert b['variable_intervals'] == inputs['cases'][name]['variable_intervals']
        assert a['status'] == b['status'] == 'OPEN'
        lo, hi = map(Fraction, a['witness_interval'])
        assert lo <= 0 <= hi and a['zero_free'] is False
        assert a['certified_exact_rank'] is None and a['certified_rank_lower_bound'] == 0
        assert a['global_rank_upper_bound'] == 6
        assert old['case_register'][name]['mixed_Jacobian'] == 'REGULAR_BY_EXACT_SCHUR_FACTORIZATION'
        counts['term_interval_pairs_compared'] += len(a['term_bounds'])
        counts['final_interval_pairs_compared'] += 1
        cases[name] = {'generic_rank_upper_bound': 6, 'stationary_witness_status': 'OPEN',
                       'stationary_exact_rank': 'NOT_CERTIFIED', 'rank_drop': 'NOT_PROVED',
                       'cause_of_zero_containment': 'NOT_DETERMINED',
                       'mixed_M_regularity': 'INHERITED_REGULAR_AT_CERTIFIED_STATIONARY_SOLUTION',
                       'source_final_state_sha256': a['source_final_state_sha256'],
                       'independent_endpoints_and_decision': 'EXACT_MATCH'}
    assert counts == {'C_polynomial_cells': 396, 'C_nonzero_cells': 100,
                      'C_rational_coefficient_terms': 182, 'pivots_compared': 12,
                      'fixed_witnesses': 2, 'witness_terms': 64,
                      'term_interval_pairs_compared': 1024, 'final_interval_pairs_compared': 32}
    assert theory['direct_derivative_comparisons'] == 396 and theory['abstract_matrix_identities'] == 6
    assert intervals['summary']['status_counts'] == {'OPEN': 32}
    assert interval_comparison['scientific_status_counts'] == {'OPEN': 32}
    for seal_name in ('Erstversiegelung_Hauptrechnung.json', 'Erstversiegelung_Intervalle.json', 'Zeugenversiegelung.json'):
        seal = read(seal_name)
        for name, digest in seal['files'].items():
            assert sha256((ROOT / name).read_bytes()).hexdigest() == digest
    next_contract = (ROOT / 'Anschlussvertrag.md').read_text()
    assert 'NEXT_CONTRACT_NOT_RUN' in next_contract
    assert all(a['witness_polynomial_sha256'] in next_contract for a in main['rank_witnesses'].values())
    assert sha256((ROOT / 'Eingabenregister.json').read_bytes()).hexdigest() in next_contract
    return {'schema': 'six_argument_dependence_integration_v0_1', 'execution_status': 'PASS',
            'completed_contract': 'FIXED_SIX_ARGUMENT_SYMBOLIC_AND_32_STATIONARY_ATTEMPTS_COMPLETED',
            'source_commit': SOURCE_COMMIT, 'source_pr': 468, 'plan_sha256': PLAN_SHA,
            'source_integrity': source,
            'summary': {**counts, 'symbolic_systems': 2, 'generic_ranks': {'N25': 6, 'N26': 6},
                        'scientific_stationary_cases': 32, 'scientific_witness_evaluations': 32,
                        'stationary_status_counts': {'OPEN': 32}, 'certified_stationary_rank_six_cases': 0,
                        'inherited_locally_regular_mixed_charts': 32,
                        'held_parameter_intervals_preserved': 576,
                        'active_variable_intervals_preserved': 1504,
                        'theory_abstract_matrix_identities': 6,
                        'new_roots': 0, 'new_parameter_points': 0, 'new_state_refinements': 0,
                        'alternative_witnesses': 0, 'new_image_cuts': 0,
                        'new_response_blocks': 0, 'new_numeric_scales': 0,
                        'expanded_parameter_domains': 0, 'source_files_changed': 0},
            'case_register': cases,
            'identity': 'D_q u=-M^-1 C; rank(D_q u)=rank(C) at a certified stationary solution with regular M',
            'data_balance': {'early_coordinates': 8, 'early_clock_covectors': 4,
                             'held_late_weights': 4, 'held_terminal_arguments': 2, 'total_arguments': 18},
            'stationary_six_direction_independence': 'OPEN', 'stationary_rank_drop': 'NOT_PROVED',
            'cause_of_open_intervals': 'NOT_DETERMINED',
            'input_sha256': {name: sha256((ROOT / name).read_bytes()).hexdigest() for name in paths},
            'next_contract': 'NEXT_CONTRACT_NOT_RUN',
            'next_contract_sha256': sha256((ROOT / 'Anschlussvertrag.md').read_bytes()).hexdigest(),
            'new_factorizations': 0, 'factor_interval_evaluations': 0,
            'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN',
            'physical_boundary_impulse': 'NOT_DERIVED', 'physical_material_transfer': 'NOT_DERIVED',
            'retarded_dynamics': 'NOT_DERIVED', 'common_physical_initial_preparation': 'NOT_PROVED',
            'common_image_overlap': 'NOT_PROVED', 'finite_new_preparation_window': 'NOT_CERTIFIED',
            'scope': 'Generic rank of the fixed formal C blocks; 32 unchanged stationary fixed-witness attempts remain OPEN.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--write', action='store_true')
    modes.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.write:
        assert not (ROOT / 'SHA256SUMS').exists()
    value = build()
    raw = encoded(value)
    if args.write:
        OUTPUT.write_bytes(raw)
    else:
        assert OUTPUT.read_bytes() == raw
    print(json.dumps({'execution_status': 'PASS', 'summary': value['summary'],
                      'integration_sha256': sha256(raw).hexdigest()}, sort_keys=True))


if __name__ == '__main__':
    main()
