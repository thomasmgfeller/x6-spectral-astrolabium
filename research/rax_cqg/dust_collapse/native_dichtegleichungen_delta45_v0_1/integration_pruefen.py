#!/usr/bin/env python3
"""Compare sealed independent records; classify only the predeclared rules."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'quellen/delta45'
ORDER = [f'N{n}_{s}_{m}' for n in (25, 26) for s in ('heavy', 'light') for m in range(20, 28)]


def read(path):
    return json.loads(Path(path).read_text())


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2)+'\n').encode()


def verify(name):
    seal = read(ROOT/name)
    for path, h in seal['files'].items():
        assert sha(ROOT/path) == h, (name, path)


def symbolic():
    verify('Planversiegelung.json')
    verify('Symbol_Erstversiegelung.json')
    a = read(ROOT/'Symbolregister.json')
    b = read(ROOT/'audit_unabhaengig/Symbolregister.json')
    families = {}
    count = 0
    for n in ('N25', 'N26'):
        x, y = a['families'][n], b['families'][n]
        for field in ('variable_order', 'row_indices', 'row_labels', 'polynomials'):
            assert x[field] == y[field], ('symbol comparison', n, field)
        cells = {}
        for name in ('D4', 'D5', 'Srho', 'Hrho', 'K', 'E'):
            cells[name] = len(x['polynomials'][name])
            count += cells[name]
        families[n] = {'all_six_polynomials_equal': True, 'coefficient_cells_by_polynomial': cells}
    return {'schema': 'native_density_delta45_symbol_comparison_v0_1', 'execution_status': 'PASS',
            'files': {'primary': sha(ROOT/'Symbolregister.json'),
                      'independent': sha(ROOT/'audit_unabhaengig/Symbolregister.json')},
            'families': families, 'compared_nonzero_coefficient_cells': count,
            'differences': 0}


def isfree(raw):
    lo, hi = map(Q, raw)
    assert lo <= hi
    return hi < 0 or lo > 0


def iszero(raw):
    return tuple(map(Q, raw)) == (0, 0)


def decide(K, E, delta, k_identically_zero, old_A=None, old_R=None):
    # Only logical comparisons of stored interval endpoints; no new evaluations.
    assert (old_A is None) == (old_R is None), 'Both inherited intervals are required'
    if old_A is not None and iszero(old_A) and isfree(old_R):
        return 'NOT_CERTIFIED', 'INCONSISTENT_INHERITED_FLOW_CERTIFICATE', None
    if isfree(E) and (k_identically_zero or iszero(K)):
        return 'NOT_CERTIFIED', 'INCONSISTENT_WITH_INHERITED_STATIONARY_EXISTENCE', None
    if isfree(K) and iszero(E):
        if isfree(delta):
            return 'NOT_CERTIFIED', 'INCONSISTENT_WITH_INHERITED_DELTA', None
        if old_R is not None and isfree(old_R):
            return 'NOT_CERTIFIED', 'DELTA_ZERO_CONTRADICTS_INHERITED_FLOW_REMAINDER', None
        return 'DELTA_ZERO_ON_STATIONARY_SET', 'OPEN', None
    if isfree(E):
        if iszero(delta):
            return 'NOT_CERTIFIED', 'INCONSISTENT_WITH_INHERITED_DELTA', None
        if old_A is not None and isfree(old_A) and iszero(old_R):
            return 'NOT_CERTIFIED', 'DELTA_NONZERO_CONTRADICTS_INHERITED_FLOW_IDENTITY', None
        return 'DELTA_NONZERO_ON_STATIONARY_SET', 'CERTIFIED_RANK_6', 6
    return 'UNDECIDED', 'OPEN', None


def count_intervals(value):
    if isinstance(value, list):
        if len(value) == 2 and all(isinstance(x, str) for x in value):
            try:
                tuple(map(Q, value))
                return 1
            except ValueError:
                return 0
        return sum(map(count_intervals, value))
    if isinstance(value, dict):
        return sum(map(count_intervals, value.values()))
    return 0


def intervals():
    verify('Planversiegelung.json')
    verify('Symbolversiegelung.json')
    verify('Intervall_Erstversiegelung.json')
    a = read(ROOT/'Intervallregister.json')
    b = read(ROOT/'audit_unabhaengig/Intervallregister.json')
    symbolic = read(ROOT/'Symbolregister.json')
    factors = read(SOURCE/'quellen/faktorzeugen/Faktor_Intervallregister.json')
    inherited_intervals = read(SOURCE/'Intervallregister.json')
    inherited_classification = read(SOURCE/'Integrationsregister.json')
    source_audit = read(ROOT/'audit_quellen/Quellenaudit.json')
    assert source_audit['execution_status'] == 'PASS'
    assert a['case_order'] == b['case_order'] == factors['case_order'] == inherited_intervals['case_order'] == inherited_classification['case_order'] == ORDER
    cases, interval_fields, term_count = {}, 0, 0
    for key in ORDER:
        x, y = a['cases'][key], b['cases'][key]
        for field in ('N', 'source_final_state_sha256', 'variable_order', 'polynomials'):
            assert x[field] == y[field], ('full interval comparison', key, field)
        interval_fields += count_intervals(x['polynomials'])
        term_count += sum(len(p['term_records']) for p in x['polynomials'].values())
        fc = factors['cases'][key]
        source_case = source_audit['cases'][key]
        old_case = inherited_intervals['cases'][key]
        old_class = inherited_classification['cases'][key]
        assert x['source_final_state_sha256'] == fc['source_final_state_sha256'] == source_case['source_final_state_sha256'] == old_case['source_final_state_sha256'] == old_class['source_final_state_sha256']
        assert x['N'] == fc['N'] == old_case['N']
        assert source_case['inherited_existence_status'] == 'PASS'
        assert source_case['inherited_M_regularity_status'] == 'REGULAR_BY_EXACT_SCHUR_FACTORIZATION'
        assert fc['global_rank_upper_bound'] == 6
        fs = fc['factor_intervals']
        assert [f['id'] for f in fs] == ['f1','f2','f3','f4','f5','f6']
        assert all(isfree(f['factor_interval']) for f in fs if f['id'] != 'f4')
        delta = fs[3]['factor_interval']
        K, E = [x['polynomials'][name]['interval'] for name in ('K', 'E')]
        kzero = not symbolic['families']['N'+str(x['N'])]['polynomials']['K']
        old_A, old_R = [old_case['polynomials'][v]['interval'] for v in ('A', 'R')]
        assert old_A == old_class['A_interval'] and old_R == old_class['R_interval']
        assert old_class['delta_conclusion'] == 'UNDECIDED' and old_class['rank_status'] == 'OPEN'
        assert Q(old_A[0]) > 0 and Q(old_R[0]) < 0 < Q(old_R[1])
        conclusion, rank, exact_rank = decide(K, E, delta, kzero, old_A, old_R)
        assert conclusion != 'NOT_CERTIFIED', ('certificate contradiction', key, rank)
        cases[key] = {'K_interval': K, 'E_interval': E,
                      'source_final_state_sha256': x['source_final_state_sha256'],
                      'inherited_A_interval': old_A, 'inherited_R_interval': old_R,
                      'inherited_existence_status': source_case['inherited_existence_status'],
                      'inherited_M_regularity_status': source_case['inherited_M_regularity_status'],
                      'inherited_R_on_stationary_set': 'ZERO_DERIVED_FROM_INHERITED_IDENTITY' if conclusion == 'DELTA_ZERO_ON_STATIONARY_SET' else 'NOT_DECIDED_BY_THIS_TEST',
                      'equal_weights_claimed': False,
                      'C_rank': exact_rank,
                      'D_q_u_rank_under_inherited_M_regularity': exact_rank,
                      'inherited_delta_interval': delta, 'five_other_factors_zero_free': True,
                      'K_zero_free': isfree(K), 'E_exactly_zero_interval': iszero(E),
                      'delta_conclusion': conclusion, 'rank_status': rank,
                      'certified_exact_rank': exact_rank,
                      'fixed_minor_on_stationary_set': 'ZERO' if conclusion.startswith('DELTA_ZERO') else
                          ('NONZERO' if conclusion.startswith('DELTA_NONZERO') else 'UNDECIDED')}
    counts = {k: sum(c['delta_conclusion'] == k for c in cases.values()) for k in
              ('DELTA_ZERO_ON_STATIONARY_SET', 'DELTA_NONZERO_ON_STATIONARY_SET', 'UNDECIDED')}
    return {'schema': 'native_density_delta45_integration_v0_1', 'execution_status': 'PASS',
            'case_order': ORDER, 'cases': cases, 'summary': counts,
            'compared_polynomial_interval_evaluations': 64,
            'compared_term_records': term_count, 'compared_interval_field_occurrences': interval_fields,
            'compared_endpoint_occurrences': 2*interval_fields, 'differences': 0,
            'P3': 'HOLD', 'pilot_radii': 'NOT_RUN', 'P3_checkpoints': 'NOT_RUN',
            'physical_boundary_impulse': 'NOT_DERIVED', 'physical_material_transfer': 'NOT_DERIVED',
            'retarded_dynamics': 'NOT_DERIVED', 'common_physical_initial_preparation': 'NOT_PROVED',
            'common_image_overlap': 'NOT_PROVED', 'new_rank_drop_computation': False,
            'source_commit': 'bf51cabad93f304cd58778ef061b40206838c30c',
            'source_pr': 471,
            'records': {'main': sha(ROOT/'Intervallregister.json'),
                        'independent': sha(ROOT/'audit_unabhaengig/Intervallregister.json')}}


def controls():
    assert decide(['1','2'],['0','0'],['-1','1'],False) == ('DELTA_ZERO_ON_STATIONARY_SET','OPEN',None)
    assert decide(['-1','1'],['1','2'],['-1','1'],False) == ('DELTA_NONZERO_ON_STATIONARY_SET','CERTIFIED_RANK_6',6)
    assert decide(['-1','1'],['-1','1'],['-1','1'],False) == ('UNDECIDED','OPEN',None)
    assert decide(['0','0'],['1','2'],['-1','1'],False)[0] == 'NOT_CERTIFIED'
    assert decide(['-1','1'],['1','2'],['-1','1'],True)[0] == 'NOT_CERTIFIED'
    assert decide(['1','2'],['0','0'],['1','2'],False)[0] == 'NOT_CERTIFIED'
    assert decide(['1','2'],['1','2'],['0','0'],False)[0] == 'NOT_CERTIFIED'
    assert decide(['1','2'],['0','0'],['-1','1'],False,['1','2'],['1','2'])[0] == 'NOT_CERTIFIED'
    assert decide(['1','2'],['1','2'],['-1','1'],False,['1','2'],['0','0'])[0] == 'NOT_CERTIFIED'
    assert decide(['-1','1'],['-1','1'],['-1','1'],False,['0','0'],['1','2'])[0] == 'NOT_CERTIFIED'
    print(json.dumps({'execution_status':'PASS','synthetic_controls':10,'scientific_evaluations':0}))


def main():
    assert __debug__
    p=argparse.ArgumentParser()
    p.add_argument('phase', choices=['symbolic','intervals','controls'])
    p.add_argument('--output', type=Path)
    p.add_argument('--check',action='store_true')
    args=p.parse_args()
    if args.phase=='controls':
        controls();return
    assert args.output is not None
    if not args.check:
        assert not args.output.exists(), 'first-run output exists; refuse before comparison'
    result=symbolic() if args.phase=='symbolic' else intervals()
    payload=encode(result)
    if args.check:
        assert args.output.read_bytes()==payload,'integration record mismatch'
    else:
        with args.output.open('xb') as f:f.write(payload)
    print(json.dumps({'execution_status':'PASS','phase':args.phase,'mode':'check' if args.check else 'first_run',
                      'record_sha256':hashlib.sha256(payload).hexdigest()},sort_keys=True))


if __name__=='__main__':main()
