"""Integrate the independent boundary-covector records without new refinement.

This script checks all case inventories and exact cross-record equalities,
derives the finite theorem and produces display bounds by outward rounding.
Default and --check execution are read-only; --write is assembly only.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Active assertions are required; do not use -O.')
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
PIN = 'ca2fb584f8d97ff360415f757d4aae9c004339b1'
PLAN = '86e3c3afe07eaa1a0a4fdd6ee232d29771fc96dd137c3cb28bfe101e4b1d44be'
BOUNDARY = [f'{v}{i}' for v, sites in [('y',range(4)),('w',range(4)),('y',range(7,11)),('w',range(7,11))] for i in sites] + ['tau','W']
FILES = {'theory':'audit_theorie/Theorieregister.json',
         'intervals':'audit_intervalle/Intervallregister.json',
         'interval_summary':'audit_intervalle/SUMMARY.json',
         'independent':'audit_unabhaengig/Unabhaengiges_Register.json',
         'independent_summary':'audit_unabhaengig/SUMMARY.json'}


def read(name):
    return json.loads((ROOT/name).read_text(encoding='utf-8'))


def digest(name):
    return sha256((ROOT/name).read_bytes()).hexdigest()


def decimal_floor(value, digits=18):
    v = F(value); q = v.numerator*10**digits//v.denominator
    assert F(q,10**digits) <= v
    sign = '-' if q < 0 else ''; q = abs(q)
    return sign+str(q//10**digits)+'.'+str(q%10**digits).zfill(digits)


def build():
    assert digest('Pruefplan.md') == PLAN
    assert (ROOT/'PLAN.sha256').read_text() == PLAN+'  Pruefplan.md\n'
    source = read('Quellen.json')
    assert source['source_commit'] == PIN and len(source['source_files']) == 69
    for row in source['source_files']:
        data = (ROOT/row['path']).read_bytes()
        assert len(data) == row['bytes'] and sha256(data).hexdigest() == row['sha256']
    data = {k:read(v) for k,v in FILES.items()}
    t,r,s,a,q = (data[k] for k in ('theory','intervals','interval_summary','independent','independent_summary'))
    assert t['status'] == 'PASS_EXACT_BOUNDARY_DERIVATIVES_NORMALIZATION_AND_IDENTITIES'
    assert t['source_publication_commit'] == r['source_commit'] == s['source_commit'] == PIN
    assert t['boundary_labels'] == r['boundary_order'] == a['boundary_order'] == BOUNDARY
    assert r['summary'] == s
    for item in (t,s,a,q):
        assert item['P3'] == 'HOLD' and item['pilot_radii'] == '8 NOT_RUN' and item['P3_checkpoints'] == '60 NOT_RUN'
    cross = q['cross_checks']
    assert cross['status'] == 'PASS'
    for field, name in [('numeric_register_sha256','intervals'),('theory_register_sha256','theory'),('independent_register_sha256','independent')]:
        assert cross[field] == digest(FILES[name])
    assert all(cross['negative_controls'].values()) and len(cross['negative_controls']) == 5
    names = {f'N{n}_{side}_{m}' for n in (25,26) for side in ('heavy','light') for m in range(20,28)}
    pairs = {f'{side}_{m}' for side in ('heavy','light') for m in range(20,28)}
    old_tight = {f'N{n}_{side}_{m}' for n in (25,26) for side in ('heavy','light') for m in (26,27)} | {'N26_heavy_25'}
    assert set(r['cases']) == set(a['cases']) == names
    assert set(r['comparisons']) == set(a['pairs']) == pairs
    assert len(t['pair_comparison']['weight_equalities']) == 4
    assert all(x['comparison_status'] == 'EXACT_EQUAL' and x['difference'] == '0' for x in t['pair_comparison']['weight_equalities'])
    assert len(t['pair_comparison']['clock_differences']) == 4
    assert all(not x['algebraic_identity'] for x in t['pair_comparison']['clock_differences'])
    components = steps = historical = 0
    for name in sorted(names):
        c,d = r['cases'][name],a['cases'][name]
        family = t['families']['N'+str(c['n'])]
        assert c['free_clock_sites'] == family['free_clock_sites']
        assert c['free_weight_sites'] == family['free_weight_sites']
        assert c['fixed_zero_stratum_sites'] == family['fixed_zero_weight_stratum'] == [15,17,20,22]
        assert family['tau_and_y7_are_separate_symbols']
        assert family['early_set_is_initial_ideal'] and not family['whole_old_held_collar_is_initial_ideal']
        assert len(family['boundary_components']) == 18
        assert c['initial_uniform_full_certificate'] == 'PASS'
        assert F(c['original_contraction_upper']) < 1 and F(c['original_image_upper']) < 1
        assert c['original_contraction_upper'] == d['initial_contraction_upper']
        assert c['original_image_upper'] == d['initial_selfmap_upper']
        assert c['final_radii'] == d['final_radii']
        assert c['final_state']['y'] == d['y'] and c['final_state']['w'] == d['w']
        assert c['covectors'] == d['covectors'] and set(c['covectors']) == set(BOUNDARY)
        assert c['early_clock_remainders'] == d['early_remainders']
        assert len(c['tightening_steps']) == len(d['five_steps']) == 5
        for e,f in zip(c['tightening_steps'],d['five_steps'],strict=True):
            assert e['iteration'] == f['iteration']
            assert e['input_radii'] == f['input_radii']
            assert e['image_upper_outward'] == f['rounded_image_radii']
            assert e['output_radii'] == f['output_radii']
            assert e['root_retention'] == 'PASS_UNIFORM_OVER_HELD_PARAMETER_BOX'
            assert e['historical_step_reproduced'] == (name in old_tight)
            steps += 1; historical += e['historical_step_reproduced']
        for bound in c['covectors'].values():
            lo,hi=map(F,bound); assert lo<=hi; components+=1
    statuses = Counter(); pair_statuses = Counter(); margins=[]; pair_rows=[]; all_signs=[]
    for name in sorted(pairs):
        row = r['comparisons'][name]; other = a['pairs'][name]
        signs=[]; component_margins=[]
        for i in range(4):
            key='y'+str(i); x=row['clock_differences'][key]
            assert x['bounds'] == other[key]['interval'] and x['status'] == other[key]['status']
            lo,hi=map(F,x['bounds']); assert lo<=hi
            status='UNIFORMLY_SEPARATED' if hi<0 or lo>0 else 'OPEN'
            assert x['status']==status
            statuses[status]+=1
            sign='−' if hi<0 else '+' if lo>0 else '?'; signs.append(sign)
            margin=-hi if hi<0 else lo if lo>0 else F(0)
            assert margin==F(x['absolute_separation_lower'])
            assert F(x['decimal_outer_18'][0])<=lo<=hi<=F(x['decimal_outer_18'][1])
            component_margins.append((margin,key)); margins.append((margin,name,key))
            weight=row['weight_differences']['w'+str(i)]
            assert weight['status']=='EXACT_EQUAL' and weight['bounds']==['0','0']
        assert row['W']==str(F(1,2**row['power']))
        a25=r['cases']['N25_'+name]['final_state']; a26=r['cases']['N26_'+name]['final_state']
        for field in ('y','w'):
            for i in (0,1,2,3,7,8,9,10):
                assert a25[field][i]==a26[field][i]==row['shared_parameter_box'][field+str(i)]
        assert a25['y'][-1]==a26['y'][-1]==row['shared_parameter_box']['tau']==['2','2']
        assert a25['w'][-1]==a26['w'][-1]==row['shared_parameter_box']['W']==[row['W']]*2
        derived_pair_status='UNIFORMLY_SEPARATED' if any(x['status']=='UNIFORMLY_SEPARATED' for x in row['clock_differences'].values()) else 'OPEN'
        assert row['pair_status']==derived_pair_status
        pair_statuses[row['pair_status']]+=1
        margin,key=min(component_margins)
        pair_rows.append({'name':name,'family':row['family'],'m':row['power'],'W':row['W'],
                          'clock_signs':signs,'smallest_component':key,
                          'minimum_absolute_difference_lower_exact':str(margin),
                          'minimum_absolute_difference_lower_decimal_18':decimal_floor(margin),
                          'status':row['pair_status']})
        all_signs.append(tuple(signs))
    assert dict(statuses)==s['clock_difference_status_counts']==a['counts']['difference_statuses']
    assert dict(pair_statuses)==s['pair_status_counts']
    assert steps==160 and historical==45 and components==576
    assert cross['exact_interval_matches']==components and cross['exact_difference_matches']==64 and cross['exact_image_step_matches']==steps
    smallest,name,key=min(margins)
    assert str(smallest)==s['minimum_separation_lower_exact']
    assert decimal_floor(smallest)==s['minimum_separation_lower_decimal_18']
    return {'schema':'early_boundary_covectors_integrated_v0_1','execution_status':'PASS',
            'source_publication_commit':PIN,'plan_sha256':PLAN,
            'input_register_hashes':{k:digest(v) for k,v in FILES.items()},
            'counts':{'cases':len(names),'pairs':len(pairs),'boundary_components':components,'boundary_symbolic_derivatives':36,
                      'early_clock_differences':64,'structural_early_weight_identities':4,'named_early_weight_equalities':64,
                      'image_steps':steps,'historical_image_steps':historical,'new_image_steps':steps-historical,
                      'source_files_verified':69,'independent_polynomial_matches':cross['formal_boundary_polynomial_matches'],
                      'targeted_negative_controls':len(cross['negative_controls'])},
            'early_clock_comparison_counts':dict(statuses),'pair_comparison_counts':dict(pair_statuses),
            'common_clock_sign_vector':list(all_signs[0]) if len(set(all_signs))==1 else None,
            'minimum_separation':{'case_pair':name,'component':key,'exact_lower_bound':str(smallest),
                                  'decimal_lower_bound':decimal_floor(smallest),'normalization':'p_y=partial_y Q/38',
                                  'native_lower_bound':'same positive bound divided by the common s>0'},
            'pair_results':pair_rows,'negative_controls':cross['negative_controls'],
            'no_new_roots':True,'no_adaptive_refinement':True,'no_numerical_scale_choice':True,
            'scope':'For every common held parameter tuple in each original family box, for the eight discrete W=2^(-m), on the respective certified archived_pairs full stationary branches. No claim outside these boxes.',
            'physical_boundary_impulse':'NOT_DERIVED','physical_material_transfer':'NOT_DERIVED',
            'common_physical_initial_preparation':'NOT_PROVED','retarded_dynamics':'NOT_DERIVED',
            'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN','next_contract':'NEXT_CONTRACT_NOT_RUN'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(); mode.add_argument('--write',action='store_true'); mode.add_argument('--check',action='store_true')
    args=parser.parse_args(); value=build()
    raw=(json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    path=ROOT/'Integrationsregister.json'
    if args.write:path.write_bytes(raw)
    else:assert path.read_bytes()==raw,'Integrated record differs from deterministic replay'
    print(json.dumps({'execution_status':value['execution_status'],'counts':value['counts'],
                      'clock_comparisons':value['early_clock_comparison_counts'],'P3':value['P3']},ensure_ascii=False,sort_keys=True))


if __name__=='__main__':main()
