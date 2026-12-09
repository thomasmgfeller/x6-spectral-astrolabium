#!/usr/bin/env python3
"""Independent fixed rank experiment. Science requires the sealed plan.

Only this directory's own arithmetic is imported.  The controls mode touches
no scientific sources.  First scientific outputs are never overwritten.
"""
import sys
sys.dont_write_bytecode = True
import argparse
import hashlib
import json
import signal
import time
from fractions import Fraction
from pathlib import Path
from polynome_eigen import Ring, Guard, ContractFailure
from elimination_eigen import PolynomialTable, eliminate
from intervalle_eigen import (
    read_interval, encode, add_interval, multiply_interval, power_interval,
    evaluate_terms,
)

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'quellen' / 'dichte'
DEPENDENCY = SOURCE / 'quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/Abhaengigkeitsregister.json'
INPUTS = SOURCE / 'quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json'
Q_NAMES = ['w7', 'w8', 'w9', 'w10', 'tau', 'W']
SOURCE_PINS = {
    DEPENDENCY: '6cb60bd92b85f24e5f489f3f6665b2010592bf21f762155bd43b2dc9db6a8938',
    INPUTS: '7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5',
    SOURCE / 'Integrationsregister.json': '6ba1d8d3922a694aea9617939f42bbc8151e46bbb4ac1c6f7839e633b95949af',
}


def hard_family_timeout(_signum, _frame):
    raise ContractFailure('TIME_BUDGET_HARD_TIMEOUT')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def canonical_digest(value):
    raw = json.dumps(value, sort_keys=True, ensure_ascii=False,
                     separators=(',', ':')).encode()
    return hashlib.sha256(raw).hexdigest()


def verify_seal(name):
    path = ROOT / name
    data = read_json(path)
    files = data['files']
    if not isinstance(files, dict) or not files:
        raise ContractFailure('INVALID_SEAL_FILES')
    if 'file_count' in data and data['file_count'] != len(files):
        raise ContractFailure('SEAL_FILE_COUNT_MISMATCH')
    if name == 'Planversiegelung.json':
        sources = {str(p.relative_to(ROOT)) for p in (ROOT / 'quellen').rglob('*')
                   if p.is_file()}
        if len(sources) != 428 or not sources.issubset(files):
            raise ContractFailure('INCOMPLETE_BOUND_SOURCE_INVENTORY')
        if not set(code_pins()).issubset(files):
            raise ContractFailure('INDEPENDENT_CODE_NOT_FULLY_SEALED')
    elif name == 'Symbolversiegelung.json':
        required = {'audit_unabhaengig/Symbolregister.json', 'Symbolvergleich.json'}
        if not required.issubset(files):
            raise ContractFailure('SYMBOL_REGISTER_OR_COMPARISON_NOT_SEALED')
    for relative, expected in files.items():
        child = ROOT / relative
        if not child.resolve().is_relative_to(ROOT):
            raise ContractFailure('SEAL_PATH_OUTSIDE_PACKAGE')
        if not child.is_file() or digest(child) != expected:
            raise ContractFailure('SEAL_FILE_MISMATCH:' + relative)
    return digest(path)


def monitor(guard):
    # Deliberately no Guard.check here: timeout/monomial failures must themselves
    # be serializable without throwing a second exception.
    return {
        'wall_limit_seconds': guard.seconds,
        'maximum_explicit_polynomial_dictionary_monomials': guard.max_support,
        'monomial_limit': guard.monomials,
        'coefficient_contributions': guard.contributions,
        'guard_observations': guard.observations,
        'global_process_memory_bound_claimed': False,
    }


def code_pins():
    return {str(p.relative_to(ROOT)): digest(p)
            for p in sorted(Path(__file__).parent.glob('*.py'))}


def source_data():
    for path, expected in SOURCE_PINS.items():
        if digest(path) != expected:
            raise ContractFailure('BOUND_SOURCE_HASH_MISMATCH:' + str(path.relative_to(ROOT)))
    dependencies = read_json(DEPENDENCY)
    inputs = read_json(INPUTS)
    inherited = read_json(SOURCE / 'Integrationsregister.json')
    expected_order = [f'N{n}_{side}_{power}' for n in (25, 26)
                      for side in ('heavy', 'light') for power in range(20, 28)]
    if inputs['case_order'] != expected_order or inherited['case_order'] != expected_order:
        raise ContractFailure('SOURCE_CASE_ORDER_MISMATCH')
    for name in expected_order:
        first = inputs['cases'][name]
        second = inherited['cases'][name]
        state_hash = canonical_digest(first['final_state'])
        if state_hash != first['final_state_sha256'] or state_hash != first['source_final_state_sha256']:
            raise ContractFailure('SOURCE_STATE_CONTENT_HASH_MISMATCH:' + name)
        if canonical_digest(first['variable_intervals']) != first['variable_intervals_sha256']:
            raise ContractFailure('SOURCE_INTERVAL_CONTENT_HASH_MISMATCH:' + name)
        if first['source_final_state_sha256'] != second['source_final_state_sha256']:
            raise ContractFailure('SOURCE_STATE_BINDING_MISMATCH:' + name)
        if second['delta_conclusion'] != 'DELTA_ZERO_ON_STATIONARY_SET':
            raise ContractFailure('INHERITED_EQUALITY_NOT_PROVED:' + name)
        if second['inherited_existence_status'] != 'PASS':
            raise ContractFailure('INHERITED_EXISTENCE_NOT_PASS:' + name)
        if second['inherited_M_regularity_status'] != 'REGULAR_BY_EXACT_SCHUR_FACTORIZATION':
            raise ContractFailure('INHERITED_M_REGULARITY_NOT_CERTIFIED:' + name)
    return dependencies, inputs


def family_result(n, dependency, input_data, timings):
    key = f'N{n}'
    source_family = dependency['families'][key]
    source_c = source_family['C']
    variables = sorted(input_data['family_variable_maps'][key]['active_variable_to_source_slot'])
    if len(variables) != (46 if n == 25 else 48):
        raise ContractFailure('UNEXPECTED_ACTIVE_VARIABLE_COUNT')
    if source_c['shape'] != [32 if n == 25 else 34, 6]:
        raise ContractFailure('UNEXPECTED_C_SHAPE')
    if source_c['column_labels'] != Q_NAMES or source_family['q'] != Q_NAMES:
        raise ContractFailure('UNEXPECTED_COLUMN_ORDER')
    if len(source_c['entries']) != source_c['shape'][0] or any(len(row) != 6 for row in source_c['entries']):
        raise ContractFailure('SOURCE_C_DIMENSION_MISMATCH')
    if len(source_c['row_labels']) != source_c['shape'][0]:
        raise ContractFailure('SOURCE_ROW_LABEL_COUNT_MISMATCH')
    guard = Guard(variables)
    ring = Ring(guard)
    table = PolynomialTable(ring)
    progress = {'phase': 'ORIGINAL_C'}
    previous_alarm_handler = signal.getsignal(signal.SIGALRM)
    signal.signal(signal.SIGALRM, hard_family_timeout)
    signal.setitimer(signal.ITIMER_REAL, max(0.000001, guard.seconds - (time.monotonic() - guard.started)))
    try:
        original = []
        for raw_row in source_c['entries']:
            original.append([ring.parse_source(cell) for cell in raw_row])
        original_refs = table.matrix(original)
        progress['original_C_refs'] = original_refs
        progress['phase'] = 'RESTRICTION'
        restricted = []
        for row in original:
            restricted.append([ring.restrict_equal_clock(cell) for cell in row])
        restricted_refs = table.matrix(restricted)
        progress['restricted_C_refs'] = restricted_refs
        progress['phase'] = 'ELIMINATION_AND_WITNESS'
        elimination, witness_matrix, witness = eliminate(ring, restricted, table, progress)
        rows = elimination['pivot_original_rows']
        columns = elimination['pivot_columns']
        result = {
            'N': n,
            'variable_order': variables,
            'shape': source_c['shape'],
            'row_labels': source_c['row_labels'],
            'column_labels': Q_NAMES,
            'original_C_refs': original_refs,
            'restricted_C_refs': restricted_refs,
            'elimination': elimination,
            'witness': {
                'row_indices': rows,
                'column_indices': columns,
                'row_labels': [source_c['row_labels'][i] for i in rows],
                'column_labels': [Q_NAMES[i] for i in columns],
                'matrix_refs': table.matrix(witness_matrix),
                'polynomial_ref': table.reference(witness),
                'nonzero': bool(witness),
            },
            'polynomial_table': dict(sorted(table.entries.items())),
        }
        guard.check()
        timings[key] = time.monotonic() - guard.started
        return result, monitor(guard), None
    except Exception as error:
        timings[key] = time.monotonic() - guard.started
        failure = {
            'status': 'NOT_CERTIFIED',
            'error_type': type(error).__name__,
            'reason': str(error),
            'partial_proof': progress,
            'polynomial_table': dict(sorted(table.entries.items())),
        }
        return None, monitor(guard), failure
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous_alarm_handler)


def symbolic():
    plan = verify_seal('Planversiegelung.json')
    dependencies, inputs = source_data()
    families, monitors, failures, timings = {}, {}, {}, {}
    for n in (25, 26):
        key = f'N{n}'
        try:
            family, local_monitor, failure = family_result(n, dependencies, inputs, timings)
        except Exception as error:
            family, local_monitor = None, {'not_started': True}
            failure = {'status': 'NOT_CERTIFIED', 'error_type': type(error).__name__,
                       'reason': str(error), 'partial_proof': {}, 'polynomial_table': {}}
        monitors[key] = local_monitor
        if failure is None:
            families[key] = family
        else:
            failures[key] = failure
    return {
        'schema': 'cst-dust-full-c-rank-symbolic-v0.1',
        'implementation': 'independent_fraction_long_division_laplace',
        'execution_status': 'PASS' if not failures else 'NOT_CERTIFIED',
        'plan_sha256': plan,
        'implementation_sha256': code_pins(),
        'families': families,
        'monitors': monitors,
        'failures': failures,
    }, timings


def intervals():
    plan = verify_seal('Planversiegelung.json')
    seal = verify_seal('Symbolversiegelung.json')
    _, inputs = source_data()
    source = read_json(ROOT / 'audit_unabhaengig/Symbolregister.json')
    if source['execution_status'] != 'PASS' or source['failures']:
        raise ContractFailure('SYMBOLIC_PHASE_NOT_CERTIFIED')
    comparison = read_json(ROOT / 'Symbolvergleich.json')
    if comparison.get('execution_status') != 'PASS' or comparison.get('differences') != 0:
        raise ContractFailure('SYMBOLIC_COMPARISON_NOT_PASS')
    cases = {}
    for name in inputs['case_order']:
        old = inputs['cases'][name]
        n = old['n']
        family = source['families'][f'N{n}']
        witness_ref = family['witness']['polynomial_ref']
        terms = family['polynomial_table'][witness_ref]
        values = evaluate_terms(terms, family['variable_order'], old['variable_intervals'])
        low, high = read_interval(values['witness_interval'])
        cases[name] = {
            'N': n,
            'source_final_state_sha256': old['source_final_state_sha256'],
            'variable_intervals_sha256': old['variable_intervals_sha256'],
            'rank_upper': family['elimination']['rank'],
            'witness_ref': witness_ref,
            'witness_interval': values['witness_interval'],
            'zero_free': high < 0 or low > 0,
            'terms': values['terms'],
        }
    return {
        'schema': 'cst-dust-full-c-rank-interval-v0.1',
        'implementation': 'independent_fraction_endpoint_intervals',
        'execution_status': 'PASS',
        'plan_sha256': plan,
        'symbol_seal_sha256': seal,
        'implementation_sha256': code_pins(),
        'case_order': inputs['case_order'],
        'cases': cases,
        'polynomial_interval_evaluations': len(cases),
        'new_boxes': 0,
        'new_roots': 0,
    }, {}


def controls():
    passed = []
    g = Guard(['x', 'y4', 'y5'])
    r = Ring(g)
    one = r.constant(1)
    x = {(1, 0, 0): Fraction(1)}
    y4 = {(0, 1, 0): Fraction(1)}
    y5 = {(0, 0, 1): Fraction(1)}
    assert r.plus(x, x, -1) == {}
    passed.append('exact_coefficient_cancellation')
    numerator = r.plus(r.times(x, x), one, -1)
    denominator = r.plus(x, one, -1)
    quotient, remainder = r.divide(numerator, denominator)
    assert quotient == r.plus(x, one) and remainder == {}
    passed.append('exact_nonconstant_lex_division')
    quotient, remainder = r.divide(y4, r.plus(x, one))
    assert quotient == {} and remainder == y4
    passed.append('nondivisible_lead_monomial_remainder')
    mixed_divisor = r.plus(x, y4)
    mixed_quotient = r.plus(x, y5, -1)
    recovered, remainder = r.divide(r.times(mixed_divisor, mixed_quotient), mixed_divisor)
    assert recovered == mixed_quotient and not remainder
    passed.append('multivariate_exact_lex_division')
    collision = r.plus(y4, y5, -1)
    assert r.restrict_equal_clock(collision) == {}
    powered = r.times(y4, r.times(y4, y5))
    assert r.restrict_equal_clock(powered) == {(0, 0, 3): Fraction(1)}
    passed.append('clock_exponent_transfer_and_collision')
    two, three, four, six = [r.constant(k) for k in (2, 3, 4, 6)]
    rectangular = [[{}, {}, two, one], [{}, x, three, two],
                   [{}, r.scale(x, 2), six, four]]
    table = PolynomialTable(r)
    eliminated, square, determinant = eliminate(r, rectangular, table)
    assert eliminated['rank'] == 2
    assert eliminated['pivot_original_rows'] == [1, 0]
    assert eliminated['pivot_columns'] == [1, 2]
    assert eliminated['stages'][1]['selected_position'] == 1
    assert determinant == r.scale(x, 2)
    assert eliminated['trailing_block_is_zero']
    passed.append('rectangular_swap_initial_skip_fixed_minor')
    skip_middle = [[x, {}, {}, one], [{}, {}, y4, one], [{}, {}, {}, y5]]
    result, _, determinant = eliminate(r, skip_middle, PolynomialTable(r))
    assert result['rank'] == 3 and result['pivot_columns'] == [0, 2, 3]
    assert determinant == r.times(x, r.times(y4, y5))
    passed.append('middle_skip_preserves_previous_divisor')
    null = [[{} for _ in range(4)] for _ in range(3)]
    result, _, determinant = eliminate(r, null, PolynomialTable(r))
    assert result['rank'] == 0 and determinant == one
    assert len(result['trailing_block_refs']) == 3
    passed.append('zero_rank_empty_minor_one_full_zero_block')
    assert r.laplace([[{}, one], [x, {}]]) == r.scale(x, -1)
    passed.append('laplace_orientation_sign')
    for interval, exponent, expected in [
        ((-2, 3), 2, (0, 9)), ((-2, 3), 3, (-8, 27)),
        ((-3, -2), 2, (4, 9)), ((2, 3), 0, (1, 1)),
    ]:
        assert power_interval(tuple(map(Fraction, interval)), exponent) == tuple(map(Fraction, expected))
    passed.append('exact_even_odd_zero_crossing_powers')
    assert multiply_interval((Fraction(-2), Fraction(3)), (Fraction(-4), Fraction(5))) == (Fraction(-12), Fraction(15))
    passed.append('four_endpoint_products')
    trace = evaluate_terms([{'coefficient': '-2', 'exponents': [2]},
                            {'coefficient': '3', 'exponents': [3]}], ['x'], {'x': ['-2', '3']})
    assert trace['witness_interval'] == ['-42', '81']
    assert trace['terms'][0]['steps'][0]['power_interval'] == ['0', '9']
    passed.append('expanded_interval_trace_and_running_sum')
    tiny = Guard(['x'], monomials=2)
    tiny_ring = Ring(tiny)
    support = {}
    limited = False
    try:
        for power in range(3):
            tiny_ring.put(support, (power,), Fraction(1))
    except ContractFailure as error:
        limited = str(error) == 'MONOMIAL_BUDGET_EXCEEDED'
    assert limited and tiny.max_support == 3
    passed.append('per_contribution_monomial_limit')
    timed = False
    try:
        Guard(['x'], seconds=-1).check({})
    except ContractFailure as error:
        timed = str(error) == 'TIME_BUDGET_EXCEEDED'
    assert timed
    passed.append('time_limit_failure_is_explicit')
    return {'schema': 'independent-full-c-controls-v0.1',
            'execution_status': 'PASS', 'passed': passed,
            'count': len(passed), 'scientific_sources_read': False,
            'scientific_symbolic_runs': 0,
            'scientific_interval_evaluations': 0}, {}


def main():
    if not __debug__:
        raise ContractFailure('OPTIMIZED_PYTHON_REFUSED_ASSERTIONS_REQUIRED')
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['controls', 'symbolic', 'intervals'])
    parser.add_argument('--output', required=True)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    output = Path(args.output)
    if args.mode != 'controls':
        fixed_name = 'Symbolregister.json' if args.mode == 'symbolic' else 'Intervallregister.json'
        fixed_output = ROOT / 'audit_unabhaengig' / fixed_name
        if output.resolve() != fixed_output:
            raise ContractFailure('SCIENTIFIC_OUTPUT_PATH_NOT_FIXED')
        if not args.check and (ROOT / 'SHA256SUMS').exists():
            raise ContractFailure('FINAL_PACKAGE_REFUSES_NEW_SCIENTIFIC_WRITE')
    if args.check and not output.is_file():
        raise ContractFailure('REPLAY_REQUIRES_EXISTING_FIRST_RECORD')
    if not args.check and output.exists():
        raise ContractFailure('REFUSE_TO_OVERWRITE_EXISTING_FIRST_RECORD')
    result, _family_times = {'controls': controls, 'symbolic': symbolic,
                             'intervals': intervals}[args.mode]()
    encoded = json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + '\n'
    if args.check:
        expected = read_json(output)
        if expected != result:
            raise ContractFailure('REPLAY_REGISTER_MISMATCH')
    else:
        output.parent.mkdir(parents=True, exist_ok=True)
        if args.mode != 'controls' and (ROOT / 'SHA256SUMS').exists():
            raise ContractFailure('FINAL_PACKAGE_REFUSES_NEW_SCIENTIFIC_WRITE')
        with output.open('x', encoding='utf-8') as stream:
            stream.write(encoded)
    stable_output = str(output.resolve().relative_to(ROOT)) if output.resolve().is_relative_to(ROOT) else output.name
    print(json.dumps({'status': result['execution_status'], 'mode': args.mode,
                      'check': args.check, 'output': stable_output,
                      'output_sha256': digest(output)}, sort_keys=True))
    return 0 if result['execution_status'] == 'PASS' else 2


if __name__ == '__main__':
    raise SystemExit(main())
