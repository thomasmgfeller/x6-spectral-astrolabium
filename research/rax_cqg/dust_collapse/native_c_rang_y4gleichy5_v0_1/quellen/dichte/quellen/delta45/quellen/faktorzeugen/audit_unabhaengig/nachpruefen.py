"""Post-execution descriptive audit of stored results; no polynomial evaluation."""
from __future__ import annotations
import argparse
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import sys

sys.dont_write_bytecode = True
from fraction_core import CASE_ORDER, digest, emit_or_check, encoded, interval, read_json

OUTPUT = 'audit_unabhaengig/Nachauditregister.json'


def approximation(value):
    with localcontext() as context:
        context.prec = 60
        return format(Decimal(value.numerator) / Decimal(value.denominator), '.18g')


def build(root):
    factors = read_json(root / 'Faktorisierungsregister.json')
    values = read_json(root / 'audit_unabhaengig/Faktor_Intervallregister.json')
    comparison = read_json(root / 'audit_unabhaengig/Vergleichsregister.json')
    inputs = read_json(root / 'quellen/vorstudie/Eingabenregister.json')
    observed = read_json(root / 'audit_unabhaengig/Erstlaufnachweise.json')
    assert values['execution_status'] == comparison['execution_status'] == 'PASS'
    assert values['case_order'] == comparison['case_order'] == inputs['case_order'] == CASE_ORDER
    source_artifacts = {
        'first_independent_product': 'audit_unabhaengig/Produktregister.json',
        'first_independent_intervals': 'audit_unabhaengig/Faktor_Intervallregister.json',
        'first_full_comparison': 'audit_unabhaengig/Vergleichsregister.json',
    }
    assert set(observed['records']) == set(source_artifacts)
    execution_summary = {}
    for label, item in observed['records'].items():
        assert sha256(item['source_record_text'].encode()).hexdigest() == item['source_record_sha256']
        record = json.loads(item['source_record_text'])
        assert record == item['record']
        assert sha256(item['stdout_text'].encode()).hexdigest() == record['stdout_sha256']
        assert sha256(item['stderr_text'].encode()).hexdigest() == record['stderr_sha256']
        assert record['execution_status'] == 'PASS' and record['exit_code'] == 0
        assert record['error'] is None and record['pinned_bytes_membership_and_mtimes'] == 'UNCHANGED'
        stdout = json.loads(item['stdout_text'])
        assert stdout['execution_status'] == 'PASS'
        assert stdout['output_sha256'] == digest(root / source_artifacts[label])
        execution_summary[label] = {key: record[key] for key in ('started_at_utc', 'completed_at_utc', 'elapsed_seconds', 'exit_code', 'pinned_sources_and_presealed_files', 'pinned_bytes_membership_and_mtimes')}
    support_records = {}
    for label in ('N25', 'N26'):
        family = factors['families'][label]
        supports = []
        for factor in family['factors']:
            support = sorted({family['variables'][i] for term in factor['terms']
                              for i, exponent in enumerate(term['exponents']) if exponent})
            assert all(sum(term['exponents']) == 1 for term in factor['terms'])
            supports.append({'id': factor['id'], 'variables': support})
        assert len(supports) == 6
        flattened = [variable for support in supports for variable in support['variables']]
        assert len(flattened) == len(set(flattened)) == 11
        f4 = family['factors'][3]
        assert f4['id'] == 'f4'
        expected = []
        for variable, coefficient in [('y5', '-1'), ('y4', '1')]:
            powers = [0] * len(family['variables'])
            powers[family['variables'].index(variable)] = 1
            expected.append({'coefficient': coefficient, 'exponents': powers})
        assert f4['terms'] == expected
        support_records[label] = {'factor_supports': supports,
                                 'supports_pairwise_disjoint': True,
                                 'full_supported_variable_count': len(flattened),
                                 'f4_exact_terms_match_y4_minus_y5': True,
                                 'all_six_factors_homogeneous_linear': True}
    cases = {}
    ratios = {}
    for name in CASE_ORDER:
        case = values['cases'][name]
        label = name.split('_')[0]
        zero_factors = []
        zero_free_factors = []
        for factor in case['factor_intervals']:
            lo, hi = interval(factor['factor_interval'])
            (zero_factors if lo <= 0 <= hi else zero_free_factors).append(factor['id'])
        assert zero_factors == ['f4'] and len(zero_free_factors) == 5
        lo, hi = interval(case['witness_interval'])
        old_lo, old_hi = interval(case['old_expanded_witness_interval'])
        assert old_lo <= lo <= 0 <= hi <= old_hi
        assert old_lo < lo or hi < old_hi
        assert lo < hi and old_lo < old_hi
        ratio = (hi - lo) / (old_hi - old_lo)
        assert 0 < ratio < 1
        ratios[name] = ratio
        mapping = inputs['cases'][name]['variable_to_state_slot']
        used = [v for factor in support_records[label]['factor_supports'] for v in factor['variables']]
        slots = [tuple(mapping[v]) for v in used]
        assert len(set(slots)) == len(slots) == 11
        cases[name] = {'zero_containing_factor_ids': zero_factors,
                       'zero_free_factor_ids': zero_free_factors,
                       'factor_interval_is_strict_subset_of_old': True,
                       'factor_width': str(hi - lo), 'old_expanded_width': str(old_hi - old_lo),
                       'exact_width_ratio_new_over_old': str(ratio),
                       'descriptive_width_ratio_approximation': approximation(ratio),
                       'supported_slots_pairwise_distinct': True,
                       'witness_status': case['witness_status'], 'rank_status': case['rank_status']}
    least = min(ratios.values())
    greatest = max(ratios.values())
    files = ['Faktorisierungsregister.json', 'audit_unabhaengig/Faktor_Intervallregister.json',
             'audit_unabhaengig/Vergleichsregister.json', 'audit_unabhaengig/Produktregister.json',
             'quellen/vorstudie/Eingabenregister.json', 'audit_unabhaengig/Erstlaufnachweise.json',
             'audit_unabhaengig/nachpruefen.py', 'audit_unabhaengig/fraction_core.py']
    return {'schema': 'independent_post_execution_factor_description_v0_1',
            'execution_status': 'PASS',
            'record_role': 'POST_EXECUTION_DESCRIPTIVE_AUDIT_OF_ALREADY_SEALED_OUTPUTS',
            'pre_registered_scientific_test': False,
            'files': {name: digest(root / name) for name in files},
            'observed_first_executions': execution_summary,
            'families': support_records, 'case_order': CASE_ORDER, 'cases': cases,
            'summary': {'same_existing_cases_described': 32, 'strict_interval_subsets': 32,
                        'cases_with_f4_as_unique_zero_containing_factor': 32,
                        'other_zero_free_factor_intervals': 160,
                        'new_over_old_width_ratio_min_exact': str(least),
                        'new_over_old_width_ratio_min_approximation': approximation(least),
                        'minimum_cases': [name for name in CASE_ORDER if ratios[name] == least],
                        'new_over_old_width_ratio_max_exact': str(greatest),
                        'new_over_old_width_ratio_max_approximation': approximation(greatest),
                        'maximum_cases': [name for name in CASE_ORDER if ratios[name] == greatest],
                        'witness_status_counts': dict(sorted(Counter(x['witness_status'] for x in cases.values()).items())),
                        'rank_status_counts': dict(sorted(Counter(x['rank_status'] for x in cases.values()).items())),
                        'new_polynomial_evaluations': 0, 'new_factorizations': 0,
                        'new_scientific_case_selections': 0, 'interval_intersections': 0},
            'scope': 'Comparisons and widths are calculated only from stored exact endpoints. Support/slot checks inspect the fixed terms and mappings, with no new polynomial evaluation. Any Cartesian-box range theorem is a separate mathematical argument; no stationary zero point or total-rank deficiency is asserted here.',
            'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--package-root', '--main-root', dest='root', type=Path, default=Path(__file__).resolve().parents[1])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--write', action='store_true')
    mode.add_argument('--check', action='store_true')
    args = parser.parse_args()
    root = args.root.resolve()
    if args.write:
        assert not (root / 'SHA256SUMS').exists() and not (root / OUTPUT).exists()
    result = build(root)
    result_hash = emit_or_check(root, OUTPUT, result, args.write)
    print(json.dumps({'execution_status': 'PASS', 'output_sha256': result_hash,
                      'scope': 'DESCRIPTIVE_READBACK_ONLY_NO_NEW_POLYNOMIAL_EVALUATION',
                      'summary': {key: value for key, value in result['summary'].items() if not key.endswith('_exact')}}, sort_keys=True))


if __name__ == '__main__':
    main()
