"""Independent factor intervals on the same 32 pinned boxes; no new factorization."""
from __future__ import annotations
import argparse
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from fraction_core import (CASE_ORDER, SOURCE_COMMIT, VARIABLES, WITNESS_PINS,
                           add_bounds, bounds, compact, digest, emit_or_check,
                           encoded, from_terms, interval, interval_controls,
                           mul_bounds, pow_bounds, rational, read_json,
                           relpath, seal_check, source_check)

OUTPUT = 'audit_unabhaengig/Faktor_Intervallregister.json'
FIRST_SEAL = 'audit_unabhaengig/INTERVALL_ERSTVERSIEGELUNG.json'
PRODUCT = 'audit_unabhaengig/Produktregister.json'
PRODUCT_SEAL = 'audit_unabhaengig/PRODUKT_ERSTVERSIEGELUNG.json'
CODE_FILES = ['audit_unabhaengig/fraction_core.py', 'audit_unabhaengig/produkt_pruefen.py',
              'audit_unabhaengig/intervalle_pruefen.py']
FACTOR_SEAL_REQUIRED = CODE_FILES + ['Faktorisierungsregister.json', PRODUCT,
                                   'quellen/vorstudie/Eingabenregister.json']


def checked_inputs(source, inputs, old_intervals):
    assert inputs['case_order'] == old_intervals['case_order'] == CASE_ORDER
    assert set(inputs['cases']) == set(old_intervals['cases']) == set(CASE_ORDER)
    upstream = {}
    for key in ('covector_register', 'response_register'):
        pin = inputs['source_pins'][key]
        path = source / relpath(pin['relative_to_study'])
        assert digest(path) == pin['sha256']
        upstream[key] = read_json(path)
    checked = {}
    full_state_pairs = active_pairs = held_pairs = zero_pairs = 0
    for name in CASE_ORDER:
        item = inputs['cases'][name]
        label, side, raw_m = name.split('_')
        n, m = int(label[1:]), int(raw_m)
        assert item['n'] == n and item['side'] == side and item['power'] == m
        source_case = upstream['covector_register']['cases'][name]
        assert sha256(compact(source_case)).hexdigest() == item['full_source_case_sha256']
        state = item['final_state']
        assert state == source_case['final_state']
        state_hash = sha256(compact(state)).hexdigest()
        assert state_hash == item['final_state_sha256'] == item['source_final_state_sha256']
        assert state_hash == source_case['final_state_sha256']
        assert state_hash == upstream['response_register']['cases'][name]['source_final_state_sha256']
        assert state_hash == old_intervals['cases'][name]['source_final_state_sha256']
        assert len(state['y']) == len(state['w']) == n
        for coordinate in ('y', 'w'):
            for pair in state[coordinate]:
                interval(pair)
                full_state_pairs += 1
        mapping = {'W': ['w', n - 1], 'tau': ['y', n - 1]}
        mapping.update({f'y{i}': ['y', i] for i in range(n - 1)})
        mapping.update({f'w{i}': ['w', i] for i in range(n - 1) if i not in (15, 17, 20, 22)})
        mapping = dict(sorted(mapping.items()))
        assert item['variable_to_state_slot'] == mapping
        assert inputs['family_variable_maps'][label]['active_variable_to_source_slot'] == mapping
        actual_intervals = {variable: state[coordinate][index]
                            for variable, (coordinate, index) in mapping.items()}
        assert actual_intervals == item['variable_intervals']
        variables_hash = sha256(compact(actual_intervals)).hexdigest()
        assert variables_hash == item['variable_intervals_sha256']
        assert variables_hash == old_intervals['cases'][name]['variable_intervals_sha256']
        assert mapping['tau'] != mapping['y7']
        assert actual_intervals['tau'] == item['terminal_clock']
        assert actual_intervals['W'] == item['terminal_weight']
        for index in (15, 17, 20, 22):
            assert state['w'][index] == ['0', '0']
            assert item['fixed_zero_weight_intervals'][f'w{index}'] == ['0', '0']
            zero_pairs += 1
        for variable, pair in item['original_held_parameter_intervals'].items():
            assert pair == actual_intervals[variable]
            held_pairs += 1
        assert len(item['original_held_parameter_intervals']) == item['original_held_intervals_byte_preserved'] == 18
        assert all('pbar' not in key for key in actual_intervals)
        assert old_intervals['cases'][name]['witness_polynomial_sha256'] == WITNESS_PINS[label]
        interval(old_intervals['cases'][name]['witness_interval'])
        checked[name] = {'N': n, 'family': side, 'm': m,
                         'source_final_state_sha256': state_hash,
                         'variable_intervals_sha256': variables_hash,
                         'intervals': {variable: interval(pair) for variable, pair in actual_intervals.items()}}
        active_pairs += len(actual_intervals)
    assert len(checked) == 32 and held_pairs == 576 and zero_pairs == 128
    return checked, {'execution_status': 'PASS', 'complete_final_state_hash_chains': len(checked),
                     'complete_source_case_hashes': len(checked), 'full_state_interval_pairs': full_state_pairs,
                     'active_variable_interval_pairs': active_pairs, 'unchanged_held_interval_pairs': held_pairs,
                     'unchanged_zero_weight_interval_pairs': zero_pairs,
                     'constructed_pbar_intervals': 0, 'terminal_y7_aliases': 0}


def evaluate_factor(factor, variables, box):
    polynomial = from_terms(factor['terms'], variables, integral=True)
    accumulated = (Fraction(0), Fraction(0))
    term_intervals = []
    records = []
    for exponents in sorted(polynomial):
        coefficient = polynomial[exponents]
        current = (coefficient, coefficient)
        steps = []
        for variable, exponent in zip(variables, exponents):
            if exponent:
                powered = pow_bounds(box[variable], exponent)
                before = current
                current = mul_bounds(current, powered)
                steps.append({'variable': variable, 'exponent': exponent,
                              'source_interval': bounds(box[variable]), 'power_interval': bounds(powered),
                              'product_before': bounds(before), 'product_after': bounds(current)})
        previous_sum = accumulated
        accumulated = add_bounds(accumulated, current)
        term_intervals.append(bounds(current))
        records.append({'coefficient': str(coefficient), 'exponents': list(exponents),
                        'power_steps': steps, 'term_interval': bounds(current),
                        'sum_before': bounds(previous_sum), 'sum_after': bounds(accumulated)})
    return accumulated, term_intervals, records


def build(root):
    source, source_integrity = source_check(root)
    seal_check(root, 'Planversiegelung.json', CODE_FILES + ['Pruefplan.md'])
    fixed = seal_check(root, 'Faktorversiegelung.json', FACTOR_SEAL_REQUIRED)
    assert fixed['role'] == 'FIXED_FACTORS_CODES_AND_INPUTS_BEFORE_FIRST_FACTOR_INTERVAL_EVALUATION'
    assert fixed['new_factor_interval_evaluations_at_seal'] == 0
    seal_check(root, PRODUCT_SEAL, CODE_FILES + [PRODUCT, 'Faktorisierungsregister.json', 'Pruefplan.md'])
    factors = read_json(root / 'Faktorisierungsregister.json')
    product = read_json(root / PRODUCT)
    assert factors['schema'] == 'fixed_witness_canonical_factorization_v0_1'
    assert factors['source_commit'] == SOURCE_COMMIT and factors['source_pr'] == 469
    assert product['execution_status'] == 'PASS'
    assert product['factor_register_sha256'] == digest(root / 'Faktorisierungsregister.json')
    for label in ('N25', 'N26'):
        assert factors['families'][label]['variables'] == product['families'][label]['variables'] == VARIABLES
        assert factors['families'][label]['factors'] == product['families'][label]['factors']
        assert factors['families'][label]['gamma'] == product['families'][label]['gamma']
        assert product['families'][label]['exact_product_identity'] == 'PASS_ALL_COEFFICIENT_CELLS'
    inputs = read_json(source / 'Eingabenregister.json')
    old_intervals = read_json(source / 'Zeugen_Intervallregister.json')
    checked, input_checks = checked_inputs(source, inputs, old_intervals)
    controls = interval_controls()
    cases = {}
    factor_evaluations = 0
    monomial_evaluations = 0
    for name in CASE_ORDER:
        label = name.split('_')[0]
        item = checked[name]
        family = factors['families'][label]
        gamma = rational(family['gamma'])
        current = (gamma, gamma)
        factor_intervals = []
        for factor in family['factors']:
            bound, term_bounds, term_records = evaluate_factor(factor, family['variables'], item['intervals'])
            powered = pow_bounds(bound, factor['multiplicity'])
            before = current
            current = mul_bounds(current, powered)
            factor_intervals.append({'id': factor['id'], 'polynomial_sha256': factor['polynomial_sha256'],
                                     'multiplicity': factor['multiplicity'], 'term_intervals': term_bounds,
                                     'term_records': term_records, 'factor_interval': bounds(bound),
                                     'powered_interval': bounds(powered), 'product_before': bounds(before),
                                     'product_after': bounds(current)})
            factor_evaluations += 1
            monomial_evaluations += len(term_bounds)
        zero_free = current[0] > 0 or current[1] < 0
        exactly_zero = current == (Fraction(0), Fraction(0))
        witness_status = ('CERTIFIED_RANK_6' if zero_free else
                          'FIXED_WITNESS_IDENTICALLY_ZERO_ON_BOX' if exactly_zero else 'OPEN')
        rank_status = 'CERTIFIED_RANK_6' if zero_free else 'OPEN'
        cases[name] = {'N': item['N'], 'family': item['family'], 'm': item['m'],
                       'source_final_state_sha256': item['source_final_state_sha256'],
                       'variable_intervals_sha256': item['variable_intervals_sha256'],
                       'source_witness_polynomial_sha256': WITNESS_PINS[label],
                       'factor_intervals': factor_intervals, 'gamma_interval': bounds((gamma, gamma)),
                       'witness_interval': bounds(current),
                       'old_expanded_witness_interval': old_intervals['cases'][name]['witness_interval'],
                       'old_expanded_witness_status': old_intervals['cases'][name]['status'],
                       'witness_status': witness_status, 'rank_status': rank_status,
                       'zero_free': zero_free, 'fixed_witness_identically_zero_on_box': exactly_zero,
                       'certified_exact_rank': 6 if zero_free else None,
                       'global_rank_upper_bound': 6, 'scientific_witness_evaluations_for_this_case': 1,
                       'new_state_refinements': 0, 'new_roots': 0, 'alternative_witnesses': 0,
                       'scope': 'Same fixed minor on the complete unchanged final_state box; stationary rank interpretation assumes inherited M-regularity.'}
    assert len(cases) == 32
    expected_factor_evaluations = sum(16 * len(factors['families'][n]['factors']) for n in ('N25', 'N26'))
    assert factor_evaluations == expected_factor_evaluations
    families = {}
    for label in ('N25', 'N26'):
        selected = [value for name, value in cases.items() if name.startswith(label + '_')]
        assert len(selected) == 16
        families[label] = {'variables': factors['families'][label]['variables'],
                           'gamma': factors['families'][label]['gamma'],
                           'factors_per_case': len(factors['families'][label]['factors']),
                           'cases': len(selected),
                           'witness_status_counts': dict(sorted(Counter(x['witness_status'] for x in selected).items())),
                           'rank_status_counts': dict(sorted(Counter(x['rank_status'] for x in selected).items()))}
    seal_check(root, 'Faktorversiegelung.json', FACTOR_SEAL_REQUIRED)
    return {'schema': 'independent_fixed_factor_intervals_v0_1', 'execution_status': 'PASS',
            'source_commit': SOURCE_COMMIT, 'source_pr': 469,
            'plan_sha256': digest(root / 'Pruefplan.md'),
            'factor_seal_sha256': digest(root / 'Faktorversiegelung.json'),
            'factor_register_sha256': digest(root / 'Faktorisierungsregister.json'),
            'independent_product_register_sha256': digest(root / PRODUCT),
            'source_input_register_sha256': digest(source / 'Eingabenregister.json'),
            'source_old_interval_register_sha256': digest(source / 'Zeugen_Intervallregister.json'),
            'implementation_files': {name: digest(root / name) for name in CODE_FILES},
            'source_integrity': source_integrity, 'input_checks': input_checks,
            'implementation_controls': controls, 'case_order': CASE_ORDER,
            'families': families, 'cases': cases,
            'summary': {'same_prescribed_cases': len(cases), 'factor_evaluations': factor_evaluations,
                        'monomial_evaluations': monomial_evaluations,
                        'witness_status_counts': dict(sorted(Counter(x['witness_status'] for x in cases.values()).items())),
                        'rank_status_counts': dict(sorted(Counter(x['rank_status'] for x in cases.values()).items())),
                        'new_factorizations': 0, 'alternative_witnesses': 0, 'new_roots': 0,
                        'new_parameter_points': 0, 'new_image_cuts': 0, 'new_state_refinements': 0,
                        'interval_intersections': 0, 'midpoint_substitutions': 0,
                        'source_box_changes': 0},
            'method': 'Own Fraction interval operations, full-vector lex monomial sums, canonical factor order and exact multiplicity powers; no main implementation imported and no main interval results read.',
            'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--package-root', '--main-root', dest='root', type=Path, default=Path(__file__).resolve().parents[1])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--write', action='store_true')
    mode.add_argument('--check', action='store_true')
    args = parser.parse_args()
    root = args.root.resolve()
    start = datetime.now(timezone.utc).isoformat()
    if args.write:
        assert not (root / 'SHA256SUMS').exists(), 'A sealed package is read-only'
        assert not (root / OUTPUT).exists(), 'First output must not overwrite a prior result'
        assert not (root / FIRST_SEAL).exists()
    value = build(root)
    result_hash = emit_or_check(root, OUTPUT, value, args.write)
    if args.write:
        first_seal = {'role': 'INDEPENDENT_FACTOR_INTERVAL_FIRST_SEAL_BEFORE_CROSS_COMPARISON',
                      'started_at_utc': start, 'completed_at_utc': datetime.now(timezone.utc).isoformat(),
                      'plan_sha256': digest(root / 'Pruefplan.md'),
                      'files': {name: digest(root / name) for name in CODE_FILES + [OUTPUT, PRODUCT, 'Faktorversiegelung.json', 'Faktorisierungsregister.json', 'Pruefplan.md']},
                      'same_prescribed_case_reproductions': 32, 'new_scientific_case_selections': 0,
                      'main_interval_results_read_before_first_seal': False}
        (root / FIRST_SEAL).write_bytes(encoded(first_seal))
    else:
        first_seal = seal_check(root, FIRST_SEAL, CODE_FILES + [OUTPUT, PRODUCT, 'Faktorversiegelung.json', 'Faktorisierungsregister.json', 'Pruefplan.md'])
        assert first_seal['role'] == 'INDEPENDENT_FACTOR_INTERVAL_FIRST_SEAL_BEFORE_CROSS_COMPARISON'
        assert first_seal['main_interval_results_read_before_first_seal'] is False
    print(__import__('json').dumps({'execution_status': 'PASS', 'mode': 'WRITE_FIRST_RESULT' if args.write else 'READ_ONLY_REPLAY',
                                  'output_sha256': result_hash, 'summary': value['summary']}, sort_keys=True))


if __name__ == '__main__':
    main()
