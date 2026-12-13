#!/usr/bin/env python3
"""Audit completed records and observed first processes without new science.

No new polynomial construction, restriction, differentiation, interval
evaluation, rank computation, root search, or scientific engine import occurs.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
CASES = [f'N{n}_{side}_{m}' for n in (25, 26) for side in ('heavy', 'light') for m in range(20, 28)]
PROCESSES = [
    ('Haupt_Symbol_Prozess.json', 'hauptrechnung.py', 'symbolic', 'Symbolregister.json'),
    ('Unabhaengig_Symbol_Prozess.json', 'audit_unabhaengig/unabhaengig_pruefen.py', 'symbolic', 'audit_unabhaengig/Symbolregister.json'),
    ('Symbolvergleich_Prozess.json', 'integration_pruefen.py', 'symbolic', 'Symbolvergleich.json'),
    ('Haupt_Intervall_Prozess.json', 'hauptrechnung.py', 'intervals', 'Intervallregister.json'),
    ('Unabhaengig_Intervall_Prozess.json', 'audit_unabhaengig/unabhaengig_pruefen.py', 'intervals', 'audit_unabhaengig/Intervallregister.json'),
    ('Integration_Prozess.json', 'integration_pruefen.py', 'intervals', 'Integrationsregister.json'),
]


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def read(name):
    return json.loads((ROOT / name).read_bytes())


def sha(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(data):
    return (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def pair(bounds):
    require(type(bounds) is list and len(bounds) == 2 and all(type(v) is str for v in bounds), 'Stored interval schema')
    a, b = map(Fraction, bounds)
    require(a <= b and list(map(str, (a, b))) == bounds, 'Stored rational interval canonicality')
    return a, b


def clock(value):
    timestamp = datetime.fromisoformat(value)
    require(timestamp.tzinfo is not None, 'Timestamp lacks timezone')
    return timestamp


def stationary_rule(B_zero, E_zero, B, E):
    b0, b1 = pair(B)
    e0, e1 = pair(E)
    b_exact_zero, e_exact_zero = b0 == b1 == 0, e0 == e1 == 0
    b_zero_free, e_zero_free = b0 > 0 or b1 < 0, e0 > 0 or e1 < 0
    if (B_zero and not b_exact_zero) or (E_zero and not e_exact_zero):
        return 'NOT_CERTIFIED'
    if (B_zero or b_exact_zero) and e_zero_free:
        return 'NOT_CERTIFIED'
    if (E_zero or e_exact_zero) and b_zero_free:
        return 'WEIGHTS_EQUAL_ON_STATIONARY_SET'
    if e_zero_free:
        return 'WEIGHT_DIFFERENCE_NONZERO_ON_STATIONARY_SET'
    return 'UNDECIDED'


def run():
    seals = {}
    for name in ('Planversiegelung.json', 'Symbol_Erstversiegelung.json',
                 'Symbolversiegelung.json', 'Intervall_Erstversiegelung.json'):
        value = read(name)
        require(value['file_count'] == len(value['files']), 'Seal file count: ' + name)
        for member, expected in value['files'].items():
            require(not Path(member).is_absolute() and '..' not in Path(member).parts, 'Unsafe seal member')
            require(sha(member) == expected, 'Sealed bytes: ' + name + '/' + member)
        seals[name] = value
    plan_hash = sha('Planversiegelung.json')
    source_audit = read('audit_quellen/Quellenaudit.json')
    require(source_audit['execution_status'] == 'PASS' and source_audit['source_files'] == 493
            and source_audit['all_copied_source_files'] == 498, 'Completed inherited source audit')
    sources = {p.relative_to(ROOT / 'quellen').as_posix() for p in (ROOT / 'quellen').rglob('*') if p.is_file()}
    require(sources == set(source_audit['all_copied_source_files_sha256']) and len(sources) == 498,
            'Exactly all 498 source members')
    for name, expected in source_audit['all_copied_source_files_sha256'].items():
        require(sha('quellen/' + name) == expected, 'Inherited source preservation: ' + name)
    require({p for p in seals['Planversiegelung.json']['files'] if p.startswith('quellen/')}
            == {'quellen/' + p for p in sources}, 'All sources sealed before science')

    primary = read('Symbolregister.json')
    independent = read('audit_unabhaengig/Symbolregister.json')
    primary_i = read('Intervallregister.json')
    independent_i = read('audit_unabhaengig/Intervallregister.json')
    compared = read('Symbolvergleich.json')
    integrated = read('Integrationsregister.json')
    for name, item in [('primary symbol', primary), ('independent symbol', independent),
                       ('primary intervals', primary_i), ('independent intervals', independent_i),
                       ('symbol comparison', compared), ('integration', integrated)]:
        require(item['execution_status'] == 'PASS' and item['plan_sha256'] == plan_hash, 'Completed result and plan: ' + name)
    require(primary['families'] == independent['families'] and set(primary['families']) == {'N25', 'N26'},
            'Complete main/independent family equality')
    require(primary['failures'] == independent['failures'] == {}
            and primary['symbolic_constructions'] == independent['symbolic_constructions'] == 2, 'Two successful fixed family attempts')
    require(primary_i['cases'] == independent_i['cases'] and primary_i['case_order'] == independent_i['case_order'] == CASES,
            'Complete main/independent case payload equality')
    require(set(primary_i['cases']) == set(integrated['cases']) == set(CASES)
            and integrated['case_order'] == CASES, 'Exactly 32 integrated cases')
    require(compared['differences'] == integrated['differences'] == 0
            and compared['entire_family_payloads_equal'] is True and integrated['entire_interval_case_payloads_equal'] is True,
            'Complete zero-difference comparison records')
    require(primary_i['polynomial_interval_evaluations'] == independent_i['polynomial_interval_evaluations']
            == integrated['compared_polynomial_interval_evaluations'] == 64, '64 B/E evaluations per implementation')
    for name, payload in [('hauptrechnung.py', primary), ('hauptrechnung.py', primary_i),
                          ('audit_unabhaengig/unabhaengig_pruefen.py', independent),
                          ('audit_unabhaengig/unabhaengig_pruefen.py', independent_i)]:
        require(payload['implementation_sha256'] == sha(name), 'Scientific output code identity')
    require(primary_i['symbol_seal_sha256'] == independent_i['symbol_seal_sha256']
            == integrated['symbol_seal_sha256'] == sha('Symbolversiegelung.json'), 'Symbol seal bindings')
    require(integrated['interval_first_seal_sha256'] == sha('Intervall_Erstversiegelung.json'), 'Interval seal binding')
    require(compared['first_symbol_seal_sha256'] == sha('Symbol_Erstversiegelung.json'), 'First symbol seal binding')
    for item in (primary_i, independent_i):
        require(item['new_boxes'] == item['new_roots'] == item['new_witnesses'] == 0, 'No added cases or witnesses')
    families = {}
    coefficient_count = 0
    for key in ('N25', 'N26'):
        family = primary['families'][key]
        require(set(family['polynomials']) == {'F4', 'F5', 'H', 'T', 'delta_w', 'B', 'E', 'K'}, 'Fixed polynomial inventory')
        require(all(v is True for v in family['identities'].values()), 'Stored coefficient identity decisions')
        require(family['variable_order'] == source_audit['families'][key]['variable_order'], 'Original variable order retained')
        for implementation in (primary, independent):
            monitor = implementation['monitors'][key]
            require(monitor['limit_monomials'] == 200000 and monitor['limit_seconds'] == 240
                    and monitor['maximum_explicit_dictionary_monomials'] <= 200000
                    and monitor['per_order_wall_limit_pass'] is True, 'Stored family budget gate')
        count = sum(len(terms) for terms in family['polynomials'].values())
        coefficient_count += count
        families[key] = {'stored_polynomial_terms': {k: len(v) for k, v in family['polynomials'].items()},
                         'fixed_comparisons': family['fixed_comparisons'], 'identity_checks': len(family['identities']),
                         'coefficient_cells': count, 'variable_count': len(family['variable_order'])}
    require(coefficient_count == compared['compared_polynomial_coefficient_cells'], 'Symbol comparison coefficient count')

    cases = {}
    terms_count = steps_count = 0
    for name in CASES:
        stored = primary_i['cases'][name]
        final = integrated['cases'][name]
        ancestor = source_audit['cases'][name]
        key = name.split('_')[0]
        family = primary['families'][key]
        require(stored['source_final_state_sha256'] == final['source_final_state_sha256'] == ancestor['source_final_state_sha256']
                and stored['variable_intervals_sha256'] == final['variable_intervals_sha256'] == ancestor['variable_intervals_sha256'],
                'New result uses exactly the old state/box hash')
        require(set(stored['polynomials']) == {'B', 'E'}, 'Only prescribed B/E evaluations')
        for label in ('B', 'E'):
            evaluation = stored['polynomials'][label]
            require(len(evaluation['term_records']) == len(family['polynomials'][label]), 'Full expanded term records')
            require(evaluation['interval'] == final[label + '_interval'], 'Integrated interval equals complete record')
            if family['polynomials'][label] == []:
                require(evaluation == {'interval': ['0', '0'], 'term_records': []}, 'Empty polynomial evaluated once as [0,0]')
            terms_count += len(evaluation['term_records'])
            steps_count += sum(len(term['power_steps']) for term in evaluation['term_records'])
        B_zero = family['polynomials']['B'] == []
        E_zero = family['polynomials']['E'] == []
        require(final['B_identically_zero'] == B_zero and final['E_identically_zero'] == E_zero, 'Stored exact-zero classification')
        decision = stationary_rule(B_zero, E_zero, final['B_interval'], final['E_interval'])
        require(decision == final['weight_conclusion'] and decision != 'NOT_CERTIFIED', 'Independent recorded-premise classification')
        require(final['inherited_existence_status'] == ancestor['existence_status'] == 'PASS'
                and final['inherited_M_regularity_status'] == ancestor['M_regularity_status']
                and final['inherited_y4_equals_y5'] is True, 'Unchanged stationary proof premises')
        require(final['rank_status'] == 'OPEN' and final['C_rank'] is None
                and final['new_C_rank_computation'] is False, 'No new C-rank claim')
        cases[name] = {'source_final_state_sha256': final['source_final_state_sha256'],
                       'variable_intervals_sha256': final['variable_intervals_sha256'],
                       'weight_conclusion': decision, 'rank_status': 'OPEN',
                       'B_interval': final['B_interval'], 'E_interval': final['E_interval']}
    require(terms_count == primary_i['term_interval_evaluations'] == independent_i['term_interval_evaluations']
            == integrated['compared_term_records'] and steps_count == integrated['compared_power_steps'],
            'Complete stored term and power-step counts')
    outcomes = Counter(c['weight_conclusion'] for c in cases.values())
    expected_summary = {'total_cases': 32, 'weights_equal_stationary': outcomes['WEIGHTS_EQUAL_ON_STATIONARY_SET'],
                        'weight_difference_nonzero_stationary': outcomes['WEIGHT_DIFFERENCE_NONZERO_ON_STATIONARY_SET'],
                        'undecided': outcomes['UNDECIDED'], 'not_certified': 0,
                        'stationary_C_ranks_open': 32, 'new_rank_computations': 0}
    require(integrated['summary'] == expected_summary, 'Integrated summary matches every case')

    observed = {}
    expected_snapshot_names = set(seals['Planversiegelung.json']['files']) | {'Planversiegelung.json'}
    observer_hash = sha('lauf_protokoll.py')
    for filename, calculator, phase, output in PROCESSES:
        record = read(filename)
        marker_name = str(Path(filename).with_name(Path(filename).stem + '_Start.json'))
        marker = read(marker_name)
        require(record['execution_status'] == 'PASS' and record['exit_code'] == 0 and record['timed_out'] is False
                and record['stderr'] == '', 'Observed first process completion: ' + filename)
        require(record['command'][1:] == ['-B', calculator, phase, '--output', output]
                and marker['command'] == record['command'], 'Observed exact first command: ' + filename)
        require(record['start_marker_sha256'] == sha(marker_name) and record['start_utc'] == marker['start_utc']
                and record['plan_sha256'] == marker['plan_sha256'] == plan_hash
                and record['observer_sha256'] == marker['observer_sha256'] == observer_hash, 'Observed marker/plan/observer identity')
        require(record['stdout_sha256'] == digest(record['stdout'].encode())
                and record['stderr_sha256'] == digest(record['stderr'].encode()), 'Observed output digest')
        summary = json.loads(record['stdout'])
        require(record['parsed_process_summary'] == summary and summary['execution_status'] == 'PASS'
                and summary['record_sha256'] == sha(output), 'Observed output binds exact first register')
        require(record['snapshot_before'] == record['snapshot_after']
                and record['sealed_source_code_membership_bytes_mtimes_modes_unchanged'] is True,
                'Observed first process immutable snapshots')
        require(set(record['snapshot_after']) == expected_snapshot_names, 'Observed full plan snapshot membership')
        for name, info in record['snapshot_after'].items():
            require(info['sha256'] == sha(name) and info['bytes'] == (ROOT / name).stat().st_size,
                    'Observed snapshot matches current frozen file: ' + name)
        require(record['source_membership_before'] == record['source_membership_after']
                == sorted('quellen/' + name for name in sources), 'Observed immutable source membership')
        require(record['python_code_membership_before'] == record['python_code_membership_after']
                == sorted(name for name in seals['Planversiegelung.json']['files'] if name.endswith('.py')),
                'Observed immutable code membership')
        require(clock(marker['start_utc']) <= clock(record['finish_utc']) and record['elapsed_seconds'] >= 0,
                'Observed completion chronology')
        observed[filename] = {key: record[key] for key in
                              ('start_utc', 'finish_utc', 'elapsed_seconds', 'exit_code', 'stdout_sha256')}
        observed[filename].update(record_sha256=sha(filename), register_sha256=sha(output),
                                  immutable_plan_members=len(expected_snapshot_names))
    ptime = clock(seals['Planversiegelung.json']['created_utc'])
    sf_time = clock(seals['Symbol_Erstversiegelung.json']['created_utc'])
    s_time = clock(seals['Symbolversiegelung.json']['created_utc'])
    i_time = clock(seals['Intervall_Erstversiegelung.json']['created_utc'])
    for name in ('Haupt_Symbol_Prozess.json', 'Unabhaengig_Symbol_Prozess.json'):
        require(ptime <= clock(observed[name]['start_utc']) <= clock(observed[name]['finish_utc']) <= sf_time,
                'Symbolic first records follow plan and precede first-symbol seal')
    c = observed['Symbolvergleich_Prozess.json']
    require(sf_time <= clock(c['start_utc']) <= clock(c['finish_utc']) <= s_time, 'Comparison follows first seal and precedes interval gate')
    for name in ('Haupt_Intervall_Prozess.json', 'Unabhaengig_Intervall_Prozess.json'):
        require(s_time <= clock(observed[name]['start_utc']) <= clock(observed[name]['finish_utc']) <= i_time,
                'Interval first records follow symbol seal and precede interval seal')
    require(i_time <= clock(observed['Integration_Prozess.json']['start_utc']), 'Integration follows both interval first records')
    gates = {'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN',
             'physical_boundary_impulse': 'NOT_DERIVED', 'physical_material_transfer': 'NOT_DERIVED',
             'retarded_dynamics': 'NOT_DERIVED', 'common_physical_initial_preparation': 'NOT_PROVED',
             'common_image_overlap': 'NOT_PROVED'}
    require(all(integrated[key] == value for key, value in gates.items()), 'All physical claim gates retained')
    inputs = ['audit_quellen/Quellenaudit.json', 'Symbolregister.json', 'audit_unabhaengig/Symbolregister.json',
              'Intervallregister.json', 'audit_unabhaengig/Intervallregister.json', 'Symbolvergleich.json', 'Integrationsregister.json',
              *seals, *(row[0] for row in PROCESSES)]
    return {'schema': 'native_weight_difference_postresult_record_audit_v0_1', 'execution_status': 'PASS',
            'audit_scope': 'Full stored payloads, source bindings, sealed chronology, six actual first processes and stationary inference rules.',
            'input_files_sha256': {name: sha(name) for name in inputs}, 'all_498_sources_preserved': True,
            'entire_family_payloads_equal': True, 'entire_case_payloads_equal': True, 'differences': 0,
            'families': families, 'case_order': CASES, 'cases': cases, 'summary': expected_summary,
            'observed_first_processes': observed, 'actual_first_process_count': 6, 'phase_chronology': 'PASS',
            'stored_coefficient_cells_compared': coefficient_count, 'stored_term_records_compared': terms_count,
            'stored_power_steps_compared': steps_count, 'new_polynomial_constructions': 0,
            'new_interval_evaluations': 0, 'new_rank_computations': 0, 'scientific_engines_imported': 0,
            'external_preregistration_claimed': False, 'external_replication_claimed': False, 'blockers': [], **gates}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--output', type=Path)
    group.add_argument('--check', action='store_true')
    group.add_argument('--emit-json', action='store_true')
    args = parser.parse_args()
    payload = encode(run())
    if args.output:
        with args.output.open('xb') as stream:
            stream.write(payload)
    elif args.emit_json:
        sys.stdout.buffer.write(payload)
        return
    else:
        require(payload == (ROOT / 'audit_quellen/ERGEBNISPRUEFUNG.json').read_bytes(), 'Stored result audit differs')
    print(json.dumps({'execution_status': 'PASS', 'mode': 'FIRST_RECORD_AUDIT' if args.output else 'READ_ONLY_CHECK',
                      'actual_first_process_count': 6, 'source_files_preserved': 498, 'cases': 32,
                      'new_polynomial_constructions': 0, 'new_interval_evaluations': 0,
                      'report_sha256': digest(payload)}, sort_keys=True))


if __name__ == '__main__':
    main()
