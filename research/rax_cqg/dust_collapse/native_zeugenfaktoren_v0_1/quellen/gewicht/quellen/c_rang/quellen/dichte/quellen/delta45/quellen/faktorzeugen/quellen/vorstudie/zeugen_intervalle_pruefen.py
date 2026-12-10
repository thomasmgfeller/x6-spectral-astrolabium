"""Evaluate only the two sealed expanded witnesses on the 32 fixed final_state boxes.

Exact Fraction interval arithmetic; no midpoint substitutions, factoring,
new boxes, row choices or numerical roots. Default/--check is read-only.
"""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Active assertions are required.')
sys.dont_write_bytecode = True
from quellen_pruefen import verify, encoded, PLAN_SHA, SOURCE_COMMIT
ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / 'Zeugen_Intervallregister.json'
CASES = tuple(f'N{n}_{family}_{m}' for n in (25, 26) for family in ('heavy', 'light') for m in range(20, 28))


def compact(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()


def interval(raw):
    assert isinstance(raw, list) and len(raw) == 2
    lo, hi = map(Q, raw)
    assert lo <= hi
    return lo, hi


def multiply(x, y):
    products = [a * b for a in x for b in y]
    return min(products), max(products)


def power(x, degree):
    assert type(degree) is int and degree >= 0
    if degree == 0:
        return Q(1), Q(1)
    lo, hi = x
    if degree % 2:
        return lo ** degree, hi ** degree
    values = (lo ** degree, hi ** degree)
    return (Q(0) if lo <= 0 <= hi else min(values)), max(values)


def evaluate(terms, variables):
    assert terms == sorted(terms, key=lambda t: tuple((v, p) for v, p in t['powers']))
    total = Q(0), Q(0)
    term_bounds = []
    for term in terms:
        coeff = Q(term['coefficient'])
        assert coeff and str(coeff) == term['coefficient']
        powers = term['powers']
        assert powers == sorted(powers) and len({v for v, _ in powers}) == len(powers)
        bound = coeff, coeff
        for name, exponent in powers:
            assert name in variables and not name.startswith('pbar')
            assert type(exponent) is int and exponent > 0
            bound = multiply(bound, power(interval(variables[name]), exponent))
        term_bounds.append([str(bound[0]), str(bound[1])])
        total = total[0] + bound[0], total[1] + bound[1]
    return total, term_bounds


def outer_decimal(value, places=12):
    scale = 10 ** places
    lower = (value.numerator * scale) // value.denominator
    upper = -((-value.numerator * scale) // value.denominator)
    def fixed(integer):
        sign = '-' if integer < 0 else ''
        whole, fractional = divmod(abs(integer), scale)
        return f'{sign}{whole}.{fractional:0{places}d}'
    return [fixed(lower), fixed(upper)]


def controls():
    assert power((Q(-2), Q(3)), 0) == (1, 1)
    assert power((Q(-2), Q(3)), 2) == (0, 9)
    assert power((Q(-2), Q(3)), 3) == (-8, 27)
    assert power((Q(-3), Q(-2)), 2) == (4, 9)
    assert multiply((Q(-2), Q(3)), (Q(-5), Q(7))) == (-15, 21)
    assert multiply((Q(-2), Q(-2)), (Q(3), Q(5))) == (-10, -6)
    assert outer_decimal(Q(-1, 3)) == ['-0.333333333334', '-0.333333333333']
    cancellation, _ = evaluate([
        {'coefficient': '-1', 'powers': [['x', 1]]},
        {'coefficient': '1', 'powers': [['x', 2]]},
    ], {'x': ['0', '1']})
    assert cancellation == (-1, 1)  # Deliberately keeps interval dependency overestimation.
    return {'exact_interval_controls': 8, 'execution_status': 'PASS'}


def build():
    source = verify()
    implementation_controls = controls()
    seal = json.loads((ROOT / 'Zeugenversiegelung.json').read_text())
    assert seal['role'] == 'FIXED_WITNESSES_AND_INPUTS_BEFORE_FIRST_STATIONARY_INTERVAL_EVALUATION'
    assert seal['new_stationary_witness_interval_evaluations_at_seal'] == 0
    assert seal['plan_sha256'] == PLAN_SHA
    for name, digest in seal['files'].items():
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    first = json.loads((ROOT / 'Erstversiegelung_Hauptrechnung.json').read_text())
    for name, digest in first['files'].items():
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    main = json.loads((ROOT / 'Abhaengigkeitsregister.json').read_text())
    inputs = json.loads((ROOT / 'Eingabenregister.json').read_text())
    assert main['execution_status'] == inputs['execution_status'] == 'PASS'
    assert set(inputs['cases']) == set(CASES)
    cases = {}
    for name in CASES:
        n = int(name.split('_')[0][1:])
        key = f'N{n}'
        entry = inputs['cases'][name]
        state = entry['final_state']
        assert len(state['y']) == len(state['w']) == n
        assert sha256(compact(state)).hexdigest() == entry['source_final_state_sha256']
        variables = entry['variable_intervals']
        assert variables['tau'] == state['y'][n - 1]
        assert variables['W'] == state['w'][n - 1]
        assert variables['y7'] == state['y'][7]
        for label, raw in variables.items():
            if label[0] in ('y', 'w'):
                index = int(label[1:])
                assert index != n - 1 and raw == state[label[0]][index]
        for i in (15, 17, 20, 22):
            assert interval(state['w'][i]) == (0, 0)
        witness = main['rank_witnesses'][key]
        terms = witness['witness_polynomial']
        assert sha256(encoded(terms)).hexdigest() == witness['witness_polynomial_sha256']
        assert witness['direct_original_subdeterminant_check'] == 'PASS'
        assert witness['uneliminated_variable_denominators_in_witness'] == []
        rank = witness['generic_rank']
        assert rank == witness['global_symbolic_rank_upper_bound']
        bounds, term_bounds = evaluate(terms, variables)
        lo, hi = bounds
        zero_free = lo > 0 or hi < 0
        status = f'CERTIFIED_RANK_{rank}' if zero_free else 'OPEN'
        cases[name] = {'N': n, 'family': name.split('_')[1], 'm': int(name.split('_')[2]),
                       'source_final_state_sha256': entry['source_final_state_sha256'],
                       'variable_intervals_sha256': sha256(compact(variables)).hexdigest(),
                       'witness_polynomial_sha256': witness['witness_polynomial_sha256'],
                       'witness_row_indices': witness['selected_row_indices'],
                       'witness_column_indices': witness['selected_column_indices'],
                       'witness_terms': len(terms), 'term_bounds': term_bounds,
                       'witness_interval': [str(lo), str(hi)],
                       'witness_interval_outer_decimal_12': [outer_decimal(lo)[0], outer_decimal(hi)[1]],
                       'zero_free': zero_free,
                       'sign': ('POSITIVE' if lo > 0 else 'NEGATIVE') if zero_free else 'UNRESOLVED',
                       'global_rank_upper_bound': rank,
                       'certified_rank_lower_bound': rank if zero_free else 0,
                       'certified_exact_rank': rank if zero_free else None,
                       'status': status, 'scientific_witness_evaluations_for_this_case': 1,
                       'new_state_refinements': 0, 'midpoint_substitutions': 0,
                       'scope': 'Entire unchanged archived final_state box; map interpretation at its certified stationary solution'}
    return {'schema': 'six_argument_fixed_witness_interval_v0_1', 'execution_status': 'PASS',
            'source_commit': SOURCE_COMMIT, 'source_pr': 468, 'plan_sha256': PLAN_SHA,
            'source_integrity': source, 'implementation_controls': implementation_controls,
            'input_register_sha256': sha256((ROOT / 'Eingabenregister.json').read_bytes()).hexdigest(),
            'witness_seal_sha256': sha256((ROOT / 'Zeugenversiegelung.json').read_bytes()).hexdigest(),
            'case_order': list(CASES), 'cases': cases,
            'summary': {'scientific_cases': 32, 'fixed_witnesses': 2,
                        'scientific_witness_evaluations': 32,
                        'status_counts': dict(sorted(Counter(x['status'] for x in cases.values()).items())),
                        'sign_counts': dict(sorted(Counter(x['sign'] for x in cases.values()).items())),
                        'new_parameter_points': 0, 'new_root_searches': 0,
                        'new_state_refinements': 0, 'alternative_witnesses': 0,
                        'new_response_blocks': 0, 'new_image_cuts': 0,
                        'numeric_scale_choices': 0, 'expanded_parameter_domains': 0,
                        'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN'},
            'method': 'Expanded canonical polynomial; exact Fraction powers and products; ascending lexicographic monomial sum; no factoring or midpoint replacement'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--write', action='store_true')
    group.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.write:
        assert not (ROOT / 'SHA256SUMS').exists() and not OUTPUT.exists(), 'No replacement of the original interval experiment'
    value = build()
    raw = encoded(value)
    if args.write:
        OUTPUT.write_bytes(raw)
    else:
        assert OUTPUT.read_bytes() == raw, 'Witness interval register differs'
    print(json.dumps({'execution_status': 'PASS', 'summary': value['summary'],
                      'register_sha256': sha256(raw).hexdigest()}, sort_keys=True))


if __name__ == '__main__':
    main()
