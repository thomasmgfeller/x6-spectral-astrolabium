#!/usr/bin/env python3
"""Full serialized comparison and the predeclared stationary inference rules."""
import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
SRC=ROOT/'quellen/c_rang'
INPUT=SRC/'quellen/dichte/quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json'
CASES=[f'N{n}_{s}_{m}' for n in (25,26) for s in ('heavy','light') for m in range(20,28)]
LABELS={'F4','F5','H','T','delta_w','B','E','K'}
IDENTITIES={'H_equals_F4_minus_F5','T_equals_phi_H','T_equals_B_delta_w_plus_E',
            'E_equals_weight_substitution','T_y4_free','B_y4_free','E_y4_free','E_w4_free',
            'K_sources_equal','source_pbar_free'}

def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def encode(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
def compact(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def seal(name):
    d=read(ROOT/name);assert len(d['files'])==d['file_count']
    for p,h in d['files'].items():
        assert not Path(p).is_absolute() and '..' not in Path(p).parts
        assert sha(ROOT/p)==h,(name,p)
    return sha(ROOT/name)

def canonical(poly,n):
    previous=None
    for t in poly:
        assert set(t)=={'coefficient','exponents'}
        e=t['exponents'];c=Q(t['coefficient'])
        assert len(e)==n and all(type(x) is int and x>=0 for x in e)
        assert previous is None or previous<e
        assert c and str(c)==t['coefficient'];previous=e

def symbolic():
    plan=seal('Planversiegelung.json');first=seal('Symbol_Erstversiegelung.json')
    a,b=read(ROOT/'Symbolregister.json'),read(ROOT/'audit_unabhaengig/Symbolregister.json')
    assert a['execution_status']==b['execution_status']=='PASS'
    assert a['plan_sha256']==b['plan_sha256']==plan and not a['failures'] and not b['failures']
    assert a['symbolic_constructions']==b['symbolic_constructions']==2
    assert set(a['families'])==set(b['families'])=={'N25','N26'}
    assert a['families']==b['families'],'complete symbolic payload mismatch'
    inputs=read(INPUT);families={}
    for n in (25,26):
        k=f'N{n}';f=a['families'][k]
        assert set(f)=={'N','variable_order','row_indices','row_labels','polynomials','identities','fixed_comparisons'}
        names=sorted(inputs['family_variable_maps'][k]['active_variable_to_source_slot'])
        assert f['N']==n and f['variable_order']==names and len(names)=={25:46,26:48}[n]
        assert f['row_indices']=={25:[12,13],26:[13,14]}[n] and f['row_labels']==['flow_y4','flow_y5']
        assert set(f['polynomials'])==LABELS and set(f['identities'])==IDENTITIES
        assert all(v is True for v in f['identities'].values())
        assert set(f['fixed_comparisons'])=={'B_equals_K','B_equals_negative_K'}
        assert all(type(v) is bool for v in f['fixed_comparisons'].values())
        for p in f['polynomials'].values():canonical(p,len(names))
        for p in ('T','B','E'):
            assert all(t['exponents'][names.index('y4')]==0 for t in f['polynomials'][p])
        assert all(t['exponents'][names.index('w4')]==0 for t in f['polynomials']['E'])
        for source in (a,b):
            m=source['monitors'][k]
            assert m['maximum_explicit_dictionary_monomials']<=200000 and m['limit_monomials']==200000
            assert m['limit_seconds']==240 and m['per_order_wall_limit_pass'] is True
        families[k]={'row_indices':f['row_indices'],'row_labels':f['row_labels'],
                     'variable_count':len(names),'polynomial_monomials':{p:len(ts) for p,ts in f['polynomials'].items()},
                     'coefficient_cells':sum(len(p) for p in f['polynomials'].values()),
                     'identities_checked':len(f['identities']),'fixed_comparisons':f['fixed_comparisons'],
                     'B_identically_zero':not f['polynomials']['B'],'E_identically_zero':not f['polynomials']['E']}
    return {'schema':'native_weight_difference_full_symbol_comparison_v0_1','execution_status':'PASS',
            'plan_sha256':plan,'first_symbol_seal_sha256':first,'families':families,
            'entire_family_payloads_equal':True,'differences':0,
            'compared_polynomial_coefficient_cells':sum(f['coefficient_cells'] for f in families.values()),
            'compared_identity_checks':sum(f['identities_checked'] for f in families.values()),
            'new_polynomial_constructions':0,'new_interval_evaluations':0}

def interval_fields(x):
    if isinstance(x,dict):return sum(interval_fields(v) for v in x.values())
    if isinstance(x,list):
        if len(x)==2 and all(isinstance(v,str) for v in x):
            try:a,b=map(Q,x)
            except (ValueError,ZeroDivisionError):pass
            else:
                assert a<=b and [str(a),str(b)]==x;return 1
        return sum(interval_fields(v) for v in x)
    return 0

def conclusion(B_zero,E_zero,Bi,Ei,source_ok=True,identities_ok=True):
    b0,b1=map(Q,Bi);e0,e1=map(Q,Ei)
    if not source_ok or not identities_ok or b0>b1 or e0>e1:return 'NOT_CERTIFIED'
    bz=b0==b1==0;ez=e0==e1==0
    bfree=b1<0 or b0>0;efree=e1<0 or e0>0
    if (B_zero and not bz) or (E_zero and not ez):return 'NOT_CERTIFIED'
    if (B_zero or bz) and efree:return 'NOT_CERTIFIED'
    if (E_zero or ez) and bfree:return 'WEIGHTS_EQUAL_ON_STATIONARY_SET'
    if efree:return 'WEIGHT_DIFFERENCE_NONZERO_ON_STATIONARY_SET'
    return 'UNDECIDED'

def integrate():
    plan=seal('Planversiegelung.json');symseal=seal('Symbolversiegelung.json');intseal=seal('Intervall_Erstversiegelung.json')
    a,b=read(ROOT/'Intervallregister.json'),read(ROOT/'audit_unabhaengig/Intervallregister.json')
    assert a['execution_status']==b['execution_status']=='PASS'
    assert a['plan_sha256']==b['plan_sha256']==plan
    assert a['symbol_seal_sha256']==b['symbol_seal_sha256']==symseal
    assert a['case_order']==b['case_order']==CASES and set(a['cases'])==set(CASES)
    assert a['cases']==b['cases'],'complete interval records mismatch'
    assert a['polynomial_interval_evaluations']==b['polynomial_interval_evaluations']==64
    for x in (a,b):
        assert x['new_boxes']==x['new_roots']==x['new_witnesses']==0
    sym=read(ROOT/'Symbolregister.json');inputs=read(INPUT)
    old_density=read(SRC/'quellen/dichte/Integrationsregister.json');old_rank=read(SRC/'Integrationsregister.json')
    source_audit=read(ROOT/'audit_quellen/Quellenaudit.json')
    assert source_audit['execution_status']=='PASS'
    assert not source_audit['blockers'] and source_audit['all_copied_source_files']==498
    assert source_audit['inherited_existence_cases']==source_audit['inherited_M_regular_cases']==source_audit['inherited_y4_equals_y5_cases']==32
    cases={};term_count=power_count=field_count=0
    for key in CASES:
        x=a['cases'][key];original=inputs['cases'][key];d=old_density['cases'][key];r=old_rank['cases'][key]
        n=original['n'];f=sym['families'][f'N{n}'];names=f['variable_order']
        assert x['N']==n and x['variable_order']==names
        assert x['source_final_state_sha256']==original['source_final_state_sha256']==d['source_final_state_sha256']==r['source_final_state_sha256']
        assert compact(original['final_state'])==x['source_final_state_sha256']
        assert compact(original['variable_intervals'])==x['variable_intervals_sha256']
        assert d['delta_conclusion']=='DELTA_ZERO_ON_STATIONARY_SET'
        assert d['inherited_existence_status']=='PASS'
        assert d['inherited_M_regularity_status']=='REGULAR_BY_EXACT_SCHUR_FACTORIZATION'
        assert r['rank_status']=='UPPER_BOUND_ONLY_EXACT_RANK_OPEN' and r['certified_exact_C_rank'] is None
        assert r['inherited_stationary_equality']=='DELTA_ZERO_ON_STATIONARY_SET'
        assert set(x['polynomials'])=={'B','E'}
        for label in ('B','E'):
            record=x['polynomials'][label];polynomial=f['polynomials'][label]
            assert len(record['term_records'])==len(polynomial)
            last=['0','0']
            for t,p in zip(record['term_records'],polynomial):
                assert t['coefficient']==p['coefficient'] and t['exponents']==p['exponents']
                assert t['sum_before']==last
                steps=[(v,e) for v,e in zip(names,p['exponents']) if e]
                assert [(s['variable'],s['exponent']) for s in t['power_steps']]==steps
                prod=[p['coefficient']]*2
                for s in t['power_steps']:
                    assert s['source_interval']==original['variable_intervals'][s['variable']]
                    assert s['product_before']==prod;prod=s['product_after']
                assert t['term_interval']==prod
                assert list(map(Q,t['sum_after']))==[Q(t['sum_before'][i])+Q(t['term_interval'][i]) for i in (0,1)]
                last=t['sum_after'];power_count+=len(t['power_steps'])
            assert record['interval']==last
            term_count+=len(record['term_records'])
        field_count+=interval_fields(x)
        Bi=x['polynomials']['B']['interval'];Ei=x['polynomials']['E']['interval']
        Bz=not f['polynomials']['B'];Ez=not f['polynomials']['E']
        status=conclusion(Bz,Ez,Bi,Ei)
        comparisons=f['fixed_comparisons'];K=d['K_interval']
        inherited_reference=None
        if comparisons['B_equals_K']:
            assert Bi==K;inherited_reference='B_EQUALS_INHERITED_K'
        if comparisons['B_equals_negative_K']:
            assert list(map(Q,Bi))==[-Q(K[1]),-Q(K[0])];inherited_reference='B_EQUALS_NEGATIVE_INHERITED_K'
        cases[key]={'source_final_state_sha256':x['source_final_state_sha256'],
                    'variable_intervals_sha256':x['variable_intervals_sha256'],
                    'inherited_existence_status':d['inherited_existence_status'],
                    'inherited_M_regularity_status':d['inherited_M_regularity_status'],
                    'inherited_y4_equals_y5':True,'B_interval':Bi,'E_interval':Ei,
                    'B_identically_zero':Bz,'E_identically_zero':Ez,
                    'B_zero_free':Q(Bi[1])<0 or Q(Bi[0])>0,
                    'inherited_K_reference':inherited_reference,
                    'weight_conclusion':status,'C_rank':None,'rank_status':'OPEN',
                    'new_C_rank_computation':False}
    assert term_count==a['term_interval_evaluations']==b['term_interval_evaluations']
    counts=Counter(c['weight_conclusion'] for c in cases.values())
    return {'schema':'native_weight_difference_integration_v0_1',
            'execution_status':'PASS' if counts['NOT_CERTIFIED']==0 else 'NOT_CERTIFIED',
            'plan_sha256':plan,'symbol_seal_sha256':symseal,'interval_first_seal_sha256':intseal,
            'case_order':CASES,'cases':cases,'differences':0,'entire_interval_case_payloads_equal':True,
            'compared_polynomial_interval_evaluations':64,'compared_term_records':term_count,
            'compared_power_steps':power_count,'compared_interval_field_occurrences':field_count,
            'compared_endpoint_occurrences':2*field_count,
            'summary':{'total_cases':32,'weights_equal_stationary':counts['WEIGHTS_EQUAL_ON_STATIONARY_SET'],
                       'weight_difference_nonzero_stationary':counts['WEIGHT_DIFFERENCE_NONZERO_ON_STATIONARY_SET'],
                       'undecided':counts['UNDECIDED'],'not_certified':counts['NOT_CERTIFIED'],
                       'stationary_C_ranks_open':32,'new_rank_computations':0},
            'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN',
            'physical_boundary_impulse':'NOT_DERIVED','physical_material_transfer':'NOT_DERIVED',
            'retarded_dynamics':'NOT_DERIVED','common_physical_initial_preparation':'NOT_PROVED',
            'common_image_overlap':'NOT_PROVED'}

def controls():
    tests=[(False,True,['-2','-1'],['0','0'],'WEIGHTS_EQUAL_ON_STATIONARY_SET'),
           (False,False,['1','2'],['0','0'],'WEIGHTS_EQUAL_ON_STATIONARY_SET'),
           (False,False,['-1','1'],['2','3'],'WEIGHT_DIFFERENCE_NONZERO_ON_STATIONARY_SET'),
           (False,False,['0','0'],['2','3'],'NOT_CERTIFIED'),
           (True,False,['0','0'],['2','3'],'NOT_CERTIFIED'),
           (True,True,['0','0'],['0','0'],'UNDECIDED'),
           (False,True,['-1','1'],['0','0'],'UNDECIDED'),
           (False,False,['1','2'],['-1','1'],'UNDECIDED'),
           (False,True,['1','2'],['-1','1'],'NOT_CERTIFIED'),
           (True,False,['1','2'],['-1','1'],'NOT_CERTIFIED')]
    for Bz,Ez,B,E,want in tests:assert conclusion(Bz,Ez,B,E)==want
    assert conclusion(False,True,['1','2'],['0','0'],source_ok=False)=='NOT_CERTIFIED'
    assert conclusion(False,True,['1','2'],['0','0'],identities_ok=False)=='NOT_CERTIFIED'
    return {'execution_status':'PASS','synthetic_controls':len(tests)+2,'scientific_evaluations':0}

def main():
    assert __debug__
    p=argparse.ArgumentParser();p.add_argument('phase',choices=['symbolic','intervals','controls'])
    p.add_argument('--output',type=Path,required=True);p.add_argument('--check',action='store_true');a=p.parse_args()
    if not a.check:assert not a.output.exists(),'exclusive output exists'
    value={'symbolic':symbolic,'intervals':integrate,'controls':controls}[a.phase]();data=encode(value)
    if a.check:assert a.output.read_bytes()==data,'comparison record differs'
    else:
        with a.output.open('xb') as f:f.write(data)
    print(json.dumps({'execution_status':value['execution_status'],'phase':a.phase,
                     'record_sha256':hashlib.sha256(data).hexdigest()},sort_keys=True))
    raise SystemExit(0 if value['execution_status']=='PASS' else 2)

if __name__=='__main__':main()
