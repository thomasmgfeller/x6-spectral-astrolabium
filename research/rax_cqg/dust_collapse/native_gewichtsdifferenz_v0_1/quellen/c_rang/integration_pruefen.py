#!/usr/bin/env python3
"""Read/compare complete exact certificates and derive only the fixed logical conclusions."""
import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
CASES = [f'N{n}_{s}_{m}' for n in (25, 26) for s in ('heavy', 'light') for m in range(20, 28)]
SOURCE = ROOT / 'quellen/dichte/quellen/delta45/quellen/faktorzeugen/quellen/vorstudie'


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def compact(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(',', ':')).encode()).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def verify_seal(name):
    value = read(ROOT / name)
    assert value['file_count'] == len(value['files'])
    for relative, expected in value['files'].items():
        assert not Path(relative).is_absolute() and '..' not in Path(relative).parts
        assert sha(ROOT / relative) == expected, (name, relative)
    return sha(ROOT / name)


def all_refs(value):
    if isinstance(value, dict):
        for key, item in value.items():
            if key != 'polynomial_table':
                yield from all_refs(item)
    elif isinstance(value, list):
        for item in value:
            yield from all_refs(item)
    elif isinstance(value, str) and re.fullmatch('[0-9a-f]{64}', value):
        yield value


def validate_family(family, source, variable_names):
    """No polynomial construction: verify canonical terms and complete certificate graph."""
    names = family['variable_order']
    assert names == variable_names and names == sorted(names)
    rows, columns = source['shape']
    assert family['shape'] == source['shape'] and columns == 6
    assert family['row_labels'] == source['row_labels']
    assert family['column_labels'] == source['column_labels']
    table = family['polynomial_table']
    references = list(all_refs(family))
    assert set(references) == set(table), 'missing or unreferenced polynomial table entries'
    coefficient_cells = 0
    for key, terms in table.items():
        assert compact(terms) == key, ('polynomial hash', key)
        previous = None
        for term in terms:
            assert set(term) == {'coefficient', 'exponents'}
            exponents, coefficient = term['exponents'], term['coefficient']
            assert len(exponents) == len(names)
            assert all(isinstance(e, int) and not isinstance(e, bool) and e >= 0 for e in exponents)
            assert previous is None or previous < exponents
            assert Q(coefficient) and str(Q(coefficient)) == coefficient
            previous = exponents
            coefficient_cells += 1
    zero = compact([])
    def checked_matrix(matrix, expected_rows, expected_columns):
        assert len(matrix) == expected_rows and all(len(row) == expected_columns for row in matrix)
        assert all(reference in table for row in matrix for reference in row)
    checked_matrix(family['original_C_refs'], rows, columns)
    checked_matrix(family['restricted_C_refs'], rows, columns)
    for row in family['restricted_C_refs']:
        for reference in row:
            assert all(term['exponents'][names.index('y4')] == 0 for term in table[reference])
    elimination = family['elimination']
    assert len(elimination['stages']) == columns
    current = [row[:] for row in family['restricted_C_refs']]
    order = list(range(rows))
    rank, selected_rows, selected_columns = 0, [], []
    one = compact([{'coefficient': '1', 'exponents': [0] * len(names)}])
    divisor = one
    update_count = 0
    for column, stage in enumerate(elimination['stages']):
        assert stage['column'] == column and stage['rank_before'] == rank
        assert stage['row_order_before'] == order
        assert stage['previous_divisor_ref'] == divisor
        candidates = [current[i][column] for i in range(rank, rows)]
        assert stage['candidate_refs'] == candidates
        selected = next((i for i in range(rank, rows) if current[i][column] != zero), None)
        if selected is None:
            assert stage['action'] == 'SKIP_ZERO_COLUMN'
            assert stage['selected_position'] is None and stage['selected_original_row'] is None
            assert stage['pivot_ref'] is None and stage['updates'] == []
            assert stage['row_order_after'] == order and stage['matrix_after_refs'] == current
            continue
        assert stage['action'] == 'PIVOT' and stage['selected_position'] == selected
        original_row = order[selected]
        assert stage['selected_original_row'] == original_row
        current[rank], current[selected] = current[selected], current[rank]
        order[rank], order[selected] = order[selected], order[rank]
        assert stage['row_order_after'] == order
        pivot = current[rank][column]
        assert stage['pivot_ref'] == pivot and pivot != zero
        assert len(stage['updates']) == (rows - rank - 1) * (columns - column - 1)
        updated = [row[:] for row in current]
        index = 0
        for i in range(rank + 1, rows):
            for k in range(column + 1, columns):
                cell = stage['updates'][index]
                index += 1
                assert cell['row_position'] == i and cell['column'] == k
                assert cell['source_ik_ref'] == current[i][k]
                assert cell['source_ij_ref'] == current[i][column]
                assert cell['source_rk_ref'] == current[rank][k]
                assert cell['numerator_ref'] == cell['divisor_times_quotient_ref']
                assert cell['remainder_ref'] == zero
                updated[i][k] = cell['quotient_ref']
            updated[i][column] = zero
        assert stage['matrix_after_refs'] == updated
        current = updated
        update_count += index
        selected_rows.append(original_row)
        selected_columns.append(column)
        divisor = pivot
        rank += 1
    assert elimination['rank'] == rank
    assert elimination['pivot_original_rows'] == selected_rows
    assert elimination['pivot_columns'] == selected_columns
    assert elimination['final_row_order'] == order
    assert elimination['final_matrix_refs'] == current
    assert elimination['trailing_block_refs'] == current[rank:]
    assert elimination['trailing_block_is_zero'] is True
    assert all(ref == zero for row in current[rank:] for ref in row)
    witness = family['witness']
    assert witness['row_indices'] == selected_rows and witness['column_indices'] == selected_columns
    assert witness['row_labels'] == [source['row_labels'][i] for i in selected_rows]
    assert witness['column_labels'] == [source['column_labels'][j] for j in selected_columns]
    assert witness['matrix_refs'] == [[family['restricted_C_refs'][i][j] for j in selected_columns]
                                      for i in selected_rows]
    assert witness['nonzero'] is True and witness['polynomial_ref'] != zero
    if rank == 0:
        assert witness['polynomial_ref'] == one
    return {'rank_over_fraction_field': rank, 'global_rank_upper_bound': rank,
            'original_generic_rank_inherited': 6,
            'pivot_original_rows': selected_rows, 'pivot_columns': selected_columns,
            'witness_row_labels': witness['row_labels'], 'witness_column_labels': witness['column_labels'],
            'witness_monomials': len(table[witness['polynomial_ref']]),
            'original_C_cells': rows * columns, 'restricted_C_cells': rows * columns,
            'elimination_update_identities': update_count,
            'unique_stored_polynomials': len(table),
            'unique_stored_polynomial_coefficient_cells': coefficient_cells,
            'polynomial_reference_occurrences': len(references),
            'full_trailing_zero_cells': (rows - rank) * columns}


def symbolic():
    plan = verify_seal('Planversiegelung.json')
    first = verify_seal('Symbol_Erstversiegelung.json')
    main = read(ROOT / 'Symbolregister.json')
    other = read(ROOT / 'audit_unabhaengig/Symbolregister.json')
    assert main['execution_status'] == other['execution_status'] == 'PASS'
    assert main['plan_sha256'] == other['plan_sha256'] == plan
    assert not main['failures'] and not other['failures']
    assert set(main['families']) == set(other['families']) == {'N25', 'N26'}
    assert main['families'] == other['families'], 'complete symbolic payloads differ'
    source = read(SOURCE / 'Abhaengigkeitsregister.json')
    inputs = read(SOURCE / 'Eingabenregister.json')
    summaries = {}
    for family in ('N25', 'N26'):
        summaries[family] = validate_family(main['families'][family], source['families'][family]['C'],
            sorted(inputs['family_variable_maps'][family]['active_variable_to_source_slot']))
        assert validate_family(other['families'][family], source['families'][family]['C'],
            sorted(inputs['family_variable_maps'][family]['active_variable_to_source_slot'])) == summaries[family]
    return {'schema': 'native_c_rank_symbolic_full_comparison_v0_1', 'execution_status': 'PASS',
            'plan_sha256': plan, 'symbol_first_seal_sha256': first, 'differences': 0,
            'families': summaries, 'entire_family_payloads_equal': True,
            'complete_polynomial_tables_validated': True,
            'compared_original_C_cells': sum(x['original_C_cells'] for x in summaries.values()),
            'compared_restricted_C_cells': sum(x['restricted_C_cells'] for x in summaries.values()),
            'compared_elimination_identities': sum(x['elimination_update_identities'] for x in summaries.values()),
            'compared_unique_polynomial_coefficient_cells': sum(x['unique_stored_polynomial_coefficient_cells'] for x in summaries.values()),
            'new_polynomial_constructions': 0, 'new_interval_evaluations': 0}


def interval_occurrences(value):
    count = 0
    if isinstance(value, dict):
        count += sum(interval_occurrences(v) for v in value.values())
    elif isinstance(value, list):
        if len(value) == 2 and all(isinstance(x, str) for x in value):
            try:
                lower, upper = map(Q, value)
            except (ValueError, ZeroDivisionError):
                pass
            else:
                assert lower <= upper and [str(lower), str(upper)] == value
                return 1
        count += sum(interval_occurrences(v) for v in value)
    return count


def conclusion(upper, enclosure):
    lower, high = map(Q, enclosure)
    assert lower <= high and isinstance(upper, int) and 0 <= upper <= 6
    if upper == 0:
        assert enclosure == ['1', '1']
        return 'EXACT_RANK_CERTIFIED', 0
    if high < 0 or lower > 0:
        return 'EXACT_RANK_CERTIFIED', upper
    return 'UPPER_BOUND_ONLY_EXACT_RANK_OPEN', None


def integrate():
    plan = verify_seal('Planversiegelung.json')
    symbol_seal = verify_seal('Symbolversiegelung.json')
    interval_seal = verify_seal('Intervall_Erstversiegelung.json')
    main = read(ROOT / 'Intervallregister.json')
    other = read(ROOT / 'audit_unabhaengig/Intervallregister.json')
    assert main['execution_status'] == other['execution_status'] == 'PASS'
    assert main['plan_sha256'] == other['plan_sha256'] == plan
    assert main['symbol_seal_sha256'] == other['symbol_seal_sha256'] == symbol_seal
    assert main['case_order'] == other['case_order'] == CASES
    assert main['cases'] == other['cases'], 'full interval payloads differ'
    symbol = read(ROOT / 'Symbolregister.json')
    inputs = read(SOURCE / 'Eingabenregister.json')
    inherited = read(ROOT / 'quellen/dichte/Integrationsregister.json')
    source_audit = read(ROOT / 'audit_quellen/Quellenaudit.json')
    assert source_audit['execution_status'] == 'PASS' and not source_audit['blockers']
    assert source_audit['all_copied_source_files'] == 428
    assert source_audit['inherited_existence_cases'] == 32
    assert source_audit['inherited_M_regular_cases'] == 32
    assert source_audit['inherited_y4_equals_y5_cases'] == 32
    output = {}
    intervals = terms = powers = 0
    for name in CASES:
        record, old, original = main['cases'][name], inherited['cases'][name], inputs['cases'][name]
        family = symbol['families'][f'N{original["n"]}']
        witness_ref = family['witness']['polynomial_ref']
        witness_terms = family['polynomial_table'][witness_ref]
        assert record['source_final_state_sha256'] == old['source_final_state_sha256'] == original['source_final_state_sha256']
        assert compact(original['final_state']) == record['source_final_state_sha256']
        assert record['variable_intervals_sha256'] == compact(original['variable_intervals'])
        assert record['witness_ref'] == witness_ref and record['rank_upper'] == family['elimination']['rank']
        assert len(record['terms']) == len(witness_terms)
        for trace, polynomial in zip(record['terms'], witness_terms):
            assert trace['coefficient'] == polynomial['coefficient'] and trace['exponents'] == polynomial['exponents']
            expected_steps = [(variable, exponent) for variable, exponent in
                              zip(family['variable_order'], polynomial['exponents']) if exponent]
            assert [(step['variable'], step['exponent']) for step in trace['steps']] == expected_steps
            for step in trace['steps']:
                assert step['input_interval'] == original['variable_intervals'][step['variable']]
            assert trace['coefficient_interval'] == [trace['coefficient']] * 2
            if trace['steps']:
                assert trace['term_interval'] == trace['steps'][-1]['product_interval']
            else:
                assert trace['term_interval'] == trace['coefficient_interval']
        assert record['witness_interval'] == (record['terms'][-1]['running_sum'] if record['terms'] else ['0', '0'])
        intervals += interval_occurrences(record)
        terms += len(record['terms'])
        powers += sum(len(t['steps']) for t in record['terms'])
        assert old['inherited_existence_status'] == 'PASS'
        assert old['inherited_M_regularity_status'] == 'REGULAR_BY_EXACT_SCHUR_FACTORIZATION'
        assert old['delta_conclusion'] == 'DELTA_ZERO_ON_STATIONARY_SET'
        status, exact = conclusion(record['rank_upper'], record['witness_interval'])
        expected_zero_free = Q(record['witness_interval'][1]) < 0 or Q(record['witness_interval'][0]) > 0
        assert record['zero_free'] == expected_zero_free
        output[name] = {'source_final_state_sha256': record['source_final_state_sha256'],
                        'variable_intervals_sha256': record['variable_intervals_sha256'],
                        'inherited_existence_status': old['inherited_existence_status'],
                        'inherited_M_regularity_status': old['inherited_M_regularity_status'],
                        'inherited_stationary_equality': old['delta_conclusion'],
                        'global_restricted_rank_upper_bound': record['rank_upper'],
                        'rank_status': status, 'certified_exact_C_rank': exact,
                        'D_q_u_rank_under_inherited_M_regularity': exact,
                        'D_q_u_rank_upper_under_inherited_M_regularity': record['rank_upper'],
                        'infinitesimal_q_kernel_dimension_if_exact': 6 - exact if exact is not None else None,
                        'witness_interval': record['witness_interval'], 'witness_zero_free': record['zero_free'],
                        'old_fixed_6x6_minor_on_stationary_set': 'ZERO_INHERITED',
                        'equal_weights_assumed_or_tested': False}
    return {'schema': 'native_c_rank_integrated_stationary_conclusions_v0_1',
            'execution_status': 'PASS', 'plan_sha256': plan, 'symbol_seal_sha256': symbol_seal,
            'interval_first_seal_sha256': interval_seal, 'differences': 0,
            'source_commit': '93806d1969d8bcfeff94dd0a6914e65a9011805e', 'source_pr': 472,
            'case_order': CASES, 'cases': output,
            'summary': dict(Counter(x['rank_status'] for x in output.values())),
            'restricted_fraction_field_ranks': {k: v['elimination']['rank'] for k, v in symbol['families'].items()},
            'compared_witness_interval_evaluations': len(CASES),
            'compared_term_records': terms, 'compared_power_steps': powers,
            'compared_interval_field_occurrences': intervals, 'compared_endpoint_occurrences': 2 * intervals,
            'new_polynomial_constructions_by_integrator': 0, 'new_interval_evaluations_by_integrator': 0,
            'P3': 'HOLD', 'pilot_radii': 'NOT_RUN', 'P3_checkpoints': 'NOT_RUN',
            'physical_boundary_impulse': 'NOT_DERIVED', 'physical_material_transfer': 'NOT_DERIVED',
            'retarded_dynamics': 'NOT_DERIVED', 'common_physical_initial_preparation': 'NOT_PROVED',
            'common_image_overlap': 'NOT_PROVED', 'physical_or_gauge_reduced_degree_count': 'NOT_DERIVED'}


def controls():
    assert conclusion(5, ['-3', '-1']) == ('EXACT_RANK_CERTIFIED', 5)
    assert conclusion(5, ['1/7', '2']) == ('EXACT_RANK_CERTIFIED', 5)
    assert conclusion(5, ['-1', '1']) == ('UPPER_BOUND_ONLY_EXACT_RANK_OPEN', None)
    assert conclusion(5, ['0', '0']) == ('UPPER_BOUND_ONLY_EXACT_RANK_OPEN', None)
    assert conclusion(0, ['1', '1']) == ('EXACT_RANK_CERTIFIED', 0)
    assert interval_occurrences({'a': ['-2', '3'], 'b': [{'x': ['0', '1']}], 'e': [0, 1]}) == 2
    return {'schema': 'native_c_rank_logical_synthetic_controls_v0_1', 'execution_status': 'PASS',
            'checks_passed': 6, 'scientific_sources_read': False, 'scientific_runs': 0}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['controls', 'symbolic', 'intervals'])
    parser.add_argument('--output', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    assert __debug__
    if args.output:
        target = ROOT / args.output
        assert target.is_file() if args.check else not target.exists()
    result = {'controls': controls, 'symbolic': symbolic, 'intervals': integrate}[args.mode]()
    data = encode(result)
    if args.output:
        if args.check:
            assert target.read_bytes() == data, 'integration record changed'
        else:
            assert not (ROOT / 'SHA256SUMS').exists(), 'final package is immutable'
            with target.open('xb') as handle:
                handle.write(data)
    print(json.dumps({'mode': args.mode, 'execution_status': result['execution_status'],
                      'register_sha256': hashlib.sha256(data).hexdigest(),
                      'write_performed': bool(args.output and not args.check)}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
