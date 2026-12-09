#!/usr/bin/env python3
"""Synthetic controls only. This module never opens original research sources."""
import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('independent_density_delta45_synthetic', HERE / 'unabhaengig_pruefen.py')
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)


def check():
    passed = []
    names = ['u', 'y4', 'y5']
    b = core.Budget()
    # H = 2*u*y4^3 + 3*y4^2*y5 - 5*y5 + 7.
    h = {(1,3,0): F(2), (0,2,1): F(3), (0,0,1): F(-5), (0,0,0): F(7)}
    a, r, steps = core.divide_monic(b, h, 1, 2)
    wanted_a = {(1,2,0): F(2), (1,1,1): F(2), (1,0,2): F(2),
                (0,1,1): F(3), (0,0,2): F(3)}
    wanted_r = {(1,0,3): F(2), (0,0,3): F(3), (0,0,1): F(-5), (0,0,0): F(7)}
    core.require(a == wanted_a and r == wanted_r, 'synthetic nonzero remainder division')
    passed.append('monic_division_nonzero_remainder_known_coefficients')
    delta = {(0,1,0): F(1), (0,0,1): F(-1)}
    core.identity(h, core.plus(b, core.times(b, a, delta), r), 'synthetic reconstruction')
    core.require(core.substitute_y4_y5(b, h, 1, 2) == wanted_r, 'synthetic remainder substitution')
    passed.extend(['division_reconstruction_all_coefficient_cells', 'remainder_substitution'])
    h0 = {(1,1,0): F(2), (1,0,1): F(-2), (0,1,0): F(3), (0,0,1): F(-3)}
    a0, r0, _ = core.divide_monic(b, h0, 1, 2)
    core.require(a0 == {(1,0,0): F(2), (0,0,0): F(3)} and r0 == {}, 'synthetic zero remainder')
    passed.append('monic_division_zero_remainder')
    az, rz, sz = core.divide_monic(b, {}, 1, 2)
    core.require(az == rz == {} and sz == [], 'zero polynomial division')
    passed.append('zero_polynomial_division')
    raw = [{'coefficient':'3','powers':[]}, {'coefficient':'-2/3','powers':[['u',2],['y4',1]]}]
    parsed = core.parse_source(b, raw, names)
    core.require(parsed == {(0,0,0):F(3),(2,1,0):F(-2,3)}, 'synthetic source parsing')
    core.require(core.deserialize(core.serialize(parsed),3) == parsed, 'synthetic full exponent round trip')
    passed.extend(['source_parser_exact_rationals', 'full_exponent_roundtrip'])
    powers = [((F(-2),F(1)),2,(F(0),F(4))),
              ((F(-2),F(1)),3,(F(-8),F(1))),
              ((F(-3),F(-1)),2,(F(1),F(9))),
              ((F(1),F(3)),2,(F(1),F(9))),
              ((F(-2),F(1)),0,(F(1),F(1))),
              ((F(0),F(0)),4,(F(0),F(0))),
              ((F(-1,3),F(2,3)),2,(F(0),F(4,9)))]
    for interval, exponent, expected in powers:
        core.require(core.power(interval,exponent)==expected,'synthetic exact interval power')
    passed.append('seven_interval_power_cases')
    core.require(core.product((F(-2),F(-1)),(F(-3),F(4)))==(F(-8),F(6)), 'synthetic signed multiplication')
    passed.append('mixed_sign_interval_multiplication')
    poly = {(2,0,0):F(-2),(0,1,0):F(3)}
    variables = {'u':['-2','1'],'y4':['1','2'],'y5':['0','0']}
    value = core.evaluate(poly,names,variables)
    core.require(value['interval']==['-5','6'], 'synthetic expanded interval value')
    core.require([r['exponents'] for r in value['term_records']]==[[0,1,0],[2,0,0]], 'synthetic term order')
    core.require(value['term_records'][0]['term_interval']==['3','6'], 'synthetic first term')
    core.require(value['term_records'][1]['term_interval']==['-8','0'], 'synthetic negative coefficient term')
    core.require(value['term_records'][1]['sum_before']==['3','6'], 'synthetic running sum')
    core.require(core.evaluate({},names,variables)=={'interval':['0','0'],'term_records':[]}, 'synthetic zero evaluation')
    passed.extend(['expanded_negative_coefficient_and_running_trace', 'zero_polynomial_interval_record'])
    # Wrong identities and malformed data must fail, rather than merely print warnings.
    negative = [
        lambda: core.identity({(0,0,0):F(1)}, {}, 'deliberate mismatch'),
        lambda: core.interval(['2','1']),
        lambda: core.number('2/2'),
        lambda: core.parse_source(core.Budget(), [{'coefficient':'1','powers':[['pbar0',1]]}], names),
        lambda: core.deserialize([{'coefficient':'0','exponents':[0,0,0]}],3),
    ]
    for fn in negative:
        try:
            fn()
        except ValueError:
            pass
        else:
            raise ValueError('synthetic negative control incorrectly accepted')
    passed.append('five_rejection_controls')
    original_limit = core.MONOMIAL_LIMIT
    try:
        core.MONOMIAL_LIMIT=2
        small = core.Budget()
        d={}
        small.add(d,(0,),F(1))
        small.add(d,(1,),F(1))
        try:
            small.add(d,(2,),F(1))
        except ValueError:
            pass
        else:
            raise ValueError('synthetic monomial bound not enforced')
    finally:
        core.MONOMIAL_LIMIT=original_limit
    expired=core.Budget()
    expired.started = time.monotonic()-core.SECONDS_LIMIT-1
    try:
        expired.watch({})
    except ValueError:
        pass
    else:
        raise ValueError('synthetic monotonic time bound not enforced')
    passed.extend(['dictionary_budget_rejects_excess', 'time_budget_rejects_expired'])
    return {'schema':'density_delta45_independent_synthetic_controls_v0_1','execution_status':'PASS',
            'research_sources_loaded':False,'control_groups':passed,
            'control_group_count':len(passed),
            'control_implementation_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'audited_implementation_sha256':hashlib.sha256((HERE/'unabhaengig_pruefen.py').read_bytes()).hexdigest()}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',required=True,type=Path)
    p.add_argument('--check',action='store_true')
    a=p.parse_args()
    result=check()
    payload=core.encoded(result)
    if a.check:
        core.require(a.output.read_bytes()==payload,'synthetic control replay differs')
    else:
        with a.output.open('xb') as f:
            f.write(payload)
    print(json.dumps({'execution_status':'PASS','control_groups':result['control_group_count'],
                      'research_sources_loaded':False,'output_sha256':hashlib.sha256(payload).hexdigest()},sort_keys=True))


if __name__=='__main__':
    main()
