#!/usr/bin/env python3
"""Fixed original-C rank experiment under y4=y5; exact primary implementation."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import signal
import sys
import time

from polynome_haupt import (Budget, NotCertified, Registry, add, compact_hash,
    constant, determinant_leibniz, divide, eliminate, evaluate_witness,
    interval_power, interval_product, multiply, restrict, serial, source_poly)

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'quellen/dichte'
OLD = SRC / 'quellen/delta45/quellen/faktorzeugen/quellen/vorstudie'
CASES = [f'N{n}_{side}_{power}' for n in (25, 26)
         for side in ('heavy', 'light') for power in range(20, 28)]
CONTRACT_SHA = '3b8ce518a3d0f78b3ec4d8544afbef62e14ffbf11eee77e77d0dd21d21c8a98c'
MANIFEST_SHA = '7f931db32234c549dff7b817d67dc620721e6719e839747b04d62998e456e1a3'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def seal(name):
    record = read(ROOT / name)
    assert record['file_count'] == len(record['files'])
    if name == 'Planversiegelung.json':
        actual_sources = {p.relative_to(ROOT).as_posix() for p in (ROOT / 'quellen').rglob('*') if p.is_file()}
        assert len(actual_sources) == 428
        assert actual_sources == {p for p in record['files'] if p.startswith('quellen/')}
        actual_codes = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*.py') if p.is_file()}
        assert actual_codes == {p for p in record['files'] if p.endswith('.py')}
    elif name == 'Symbolversiegelung.json':
        assert {'Symbolregister.json', 'Symbolvergleich.json'}.issubset(record['files'])
    for relative, expected in record['files'].items():
        path = Path(relative)
        assert not path.is_absolute() and '..' not in path.parts
        assert sha(ROOT / path) == expected, ('seal mismatch', name, relative)
    return sha(ROOT / name)


def sources():
    assert sha(SRC / 'Anschlussvertrag.md') == CONTRACT_SHA
    assert sha(SRC / 'SHA256SUMS') == MANIFEST_SHA
    original = read(OLD / 'Abhaengigkeitsregister.json')
    inputs = read(OLD / 'Eingabenregister.json')
    inherited = read(SRC / 'Integrationsregister.json')
    assert inputs['case_order'] == inherited['case_order'] == CASES
    for case in CASES:
        item, prior = inputs['cases'][case], inherited['cases'][case]
        assert compact_hash(item['final_state']) == item['final_state_sha256']
        assert item['final_state_sha256'] == item['source_final_state_sha256']
        assert item['source_final_state_sha256'] == prior['source_final_state_sha256']
        assert compact_hash(item['variable_intervals']) == item['variable_intervals_sha256']
        assert prior['inherited_existence_status'] == 'PASS'
        assert prior['inherited_M_regularity_status'] == 'REGULAR_BY_EXACT_SCHUR_FACTORIZATION'
        assert prior['delta_conclusion'] == 'DELTA_ZERO_ON_STATIONARY_SET'
    return original, inputs, inherited


def timeout_handler(*_):
    raise NotCertified('TIME_LIMIT')


def construct():
    plan = seal('Planversiegelung.json')
    original, inputs, _ = sources()
    families, monitors, failures = {}, {}, {}
    for n in (25, 26):
        name = f'N{n}'
        budget, registry, partial = Budget(), Registry(), {}
        signal.signal(signal.SIGALRM, timeout_handler)
        signal.setitimer(signal.ITIMER_REAL, 240)
        try:
            names = sorted(inputs['family_variable_maps'][name]['active_variable_to_source_slot'])
            assert len(names) == {25: 46, 26: 48}[n]
            assert all(not variable.startswith('pbar') for variable in names)
            source = original['families'][name]['C']
            assert source['shape'] == [{25: 32, 26: 34}[n], 6]
            assert source['column_labels'] == ['w7', 'w8', 'w9', 'w10', 'tau', 'W']
            matrix = [[source_poly(cell, names, budget) for cell in row]
                      for row in source['entries']]
            assert len(matrix) == source['shape'][0] and all(len(row) == 6 for row in matrix)
            original_refs = registry.matrix(matrix)
            partial['original_C_refs'] = original_refs
            restricted = [[restrict(cell, names, budget) for cell in row] for row in matrix]
            assert all(exponent[names.index('y4')] == 0
                       for row in restricted for cell in row for exponent in cell)
            restricted_refs = registry.matrix(restricted)
            partial['restricted_C_refs'] = restricted_refs
            result = eliminate(restricted, names, budget, registry, partial)
            row_indices = result['pivot_original_rows']
            column_indices = result['pivot_columns']
            minor = [[restricted[i][j] for j in column_indices] for i in row_indices]
            witness = determinant_leibniz(minor, len(names), budget)
            witness_record = {'row_indices': row_indices, 'column_indices': column_indices,
                              'row_labels': [source['row_labels'][i] for i in row_indices],
                              'column_labels': [source['column_labels'][j] for j in column_indices],
                              'matrix_refs': registry.matrix(minor),
                              'polynomial_ref': registry.ref(witness), 'nonzero': bool(witness)}
            if not witness:
                raise NotCertified('ZERO_FIXED_PIVOT_WITNESS')
            family = {'N': n, 'variable_order': names, 'shape': source['shape'],
                      'row_labels': source['row_labels'], 'column_labels': source['column_labels'],
                      'original_C_refs': original_refs, 'restricted_C_refs': restricted_refs,
                      'elimination': result, 'witness': witness_record,
                      'polynomial_table': registry.table}
            budget.observe({})
            families[name] = family
        except (NotCertified, AssertionError, ArithmeticError, ValueError) as error:
            failures[name] = {'exception_type': type(error).__name__, 'reason': str(error),
                              'partial_trace': partial, 'polynomial_table': registry.table}
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
            monitors[name] = budget.report()
    return {'schema': 'native_c_rank_primary_symbolic_v0_1', 'implementation': 'primary_leibniz',
            'execution_status': 'PASS' if not failures else 'NOT_CERTIFIED',
            'plan_sha256': plan, 'implementation_sha256': sha(__file__),
            'arithmetic_sha256': sha(ROOT / 'polynome_haupt.py'),
            'families': families, 'monitors': monitors, 'failures': failures}


def intervals():
    plan = seal('Planversiegelung.json')
    symbol_seal = seal('Symbolversiegelung.json')
    original, inputs, inherited = sources()
    symbolic = read(ROOT / 'Symbolregister.json')
    assert symbolic['execution_status'] == 'PASS' and not symbolic['failures']
    assert set(symbolic['families']) == {'N25', 'N26'}
    comparison = read(ROOT / 'Symbolvergleich.json')
    assert comparison['execution_status'] == 'PASS' and comparison['differences'] == 0
    records = {}
    for case in CASES:
        source = inputs['cases'][case]
        n = source['n']
        family = symbolic['families'][f'N{n}']
        reference = family['witness']['polynomial_ref']
        terms = family['polynomial_table'][reference]
        record = {'N': n, 'source_final_state_sha256': source['source_final_state_sha256'],
                  'variable_intervals_sha256': source['variable_intervals_sha256'],
                  'rank_upper': family['elimination']['rank'], 'witness_ref': reference}
        record.update(evaluate_witness(terms, family['variable_order'], source['variable_intervals']))
        records[case] = record
    return {'schema': 'native_c_rank_primary_intervals_v0_1', 'implementation': 'primary_rational_interval',
            'execution_status': 'PASS', 'plan_sha256': plan, 'symbol_seal_sha256': symbol_seal,
            'implementation_sha256': sha(__file__), 'arithmetic_sha256': sha(ROOT / 'polynome_haupt.py'),
            'case_order': CASES, 'cases': records, 'polynomial_interval_evaluations': len(records),
            'new_boxes': 0, 'new_roots': 0, 'additional_witnesses': 0,
            'other_polynomial_interval_evaluations': 0}


def controls():
    b = Budget()
    x = {(1,): Q(1)}
    one = constant(1, 1, b)
    zero = {}
    cases = {}
    squared = multiply(x, x, b)
    quotient, remainder = divide(add(squared, one, b, sign=Q(-1)), add(x, one, b, sign=Q(-1)), b)
    assert quotient == add(x, one, b) and not remainder
    cases['exact_multivariate_division'] = True
    quotient, remainder = divide(add(squared, one, b), add(x, one, b), b)
    assert quotient == add(x, one, b, sign=Q(-1)) and remainder == constant(2, 1, b)
    cases['nonzero_remainder_detected'] = True
    restricted = restrict({(0, 2, 0): Q(1), (0, 1, 1): Q(-1)}, ['x', 'y4', 'y5'], b)
    assert not restricted
    cases['substitution_combines_and_cancels'] = True
    fixtures = [
        ('row_swap', [[zero, one], [x, zero], [zero, zero]], 2, [1, 0], [0, 1]),
        ('skip_middle', [[x, zero, one], [zero, zero, x]], 2, [0, 1], [0, 2]),
        ('skip_first', [[zero, x], [zero, zero]], 1, [0], [1]),
        ('later_row_swap', [[one, zero, zero], [zero, zero, x], [zero, x, zero]], 3, [0, 2, 1], [0, 1, 2]),
        ('dependent_rows', [[x, one], [add(x, x, b), constant(2, 1, b)]], 1, [0], [0]),
        ('all_zero', [[zero, zero], [zero, zero]], 0, [], []),
    ]
    for label, matrix, rank, rows, columns in fixtures:
        registry = Registry()
        result = eliminate(matrix, ['x'], b, registry)
        assert result['rank'] == rank and result['pivot_original_rows'] == rows
        assert result['pivot_columns'] == columns and result['trailing_block_is_zero']
        minor = [[matrix[i][j] for j in columns] for i in rows]
        assert determinant_leibniz(minor, 1, b)
        cases[label] = True
    assert determinant_leibniz([], 1, b) == one
    cases['empty_minor_is_one'] = True
    assert interval_power((Q(-2), Q(3)), 2) == (Q(0), Q(9))
    assert interval_power((Q(-2), Q(3)), 3) == (Q(-8), Q(27))
    assert interval_product((Q(-3), Q(-1)), (Q(-2), Q(4))) == (Q(-12), Q(6))
    cases['signed_interval_arithmetic'] = True
    witness = evaluate_witness(serial({(2,): Q(-1), (0,): Q(2)}), ['x'], {'x': ['-2', '3']})
    assert witness['witness_interval'] == ['-7', '2'] and not witness['zero_free']
    cases['expanded_sum_retains_zero_inclusion'] = True
    small = Budget(limit_monomials=1)
    try:
        add(x, one, small)
    except NotCertified as error:
        assert str(error) == 'MONOMIAL_LIMIT'
    else:
        raise AssertionError('monomial guard did not fire')
    cases['monomial_guard'] = True
    short = Budget(limit_seconds=0)
    try:
        short.observe({})
    except NotCertified as error:
        assert str(error) == 'TIME_LIMIT'
    else:
        raise AssertionError('time guard did not fire')
    cases['time_guard'] = True
    return {'schema': 'native_c_rank_primary_synthetic_controls_v0_1', 'execution_status': 'PASS',
            'scientific_sources_read': False, 'scientific_runs': 0,
            'implementation_sha256': sha(__file__), 'arithmetic_sha256': sha(ROOT / 'polynome_haupt.py'),
            'checks': cases, 'checks_passed': len(cases)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['controls', 'symbolic', 'intervals'])
    parser.add_argument('--output', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    assert __debug__, 'python -O unsupported'
    if args.mode in ('symbolic', 'intervals'):
        required = ROOT / ('Symbolregister.json' if args.mode == 'symbolic' else 'Intervallregister.json')
        assert args.output is not None, 'scientific runs require their fixed output path'
        assert (ROOT / args.output).resolve() == required.resolve(), 'unexpected scientific output path'
        if args.check:
            assert required.is_file(), 'read-only replay requires the existing first register'
        else:
            assert not required.exists(), 'refuse a second scientific first run'
            assert not (ROOT / 'SHA256SUMS').exists(), 'final package is immutable'
    elif args.output is not None:
        target = ROOT / args.output
        assert target.is_file() if args.check else not target.exists()
    started = time.monotonic()
    result = {'controls': controls, 'symbolic': construct, 'intervals': intervals}[args.mode]()
    data = encode(result)
    if args.output:
        target = ROOT / args.output
        if args.check:
            assert target.read_bytes() == data, ('record mismatch', str(target))
        else:
            assert not target.exists(), ('refuse overwrite', str(target))
            assert not (ROOT / 'SHA256SUMS').exists(), 'final package is immutable'
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('xb') as handle:
                handle.write(data)
    elif args.check:
        raise ValueError('--check requires --output')
    summary = {'mode': args.mode, 'execution_status': result['execution_status'],
               'register_sha256': hashlib.sha256(data).hexdigest(),
               'write_performed': bool(args.output and not args.check)}
    if args.mode == 'symbolic':
        summary['ranks'] = {k: v['elimination']['rank'] for k, v in result['families'].items()}
    if args.mode == 'intervals':
        summary['zero_free_witnesses'] = sum(v['zero_free'] for v in result['cases'].values())
    print(json.dumps(summary, ensure_ascii=False, sort_keys=True), flush=True)
    if result['execution_status'] != 'PASS':
        raise SystemExit(2)


if __name__ == '__main__':
    main()
