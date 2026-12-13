"""Independent Fraction product proof; performs no polynomial factorization."""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from fraction_core import (SOURCE_COMMIT, VARIABLES, WITNESS_PINS, digest, encoded,
                           emit_or_check, factor_key, from_old_terms, from_terms,
                           multiply, primitive, rational, read_json, seal_check,
                           source_check, terms)

OUTPUT = 'audit_unabhaengig/Produktregister.json'
FIRST_SEAL = 'audit_unabhaengig/PRODUKT_ERSTVERSIEGELUNG.json'
CODE_FILES = ['audit_unabhaengig/fraction_core.py', 'audit_unabhaengig/produkt_pruefen.py',
              'audit_unabhaengig/intervalle_pruefen.py']


def family_product(family, old, label):
    variables = family['variables']
    assert variables == VARIABLES
    source_terms = old['witness_polynomial']
    witness_hash = sha256(encoded(source_terms)).hexdigest()
    assert witness_hash == old['witness_polynomial_sha256'] == WITNESS_PINS[label]
    assert family['source_witness_polynomial_sha256'] == witness_hash
    assert old['selected_row_indices'] == {'N25': [14, 15, 16, 18, 12, 13],
                                           'N26': [15, 16, 17, 19, 13, 14]}[label]
    assert old['selected_column_indices'] == list(range(6))
    assert old['selected_column_labels'] == ['w7', 'w8', 'w9', 'w10', 'tau', 'W']
    original = from_old_terms(source_terms, variables)
    raw = family['raw_factorization']
    raw_gamma = rational(raw['prefactor'])
    assert raw_gamma
    assert len(raw['factors']) == len(family['normalization'])
    reconstructed_gamma = raw_gamma
    grouped = {}
    normalized_trace = []
    for index, item in enumerate(raw['factors']):
        multiplicity = item['multiplicity']
        assert type(multiplicity) is int and 1 <= multiplicity <= 6
        poly = from_terms(item['terms'], variables)
        assert max(map(sum, poly)) > 0
        canonical, scalar, lcm, content, sign = primitive(poly)
        record = {'raw_factor_index': index, 'denominator_lcm': str(lcm),
                  'integer_content_gcd': str(content), 'lex_leading_sign': sign,
                  'normalization_scalar': str(scalar), 'canonical_terms': terms(canonical),
                  'multiplicity': multiplicity}
        for key, value in record.items():
            assert family['normalization'][index][key] == value, (label, index, key)
        normalized_trace.append(record)
        reconstructed_gamma *= scalar ** multiplicity
        key = factor_key(canonical)
        if key in grouped:
            grouped[key][1] += multiplicity
        else:
            grouped[key] = [canonical, multiplicity]
    gamma = rational(family['gamma'])
    assert gamma and gamma == reconstructed_gamma
    expected_keys = sorted(grouped)
    assert len(expected_keys) == len(family['factors'])
    independent_factors = []
    for index, (key, declared) in enumerate(zip(expected_keys, family['factors'])):
        poly, multiplicity = grouped[key]
        assert declared['id'] == f'f{index + 1}'
        assert declared['multiplicity'] == multiplicity
        assert from_terms(declared['terms'], variables, integral=True) == poly
        primitive_again, scalar, _, _, _ = primitive(poly)
        assert primitive_again == poly and scalar == 1
        factor_hash = sha256(encoded(terms(poly))).hexdigest()
        degree = max(map(sum, poly))
        assert declared['polynomial_sha256'] == factor_hash
        assert declared['total_degree'] == degree and declared['term_count'] == len(poly)
        independent_factors.append({'id': f'f{index + 1}', 'terms': terms(poly),
                                    'multiplicity': multiplicity, 'polynomial_sha256': factor_hash,
                                    'total_degree': degree, 'term_count': len(poly)})
    assert sum(f['multiplicity'] * f['total_degree'] for f in independent_factors) == old['witness_total_degree'] == 6
    expanded = {(0,) * len(variables): gamma}
    trace = []
    peak = 1
    for index, factor in enumerate(independent_factors):
        poly = from_terms(factor['terms'], variables, integral=True)
        for repetition in range(1, factor['multiplicity'] + 1):
            expanded, local_peak = multiply(expanded, poly)
            peak = max(peak, local_peak)
            canonical = terms(expanded)
            trace.append({'factor_id': factor['id'], 'factor_index': index,
                          'repetition': repetition, 'term_count': len(expanded),
                          'polynomial': canonical, 'polynomial_sha256': sha256(encoded(canonical)).hexdigest()})
    union = sorted(set(expanded) | set(original))
    comparisons = []
    for exponent in union:
        observed = expanded.get(exponent, Fraction(0))
        expected = original.get(exponent, Fraction(0))
        assert observed == expected, (label, exponent, observed, expected)
        comparisons.append({'exponents': list(exponent), 'product_coefficient': str(observed),
                            'original_coefficient': str(expected), 'equal': True})
    assert expanded == original
    return {'execution_status': 'PASS', 'variables': variables, 'gamma': str(gamma),
            'factors': independent_factors, 'normalization': normalized_trace,
            'original_witness_sha256': witness_hash,
            'exact_product_identity': 'PASS_ALL_COEFFICIENT_CELLS',
            'expanded_polynomial': terms(expanded), 'expanded_polynomial_terms': len(expanded),
            'expanded_polynomial_sha256': sha256(encoded(terms(expanded))).hexdigest(),
            'coefficient_cells': comparisons, 'multiplication_trace': trace,
            'maximum_explicit_intermediate_monomials': peak,
            'selected_row_indices': old['selected_row_indices'],
            'selected_column_indices': old['selected_column_indices'],
            'irreducibility_claim_by_this_checker': 'NOT_PERFORMED; NO_FACTORIZATION_ALGORITHM_CALLED',
            'stationary_interval_evaluations': 0}


def build(root):
    source, source_integrity = source_check(root)
    seal_check(root, 'Planversiegelung.json', CODE_FILES + ['Pruefplan.md'])
    factor_register = read_json(root / 'Faktorisierungsregister.json')
    assert factor_register['schema'] == 'fixed_witness_canonical_factorization_v0_1'
    assert factor_register['source_commit'] == SOURCE_COMMIT and factor_register['source_pr'] == 469
    assert factor_register['plan_sha256'] == digest(root / 'Pruefplan.md')
    old = read_json(source / 'Abhaengigkeitsregister.json')
    assert set(factor_register['families']) == {'N25', 'N26'}
    families = {label: family_product(factor_register['families'][label], old['rank_witnesses'][label], label)
                for label in ('N25', 'N26')}
    return {'schema': 'independent_fixed_factor_product_v0_1', 'execution_status': 'PASS',
            'source_commit': SOURCE_COMMIT, 'source_pr': 469,
            'plan_sha256': digest(root / 'Pruefplan.md'),
            'factor_register_sha256': digest(root / 'Faktorisierungsregister.json'),
            'implementation_files': {name: digest(root / name) for name in CODE_FILES},
            'source_integrity': source_integrity, 'families': families,
            'summary': {'independently_expanded_products': 2,
                        'coefficient_cells': sum(len(f['coefficient_cells']) for f in families.values()),
                        'product_identity_failures': 0, 'new_factorizations': 0,
                        'new_stationary_interval_evaluations': 0,
                        'maximum_explicit_intermediate_monomials': max(f['maximum_explicit_intermediate_monomials'] for f in families.values())},
            'method': 'Own Fraction coefficient dictionaries, exact primitive normalization, canonical factor aggregation and direct repeated polynomial multiplication; no main implementation imported.',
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
        assert not (root / 'Faktorversiegelung.json').exists(), 'First product proof must precede factor-interval seal'
        assert not (root / FIRST_SEAL).exists()
    value = build(root)
    result_hash = emit_or_check(root, OUTPUT, value, args.write)
    if args.write:
        first_seal = {'role': 'INDEPENDENT_PRODUCT_FIRST_SEAL_BEFORE_INTERVAL_EVALUATION',
                      'started_at_utc': start, 'completed_at_utc': datetime.now(timezone.utc).isoformat(),
                      'plan_sha256': digest(root / 'Pruefplan.md'),
                      'files': {name: digest(root / name) for name in CODE_FILES + [OUTPUT, 'Faktorisierungsregister.json', 'Pruefplan.md']},
                      'new_factor_interval_evaluations': 0}
        (root / FIRST_SEAL).write_bytes(encoded(first_seal))
    else:
        first_seal = seal_check(root, FIRST_SEAL, CODE_FILES + [OUTPUT, 'Faktorisierungsregister.json', 'Pruefplan.md'])
        assert first_seal['role'] == 'INDEPENDENT_PRODUCT_FIRST_SEAL_BEFORE_INTERVAL_EVALUATION'
        assert first_seal['new_factor_interval_evaluations'] == 0
    print(__import__('json').dumps({'execution_status': 'PASS', 'mode': 'WRITE_FIRST_RESULT' if args.write else 'READ_ONLY_REPLAY',
                                  'output_sha256': result_hash, 'summary': value['summary']}, sort_keys=True))


if __name__ == '__main__':
    main()
