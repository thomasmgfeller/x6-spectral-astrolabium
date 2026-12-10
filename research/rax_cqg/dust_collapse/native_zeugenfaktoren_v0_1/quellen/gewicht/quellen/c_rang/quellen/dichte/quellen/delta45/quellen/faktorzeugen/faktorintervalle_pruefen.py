"""Primary exact interval evaluation of sealed factors on unchanged archive boxes."""
from __future__ import annotations
import argparse
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction as Q
from hashlib import sha256
import json
import sys
if not __debug__:
    raise RuntimeError('Active assertions required.')
sys.dont_write_bytecode=True
from quellen_pruefen import (ROOT,SOURCE_COMMIT,WITNESS_PINS,encoded,compact,digest,
                            verify_sources,verify_plan,verify_seal)
OUTPUT=ROOT/'Faktor_Intervallregister.json'
FIRST=ROOT/'Faktorintervalle_Erstversiegelung.json'
CASES=[f'N{n}_{side}_{m}' for n in (25,26) for side in ('heavy','light') for m in range(20,28)]


def interval(raw):
    assert isinstance(raw,list) and len(raw)==2
    lo,hi=map(Q,raw)
    assert lo<=hi and list(map(str,(lo,hi)))==raw
    return lo,hi


def strings(value):
    return list(map(str,value))


def mul(a,b):
    values=[x*y for x in a for y in b]
    return min(values),max(values)


def power(a,n):
    assert type(n) is int and n>=0
    if n==0:return Q(1),Q(1)
    lo,hi=a
    if n%2:return lo**n,hi**n
    left,right=lo**n,hi**n
    return (Q(0) if lo<=0<=hi else min(left,right)),max(left,right)


def controls():
    assert power((Q(-2),Q(3)),2)==(0,9)
    assert power((Q(-3),Q(-2)),2)==(4,9)
    assert power((Q(-2),Q(3)),3)==(-8,27)
    assert power((Q(-2),Q(3)),0)==(1,1)
    assert mul((Q(-2),Q(3)),(Q(-5),Q(7)))==(-15,21)
    assert mul((Q(0),Q(0)),(Q(-999),Q(999)))==(0,0)
    return {'execution_status':'PASS','exact_interval_controls':6}


def factor_interval(factor,variables,box):
    terms=factor['terms']
    assert terms==sorted(terms,key=lambda t:tuple(t['exponents']))
    assert sha256(encoded(terms)).hexdigest()==factor['polynomial_sha256']
    total=(Q(0),Q(0)); bounds=[]; records=[]
    for term in terms:
        q=Q(term['coefficient']); assert q and q.denominator==1
        exponents=term['exponents']; assert len(exponents)==len(variables)
        value=(q,q);steps=[]
        for variable,exponent in zip(variables,exponents):
            assert type(exponent) is int and exponent>=0
            if exponent:
                raised=power(box[variable],exponent);before=value
                value=mul(value,raised)
                steps.append({'variable':variable,'exponent':exponent,
                              'source_interval':strings(box[variable]),'power_interval':strings(raised),
                              'product_before':strings(before),'product_after':strings(value)})
        previous=total;total=(total[0]+value[0],total[1]+value[1])
        bounds.append(strings(value))
        records.append({'coefficient':str(q),'exponents':exponents,'power_steps':steps,
                        'term_interval':strings(value),'sum_before':strings(previous),'sum_after':strings(total)})
    return total,bounds,records


def build():
    source=verify_sources();verify_plan()
    check_controls=controls()
    fixed=verify_seal('Faktorversiegelung.json','FIXED_FACTORS_CODES_AND_INPUTS_BEFORE_FIRST_FACTOR_INTERVAL_EVALUATION')
    assert fixed['new_factor_interval_evaluations_at_seal']==0
    factors=json.loads((ROOT/'Faktorisierungsregister.json').read_bytes())
    product=json.loads((ROOT/'audit_unabhaengig/Produktregister.json').read_bytes())
    assert factors['execution_status']==product['execution_status']=='PASS'
    assert product['factor_register_sha256']==digest(ROOT/'Faktorisierungsregister.json')
    for label in ('N25','N26'):
        assert product['families'][label]['exact_product_identity']=='PASS_ALL_COEFFICIENT_CELLS'
        assert factors['families'][label]['factors']==product['families'][label]['factors']
        assert factors['families'][label]['gamma']==product['families'][label]['gamma']
    inputs=json.loads((ROOT/'quellen/vorstudie/Eingabenregister.json').read_bytes())
    old=json.loads((ROOT/'quellen/vorstudie/Zeugen_Intervallregister.json').read_bytes())
    assert inputs['case_order']==old['case_order']==CASES
    assert set(inputs['cases'])==set(old['cases'])==set(CASES)
    cases={};factor_evaluations=monomial_evaluations=0
    held_count=state_count=active_count=zero_count=0
    for name in CASES:
        label,side,rawm=name.split('_');n=int(label[1:]);m=int(rawm)
        item=inputs['cases'][name];state=item['final_state']
        state_hash=sha256(compact(state)).hexdigest()
        assert state_hash==item['source_final_state_sha256']==item['final_state_sha256']
        assert state_hash==old['cases'][name]['source_final_state_sha256']
        assert len(state['y'])==len(state['w'])==n
        for column in ('y','w'):
            for value in state[column]:interval(value);state_count+=1
        mapping={'W':['w',n-1],'tau':['y',n-1]}
        mapping.update({f'y{i}':['y',i] for i in range(n-1)})
        mapping.update({f'w{i}':['w',i] for i in range(n-1) if i not in (15,17,20,22)})
        assert mapping==item['variable_to_state_slot']
        variables={v:state[column][index] for v,(column,index) in mapping.items()}
        assert variables==item['variable_intervals']
        variable_hash=sha256(compact(variables)).hexdigest()
        assert variable_hash==item['variable_intervals_sha256']==old['cases'][name]['variable_intervals_sha256']
        for value in variables.values():interval(value);active_count+=1
        for v,bound in item['original_held_parameter_intervals'].items():
            assert variables[v]==bound;held_count+=1
        assert len(item['original_held_parameter_intervals'])==18
        for i in (15,17,20,22):
            assert state['w'][i]==['0','0'];zero_count+=1
        assert mapping['tau']!=mapping['y7'] and not any(v.startswith('pbar') for v in variables)
        box={v:interval(raw) for v,raw in variables.items()}
        family=factors['families'][label];gamma=Q(family['gamma']);current=(gamma,gamma)
        factor_intervals=[]
        for factor in family['factors']:
            bound,term_bounds,term_records=factor_interval(factor,family['variables'],box)
            powered=power(bound,factor['multiplicity']);before=current;current=mul(current,powered)
            factor_intervals.append({'id':factor['id'],'polynomial_sha256':factor['polynomial_sha256'],
                                     'multiplicity':factor['multiplicity'],'term_intervals':term_bounds,
                                     'term_records':term_records,'factor_interval':strings(bound),
                                     'powered_interval':strings(powered),'product_before':strings(before),
                                     'product_after':strings(current)})
            factor_evaluations+=1;monomial_evaluations+=len(term_bounds)
        zero_free=current[0]>0 or current[1]<0;exact_zero=current==(0,0)
        witness_status='CERTIFIED_RANK_6' if zero_free else 'FIXED_WITNESS_IDENTICALLY_ZERO_ON_BOX' if exact_zero else 'OPEN'
        previous=interval(old['cases'][name]['witness_interval'])
        cases[name]={'N':n,'family':side,'m':m,'source_final_state_sha256':state_hash,
                     'variable_intervals_sha256':variable_hash,'source_witness_polynomial_sha256':WITNESS_PINS[label],
                     'factor_intervals':factor_intervals,'gamma_interval':strings((gamma,gamma)),
                     'witness_interval':strings(current),'old_expanded_witness_interval':strings(previous),
                     'old_expanded_witness_status':old['cases'][name]['status'],
                     'witness_status':witness_status,'rank_status':'CERTIFIED_RANK_6' if zero_free else 'OPEN',
                     'zero_free':zero_free,'fixed_witness_identically_zero_on_box':exact_zero,
                     'certified_exact_rank':6 if zero_free else None,'global_rank_upper_bound':6,
                     'scientific_witness_evaluations_for_this_case':1,'new_state_refinements':0,
                     'new_roots':0,'alternative_witnesses':0,
                     'descriptive_interval_comparison':{'factor_width':str(current[1]-current[0]),
                         'old_expanded_width':str(previous[1]-previous[0]),
                         'factor_interval_subset_of_old':previous[0]<=current[0]<=current[1]<=previous[1],
                         'intersection_used':False}}
    assert state_count==1632 and active_count==1504 and held_count==576 and zero_count==128
    assert factor_evaluations==sum(16*len(factors['families'][n]['factors']) for n in ('N25','N26'))
    verify_seal('Faktorversiegelung.json','FIXED_FACTORS_CODES_AND_INPUTS_BEFORE_FIRST_FACTOR_INTERVAL_EVALUATION')
    return {'schema':'fixed_witness_primary_factor_intervals_v0_1','execution_status':'PASS',
            'source_commit':SOURCE_COMMIT,'source_pr':469,'plan_sha256':digest(ROOT/'Pruefplan.md'),
            'source_integrity':source,'factor_seal_sha256':digest(ROOT/'Faktorversiegelung.json'),
            'factor_register_sha256':digest(ROOT/'Faktorisierungsregister.json'),
            'source_input_register_sha256':digest(ROOT/'quellen/vorstudie/Eingabenregister.json'),
            'independent_product_register_sha256':digest(ROOT/'audit_unabhaengig/Produktregister.json'),
            'case_order':CASES,'cases':cases,'implementation_controls':check_controls,
            'input_checks':{'full_state_interval_pairs':state_count,'active_variable_interval_pairs':active_count,
                            'unchanged_held_interval_pairs':held_count,'unchanged_zero_weight_interval_pairs':zero_count},
            'summary':{'same_prescribed_cases':32,'factor_evaluations':factor_evaluations,
                       'monomial_evaluations':monomial_evaluations,
                       'witness_status_counts':dict(sorted(Counter(x['witness_status'] for x in cases.values()).items())),
                       'rank_status_counts':dict(sorted(Counter(x['rank_status'] for x in cases.values()).items())),
                       'new_factorizations':0,'alternative_witnesses':0,'new_roots':0,
                       'new_parameter_points':0,'new_image_cuts':0,'new_state_refinements':0,
                       'interval_intersections':0,'midpoint_substitutions':0,'source_box_changes':0},
            'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group();mode.add_argument('--write',action='store_true');mode.add_argument('--check',action='store_true')
    args=parser.parse_args()
    if args.write:assert not (ROOT/'SHA256SUMS').exists() and not OUTPUT.exists() and not FIRST.exists()
    started=datetime.now(timezone.utc).isoformat();value=build();raw=encoded(value)
    if args.write:
        OUTPUT.write_bytes(raw)
        FIRST.write_bytes(encoded({'role':'PRIMARY_FACTOR_INTERVAL_FIRST_SEAL_BEFORE_CROSS_COMPARISON',
            'created_utc':datetime.now(timezone.utc).isoformat(),'started_at_utc':started,
            'plan_sha256':digest(ROOT/'Pruefplan.md'),
            'files':{name:digest(ROOT/name) for name in ['faktorintervalle_pruefen.py','quellen_pruefen.py',
                'Faktor_Intervallregister.json','Faktorversiegelung.json','Pruefplan.md']},
            'scientific_case_evaluations':32,'independent_interval_results_read_before_first_seal':False}))
    else:
        assert OUTPUT.read_bytes()==raw,'Primary factor interval register differs'
        verify_seal('Faktorintervalle_Erstversiegelung.json','PRIMARY_FACTOR_INTERVAL_FIRST_SEAL_BEFORE_CROSS_COMPARISON')
    print(json.dumps({'execution_status':'PASS','mode':'WRITE_FIRST_RESULT' if args.write else 'READ_ONLY_REPLAY',
                      'register_sha256':sha256(raw).hexdigest(),'summary':value['summary']},sort_keys=True))


if __name__=='__main__':
    main()
