"""Compare complete independently sealed factor-interval traces; no new evaluation."""
from __future__ import annotations
import argparse
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from fraction_core import (CASE_ORDER, SOURCE_COMMIT, bounds, digest, emit_or_check,
                           encoded, interval, read_json, seal_check)

OUTPUT = 'audit_unabhaengig/Vergleichsregister.json'
FIRST_SEAL = 'audit_unabhaengig/VERGLEICHSERSTVERSIEGELUNG.json'
PLAN = 'audit_unabhaengig/Vergleichsplan.md'
PLAN_SEAL = 'audit_unabhaengig/Vergleichsplanversiegelung.json'
CODE_FILES = ['audit_unabhaengig/vergleichen.py', 'audit_unabhaengig/fraction_core.py', PLAN]
PRIMARY = 'Faktor_Intervallregister.json'
INDEPENDENT = 'audit_unabhaengig/Faktor_Intervallregister.json'
PRODUCT = 'audit_unabhaengig/Produktregister.json'
SEALS = {
    'primary_factorization': ('Faktorisierung_Erstversiegelung.json', 'PRIMARY_FACTOR_FIRST_SEAL_BEFORE_INDEPENDENT_PRODUCT_AND_INTERVALS'),
    'independent_product': ('audit_unabhaengig/PRODUKT_ERSTVERSIEGELUNG.json', 'INDEPENDENT_PRODUCT_FIRST_SEAL_BEFORE_INTERVAL_EVALUATION'),
    'fixed_factors': ('Faktorversiegelung.json', 'FIXED_FACTORS_CODES_AND_INPUTS_BEFORE_FIRST_FACTOR_INTERVAL_EVALUATION'),
    'primary_intervals': ('Faktorintervalle_Erstversiegelung.json', 'PRIMARY_FACTOR_INTERVAL_FIRST_SEAL_BEFORE_CROSS_COMPARISON'),
    'independent_intervals': ('audit_unabhaengig/INTERVALL_ERSTVERSIEGELUNG.json', 'INDEPENDENT_FACTOR_INTERVAL_FIRST_SEAL_BEFORE_CROSS_COMPARISON'),
}
COMMON_CASE_FIELDS = [
    'N', 'family', 'm', 'source_final_state_sha256', 'variable_intervals_sha256',
    'source_witness_polynomial_sha256', 'gamma_interval', 'witness_interval',
    'old_expanded_witness_interval', 'old_expanded_witness_status', 'witness_status',
    'rank_status', 'zero_free', 'fixed_witness_identically_zero_on_box',
    'certified_exact_rank', 'global_rank_upper_bound',
    'scientific_witness_evaluations_for_this_case', 'new_state_refinements',
    'new_roots', 'alternative_witnesses',
]
COMMON_TOP_FIELDS = [
    'execution_status', 'source_commit', 'source_pr', 'plan_sha256',
    'factor_seal_sha256', 'factor_register_sha256', 'source_input_register_sha256',
    'independent_product_register_sha256', 'case_order', 'summary',
    'P3', 'pilot_radii', 'P3_checkpoints',
]


def utc(value):
    assert isinstance(value, str)
    result = datetime.fromisoformat(value.replace('Z', '+00:00'))
    assert result.tzinfo is not None
    return result.astimezone(timezone.utc)


def build(root):
    comparison_plan = seal_check(root, PLAN_SEAL, CODE_FILES)
    assert comparison_plan['role'] == 'INDEPENDENT_FULL_COMPARISON_PLAN_BEFORE_RESULT_INSPECTION'
    parsed_seals = {}
    for key, (name, role) in SEALS.items():
        parsed_seals[key] = seal_check(root, name)
        assert parsed_seals[key]['role'] == role
    assert PRIMARY in parsed_seals['primary_intervals']['files']
    assert INDEPENDENT in parsed_seals['independent_intervals']['files']
    assert PRODUCT in parsed_seals['independent_product']['files']
    assert 'Faktorisierungsregister.json' in parsed_seals['primary_factorization']['files']
    assert parsed_seals['fixed_factors']['new_factor_interval_evaluations_at_seal'] == 0
    assert parsed_seals['primary_intervals']['independent_interval_results_read_before_first_seal'] is False
    assert parsed_seals['independent_intervals']['main_interval_results_read_before_first_seal'] is False
    times = {
        'primary_factorization_first_seal': parsed_seals['primary_factorization']['created_utc'],
        'independent_product_start': parsed_seals['independent_product']['started_at_utc'],
        'independent_product_first_seal': parsed_seals['independent_product']['completed_at_utc'],
        'fixed_factor_seal': parsed_seals['fixed_factors']['created_utc'],
        'primary_interval_start': parsed_seals['primary_intervals']['started_at_utc'],
        'primary_interval_first_seal': parsed_seals['primary_intervals']['created_utc'],
        'independent_interval_start': parsed_seals['independent_intervals']['started_at_utc'],
        'independent_interval_first_seal': parsed_seals['independent_intervals']['completed_at_utc'],
        'comparison_code_and_plan_seal': comparison_plan['created_utc'],
    }
    t = {key: utc(value) for key, value in times.items()}
    assert t['primary_factorization_first_seal'] <= t['independent_product_start'] <= t['independent_product_first_seal'] <= t['fixed_factor_seal']
    for branch in ('primary', 'independent'):
        assert t['fixed_factor_seal'] <= t[f'{branch}_interval_start'] <= t[f'{branch}_interval_first_seal']
    assert max(t.values()) <= datetime.now(timezone.utc)
    # Only after validating every prior seal do we open both result registers.
    primary = read_json(root / PRIMARY)
    independent = read_json(root / INDEPENDENT)
    product = read_json(root / PRODUCT)
    factor_register = read_json(root / 'Faktorisierungsregister.json')
    assert primary['schema'] == 'fixed_witness_primary_factor_intervals_v0_1'
    assert independent['schema'] == 'independent_fixed_factor_intervals_v0_1'
    assert product['execution_status'] == primary['execution_status'] == independent['execution_status'] == 'PASS'
    assert primary['source_commit'] == independent['source_commit'] == SOURCE_COMMIT
    assert primary['source_pr'] == independent['source_pr'] == 469
    for field in COMMON_TOP_FIELDS:
        assert primary[field] == independent[field], ('Top-level mismatch', field)
    assert primary['case_order'] == independent['case_order'] == CASE_ORDER
    assert set(primary['cases']) == set(independent['cases']) == set(CASE_ORDER)
    for field in ('full_state_interval_pairs', 'active_variable_interval_pairs',
                  'unchanged_held_interval_pairs', 'unchanged_zero_weight_interval_pairs'):
        assert primary['input_checks'][field] == independent['input_checks'][field]
    factor_hash = digest(root / 'Faktorisierungsregister.json')
    assert product['factor_register_sha256'] == primary['factor_register_sha256'] == factor_hash
    for label in ('N25', 'N26'):
        assert product['families'][label]['factors'] == factor_register['families'][label]['factors']
        assert product['families'][label]['gamma'] == factor_register['families'][label]['gamma']
        assert product['families'][label]['exact_product_identity'] == 'PASS_ALL_COEFFICIENT_CELLS'
    counts = Counter()
    case_results = {}

    def pair(value, category):
        assert bounds(interval(value)) == value
        counts[category] += 1
        counts['all_interval_field_occurrences'] += 1
        counts['all_endpoint_string_occurrences'] += 2

    for name in CASE_ORDER:
        left = primary['cases'][name]
        right = independent['cases'][name]
        for field in COMMON_CASE_FIELDS:
            assert left[field] == right[field], (name, field)
            counts['case_scalar_or_container_fields'] += 1
        for field in ('gamma_interval', 'witness_interval', 'old_expanded_witness_interval'):
            pair(left[field], 'case_interval_fields')
        assert left['factor_intervals'] == right['factor_intervals'], ('Complete factor trace mismatch', name)
        factor_count = term_count = power_count = 0
        label = name.split('_')[0]
        factors = factor_register['families'][label]['factors']
        assert len(left['factor_intervals']) == len(factors)
        for index, (record, factor) in enumerate(zip(left['factor_intervals'], factors)):
            assert record['id'] == factor['id'] == f'f{index + 1}'
            assert record['polynomial_sha256'] == factor['polynomial_sha256']
            assert record['multiplicity'] == factor['multiplicity']
            assert len(record['term_intervals']) == len(record['term_records']) == factor['term_count']
            factor_count += 1
            for field in ('factor_interval', 'powered_interval', 'product_before', 'product_after'):
                pair(record[field], 'factor_interval_fields')
            for term_index, (raw_bound, term_record, factor_term) in enumerate(zip(record['term_intervals'], record['term_records'], factor['terms'])):
                pair(raw_bound, 'term_interval_list_entries')
                assert term_record['coefficient'] == factor_term['coefficient']
                assert term_record['exponents'] == factor_term['exponents']
                assert term_record['term_interval'] == raw_bound
                term_count += 1
                for field in ('term_interval', 'sum_before', 'sum_after'):
                    pair(term_record[field], 'term_trace_interval_fields')
                expected_powers = [(v, e) for v, e in zip(factor_register['families'][label]['variables'], factor_term['exponents']) if e]
                assert [(step['variable'], step['exponent']) for step in term_record['power_steps']] == expected_powers
                for step in term_record['power_steps']:
                    power_count += 1
                    for field in ('source_interval', 'power_interval', 'product_before', 'product_after'):
                        pair(step[field], 'variable_power_trace_interval_fields')
        counts['cases'] += 1
        counts['factor_records'] += factor_count
        counts['term_records'] += term_count
        counts['variable_power_records'] += power_count
        counts['new_end_intervals'] += 1
        case_results[name] = {'execution_status': 'PASS_ALL_SHARED_FIELDS_AND_TRACE_ENDPOINTS',
                              'source_final_state_sha256': left['source_final_state_sha256'],
                              'factor_records': factor_count, 'term_records': term_count,
                              'variable_power_records': power_count,
                              'witness_interval': left['witness_interval'],
                              'witness_status': left['witness_status'], 'rank_status': left['rank_status']}
    assert counts['cases'] == counts['new_end_intervals'] == 32
    assert counts['factor_records'] == primary['summary']['factor_evaluations']
    assert counts['term_records'] == primary['summary']['monomial_evaluations']
    bound_files = [PRIMARY, INDEPENDENT, PRODUCT, 'Faktorisierungsregister.json', 'Pruefplan.md', PLAN_SEAL]
    bound_files += [name for name, _ in SEALS.values()]
    families = {}
    for label in ('N25', 'N26'):
        selected = [x for name, x in case_results.items() if name.startswith(label + '_')]
        families[label] = {'cases': len(selected),
                           'witness_status_counts': dict(sorted(Counter(x['witness_status'] for x in selected).items())),
                           'rank_status_counts': dict(sorted(Counter(x['rank_status'] for x in selected).items()))}
    return {'schema': 'independent_fixed_factor_full_comparison_v0_1', 'execution_status': 'PASS',
            'source_commit': SOURCE_COMMIT, 'source_pr': 469,
            'plan_sha256': digest(root / 'Pruefplan.md'),
            'comparison_plan_sha256': digest(root / PLAN),
            'comparison_plan_seal_sha256': digest(root / PLAN_SEAL),
            'files': {name: digest(root / name) for name in sorted(bound_files)},
            'implementation_files': {name: digest(root / name) for name in CODE_FILES},
            'chronology': {'execution_status': 'PASS_INTERNAL_SEAL_ORDER', 'recorded_utc_times': times,
                           'external_or_blind_preregistration': False},
            'case_order': CASE_ORDER, 'cases': case_results, 'families': families,
            'counts': dict(sorted(counts.items())),
            'counts_note': 'Interval and endpoint counts are serialized field occurrences, including repeated values in complete traces; not distinct scientific evaluations.',
            'summary': {'same_prescribed_cases': 32,
                        'witness_status_counts': primary['summary']['witness_status_counts'],
                        'rank_status_counts': primary['summary']['rank_status_counts'],
                        'mismatches': 0, 'new_factorizations': 0, 'new_polynomial_evaluations': 0,
                        'new_stationary_cases': 0, 'new_witness_selections': 0},
            'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--package-root', '--main-root', dest='root', type=Path, default=Path(__file__).resolve().parents[1])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--write', action='store_true')
    mode.add_argument('--check', action='store_true')
    args = parser.parse_args()
    root = args.root.resolve()
    started = datetime.now(timezone.utc).isoformat()
    if args.write:
        assert not (root / 'SHA256SUMS').exists() and not (root / OUTPUT).exists() and not (root / FIRST_SEAL).exists()
    value = build(root)
    output_hash = emit_or_check(root, OUTPUT, value, args.write)
    if args.write:
        first = {'role': 'INDEPENDENT_FULL_COMPARISON_FIRST_SEAL',
                 'started_at_utc': started, 'completed_at_utc': datetime.now(timezone.utc).isoformat(),
                 'plan_sha256': digest(root / 'Pruefplan.md'),
                 'files': {name: digest(root / name) for name in CODE_FILES + [OUTPUT, PLAN_SEAL, PRIMARY, INDEPENDENT, PRODUCT]},
                 'new_polynomial_evaluations': 0, 'new_scientific_case_selections': 0}
        (root / FIRST_SEAL).write_bytes(encoded(first))
    else:
        first = seal_check(root, FIRST_SEAL, CODE_FILES + [OUTPUT, PLAN_SEAL, PRIMARY, INDEPENDENT, PRODUCT])
        assert first['role'] == 'INDEPENDENT_FULL_COMPARISON_FIRST_SEAL'
    print(__import__('json').dumps({'execution_status': 'PASS', 'output_sha256': output_hash,
                                  'counts': value['counts'], 'summary': value['summary']}, sort_keys=True))


if __name__ == '__main__':
    main()
