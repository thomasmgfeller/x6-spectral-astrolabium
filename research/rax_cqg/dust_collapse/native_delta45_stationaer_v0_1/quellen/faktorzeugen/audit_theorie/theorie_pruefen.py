"""Separate result/theory audit: no factorization or box-polynomial evaluation.

The auditor seals its own code and all result inputs before its first run.
It checks already recorded coefficients, representations, interval statuses
and mathematical scope; it does not select a new witness or numerical case.
"""
from __future__ import annotations
import argparse
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction as Q
from hashlib import sha256
from math import gcd
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError('Active assertions are required')
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
SELF = 'audit_theorie/theorie_pruefen.py'
SEAL = 'audit_theorie/THEORIE_PRUEFSIEGEL.json'
OUTPUT = 'audit_theorie/Theorieregister.json'
SOURCE_COMMIT = '199cfd6da49e71d0f7cda11a4b8ad1e5b3cda8cf'
VARIABLES = ['W','y10','y11','y12','y14','y4','y5','y6','y7','y8','y9']
CASES = [f'N{n}_{s}_{m}' for n in (25,26) for s in ('heavy','light') for m in range(20,28)]
PINS = {
 'quellen/vorstudie/Anschlussvertrag.md':'1f6e9b0186ab8caf7ad16a0c4950e1597ef929d224b9ade44c16914c065afd81',
 'quellen/vorstudie/Abhaengigkeitsregister.json':'6cb60bd92b85f24e5f489f3f6665b2010592bf21f762155bd43b2dc9db6a8938',
 'quellen/vorstudie/Eingabenregister.json':'7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5',
 'quellen/vorstudie/Zeugen_Intervallregister.json':'0829ea43a735416f78ece70f4324d03328da9198ff008af9e2532a721a5fa952',
}
FILES = [SELF, 'Pruefplan.md', 'Planversiegelung.json',
 'Faktorisierungsregister.json', 'Faktorisierung_Erstversiegelung.json',
 'Faktorversiegelung.json', 'Faktor_Intervallregister.json',
 'audit_unabhaengig/Produktregister.json',
 'audit_unabhaengig/PRODUKT_ERSTVERSIEGELUNG.json',
 'audit_unabhaengig/Faktor_Intervallregister.json',
 'audit_unabhaengig/INTERVALL_ERSTVERSIEGELUNG.json', *PINS]


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2)+'\n').encode()


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def read(root, name):
    return json.loads((root/name).read_text())


def check_seal(root, name):
    seal=read(root,name)
    assert seal['files'] and isinstance(seal['files'],dict)
    for rel,wanted in seal['files'].items():
        p=Path(rel)
        assert not p.is_absolute() and '..' not in p.parts
        assert not (root/p).is_symlink() and digest(root/p)==wanted, (name,rel)
    return seal


def rational(s):
    assert isinstance(s,str)
    q=Q(s)
    assert str(q)==s
    return q


def poly(terms):
    out={}
    previous=None
    for term in terms:
        e=tuple(term['exponents'])
        assert len(e)==11 and all(type(x)is int and x>=0 for x in e)
        assert previous is None or previous<e
        previous=e
        c=rational(term['coefficient'])
        assert c and e not in out
        out[e]=c
    assert out
    return out


def old_poly(terms):
    out={}
    for term in terms:
        powers=dict(term['powers'])
        assert len(powers)==len(term['powers']) and set(powers)<=set(VARIABLES)
        e=tuple(powers.get(v,0) for v in VARIABLES)
        assert e not in out
        out[e]=rational(term['coefficient'])
    return out


def build(root):
    seal=check_seal(root,SEAL)
    assert seal['role']=='THEORY_RESULT_AUDIT_CODE_AND_INPUTS_BEFORE_FIRST_AUDIT'
    assert set(FILES)==set(seal['files'])
    for name,wanted in PINS.items():
        assert digest(root/name)==wanted
    for name in ('Planversiegelung.json','Faktorisierung_Erstversiegelung.json',
                 'Faktorversiegelung.json','audit_unabhaengig/PRODUKT_ERSTVERSIEGELUNG.json',
                 'audit_unabhaengig/INTERVALL_ERSTVERSIEGELUNG.json'):
        check_seal(root,name)
    fixed=read(root,'Faktorversiegelung.json')
    assert fixed['new_factor_interval_evaluations_at_seal']==0
    f=read(root,'Faktorisierungsregister.json')
    p=read(root,'audit_unabhaengig/Produktregister.json')
    a=read(root,'Faktor_Intervallregister.json')
    b=read(root,'audit_unabhaengig/Faktor_Intervallregister.json')
    old=read(root,'quellen/vorstudie/Abhaengigkeitsregister.json')
    inputs=read(root,'quellen/vorstudie/Eingabenregister.json')
    old_intervals=read(root,'quellen/vorstudie/Zeugen_Intervallregister.json')
    for record in (f,p,a,b):
        assert record['execution_status']=='PASS' and record['source_commit']==SOURCE_COMMIT
        assert record['source_pr']==469
    assert f['factorization_order']==['N25','N26']
    assert f['sympy_version']=='1.14.0' and f['ground_types']=='python' and f['sympy_use_cache']=='no'
    systems={}
    coefficient_cells=0
    linear_factors=0
    for label in ('N25','N26'):
        fam,proof,w=f['families'][label],p['families'][label],old['rank_witnesses'][label]
        assert fam['variables']==proof['variables']==VARIABLES
        assert fam['factors']==proof['factors'] and fam['gamma']==proof['gamma']
        assert rational(fam['gamma'])
        assert fam['exact_product_identity']==proof['exact_product_identity']=='PASS_ALL_COEFFICIENT_CELLS'
        assert fam['source_witness_polynomial_sha256']==w['witness_polynomial_sha256']
        assert sha256(encoded(w['witness_polynomial'])).hexdigest()==w['witness_polynomial_sha256']
        assert fam['selected_row_indices']==proof['selected_row_indices']==w['selected_row_indices']
        assert fam['selected_column_indices']==proof['selected_column_indices']==list(range(6))
        source=old_poly(w['witness_polynomial'])
        assert poly(fam['expanded_product'])==poly(proof['expanded_polynomial'])==source
        cells=proof['coefficient_cells']
        assert {tuple(c['exponents']) for c in cells}==set(source) and len(cells)==len(source)
        for cell in cells:
            assert cell['equal'] is True
            assert rational(cell['original_coefficient'])==rational(cell['product_coefficient'])==source[tuple(cell['exponents'])]
        coefficient_cells+=len(cells)
        keys=[]
        factor_info=[]
        coordinate_supports=[]
        total_degree=0
        for factor in fam['factors']:
            q=poly(factor['terms'])
            assert all(c.denominator==1 for c in q.values())
            content=0
            for c in q.values():content=gcd(content,abs(c.numerator))
            assert content==1 and q[max(q)]>0
            assert sha256(encoded(factor['terms'])).hexdigest()==factor['polynomial_sha256']
            degree=max(map(sum,q))
            assert degree==factor['total_degree']>0
            assert type(factor['multiplicity'])is int and factor['multiplicity']>0
            total_degree+=degree*factor['multiplicity']
            keys.append(tuple((e,int(q[e])) for e in sorted(q)))
            direct_linear_proof=degree==1
            linear_factors+=int(direct_linear_proof)
            support=[i for i in range(11) if any(e[i] for e in q)]
            coordinate_supports.append(support)
            factor_info.append({'id':factor['id'],'degree':degree,'multiplicity':factor['multiplicity'],
                'coordinate_support':[VARIABLES[i] for i in support],
                'primitive_integer_positive_lex_leading':'PASS',
                'irreducibility_basis':'DIRECT_TOTAL_DEGREE_ONE_ARGUMENT_OVER_Q' if direct_linear_proof else 'SYMPY_1_14_0_FACTOR_LIST_SOFTWARE_BASIS'})
        assert keys==sorted(keys) and len(set(keys))==len(keys) and total_degree==6
        flattened=[i for support in coordinate_supports for i in support]
        assert len(flattened)==len(set(flattened))==11
        assert all(z['degree']==z['multiplicity']==1 for z in factor_info)
        monitor=fam['resource_monitor']
        assert monitor['monitor_result']=='PASS_OBSERVED_CONTAINERS' and monitor['failure'] is None
        assert monitor['formal_global_peak_proof'] is False and monitor['ground_types']=='python'
        assert monitor['limit']==200000 and monitor['maximum_conservative_nonzero_scalar_leaves']<=200000
        assert monitor['events']['call']>0 and monitor['events']['return']>0
        assert 'sympy.polys.factortools' in monitor['modules']
        assert fam['time_limit_seconds']==240 and fam['top_level_factorization_calls']==1
        systems[label]={'gamma':fam['gamma'],'factors':factor_info,'coefficient_cells':len(cells),
            'same_original_minor':'PASS','canonical_primitive_norm':'PASS','recorded_full_product_identity':'PASS',
            'pairwise_disjoint_linear_factor_supports':'PASS',
            'exact_cartesian_range_theorem_applicable':True,
            'observed_resource_monitor':monitor,'time_limit_seconds':240,
            'formal_unobserved_peak_bound':'NOT_PROVED_NOT_CLAIMED'}
    assert a['case_order']==b['case_order']==inputs['case_order']==CASES
    cases={}
    width_ratios=[]
    common=['source_final_state_sha256','variable_intervals_sha256','source_witness_polynomial_sha256',
            'factor_intervals','gamma_interval','witness_interval','old_expanded_witness_interval',
            'old_expanded_witness_status','witness_status','rank_status','zero_free',
            'fixed_witness_identically_zero_on_box','certified_exact_rank','global_rank_upper_bound']
    for name in CASES:
        aa,bb=a['cases'][name],b['cases'][name]
        for field in common:assert aa[field]==bb[field],(name,field)
        assert aa['source_final_state_sha256']==inputs['cases'][name]['source_final_state_sha256']
        assert aa['old_expanded_witness_interval']==old_intervals['cases'][name]['witness_interval']
        lo,hi=map(rational,aa['witness_interval'])
        assert lo<=hi
        zero_free=lo>0 or hi<0
        exact_zero=lo==hi==0
        status='CERTIFIED_RANK_6' if zero_free else 'FIXED_WITNESS_IDENTICALLY_ZERO_ON_BOX' if exact_zero else 'OPEN'
        assert aa['witness_status']==status
        assert aa['rank_status']==('CERTIFIED_RANK_6' if zero_free else 'OPEN')
        assert aa['certified_exact_rank']==(6 if zero_free else None)
        assert aa['global_rank_upper_bound']==6 and aa['zero_free']==zero_free
        assert aa['fixed_witness_identically_zero_on_box']==exact_zero
        label=name.split('_')[0]
        slots=[tuple(inputs['cases'][name]['variable_to_state_slot'][v]) for v in VARIABLES]
        assert len(set(slots))==11, 'Formal factor variables alias source coordinates'
        assert len(aa['factor_intervals'])==len(f['families'][label]['factors'])
        for factor_record,canonical_factor in zip(aa['factor_intervals'],f['families'][label]['factors']):
            for field in ('id','polynomial_sha256','multiplicity'):
                assert factor_record[field]==canonical_factor[field]
        assert aa['factor_intervals'][-1]['product_after']==aa['witness_interval']
        zero_ids=[r['id'] for r in aa['factor_intervals'] if list(map(rational,r['factor_interval']))==[0,0]]
        containing_zero_ids=[]
        for factor_record in aa['factor_intervals']:
            left,right=map(rational,factor_record['factor_interval'])
            assert left<=right
            if left<=0<=right:containing_zero_ids.append(factor_record['id'])
        assert zero_free == (not containing_zero_ids)
        old_lo,old_hi=map(rational,aa['old_expanded_witness_interval'])
        assert old_lo<=lo<=hi<=old_hi and old_lo<old_hi
        ratio=(hi-lo)/(old_hi-old_lo)
        width_ratios.append(ratio)
        cases[name]={'recorded_interval':aa['witness_interval'],'witness_status':status,
            'rank_status':aa['rank_status'],'recorded_exactly_zero_factor_ids':zero_ids,
            'recorded_zero_containing_factor_ids':containing_zero_ids,
            'injective_factor_variable_to_state_slot_mapping':True,
            'exact_cartesian_box_image':True,
            'zero_exists_in_full_cartesian_box':not zero_free,
            'zero_at_certified_stationary_solution_proved':exact_zero,
            'same_witness_same_box_zero_free_enclosure_by_representation':
                'IMPOSSIBLE_BECAUSE_ZERO_IN_EXACT_IMAGE' if not zero_free else 'ALREADY_CERTIFIED',
            'factor_interval_subset_of_old_expanded_interval':True,
            'exact_width_ratio_to_old_expanded_interval':str(ratio),
            'source_final_state_sha256':aa['source_final_state_sha256']}
    return {'schema':'fixed_factor_theory_result_audit_v0_1','execution_status':'PASS',
        'source_commit':SOURCE_COMMIT,'source_pr':469,'audit_seal_sha256':digest(root/SEAL),
        'record_role':'POST_RESULT_LOGICAL_AND_RECORDED_DATA_AUDIT; NO_FACTORIZATION_OR_BOX_POLYNOMIAL_EVALUATION',
        'families':systems,'cases':cases,
        'summary':{'source_witnesses':2,'coefficient_cells_checked':coefficient_cells,
            'cases_checked':32,'direct_total_degree_one_irreducibility_arguments':linear_factors,
            'exact_cartesian_range_cases':len(cases),
            'boxes_proved_containing_witness_zero':sum(v['zero_exists_in_full_cartesian_box'] for v in cases.values()),
            'stationary_witness_zeros_proved':sum(v['zero_at_certified_stationary_solution_proved'] for v in cases.values()),
            'zero_containing_factor_id_counts':dict(sorted(Counter(k for v in cases.values() for k in v['recorded_zero_containing_factor_ids']).items())),
            'factor_interval_subset_of_old_expanded_interval_cases':len(cases),
            'exact_width_ratio_min':str(min(width_ratios)),
            'exact_width_ratio_max':str(max(width_ratios)),
            'witness_status_counts':dict(sorted(Counter(v['witness_status'] for v in cases.values()).items())),
            'rank_status_counts':dict(sorted(Counter(v['rank_status'] for v in cases.values()).items())),
            'new_factorizations':0,'new_box_polynomial_evaluations':0,'new_witness_selections':0},
        'logical_rules':{
            'normalization':'g=(s*H/L)*f; gamma includes every normalization scalar to its original multiplicity.',
            'product_identity':'Exact polynomial equality and inclusion-monotone rational interval operations imply enclosure on each unchanged box.',
            'exact_cartesian_range':'Affine factors depend on pairwise disjoint source coordinates. Each factor interval is exactly attainable; their interval Cartesian product is jointly attainable. Exact interval multiplication and gamma therefore give the complete witness image of the Cartesian state box.',
            'representation_limit':'If zero belongs to the exact Cartesian image, no sound whole-box enclosure of the same witness in another algebraically identical representation can exclude zero. This does not locate the zero on G=0 or decide another minor.',
            'linear_irreducibility':'A nonconstant total-degree-one polynomial over Q is irreducible since total degree is additive under nonzero products.',
            'zero_free':'A nonzero original 6x6 minor and six columns give rank C=6; inherited invertible M gives rank(Dq u)=rank C.',
            'exact_zero':'[0,0] proves only that the fixed witness vanishes everywhere on the box. Overall rank remains OPEN.',
            'contains_zero':'A nontrivial zero-containing enclosure proves neither a rank drop nor any particular cause of inconclusiveness.',
            'physical_scope':'Stationary mathematical map only; no physical degree count, retarded transfer, new boundary equation or physical initial rule.'},
        'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN',
        'physical_boundary_impulse':'NOT_DERIVED','physical_material_transfer':'NOT_DERIVED',
        'retarded_dynamics':'NOT_DERIVED','common_physical_initial_preparation':'NOT_PROVED',
        'common_image_overlap':'NOT_PROVED'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--package-root',type=Path,default=ROOT)
    modes=parser.add_mutually_exclusive_group()
    modes.add_argument('--seal',action='store_true')
    modes.add_argument('--write',action='store_true')
    modes.add_argument('--check',action='store_true')
    args=parser.parse_args()
    root=args.package_root.resolve()
    if args.seal or args.write:assert not (root/'SHA256SUMS').exists()
    if args.seal:
        assert not (root/SEAL).exists() and not (root/OUTPUT).exists()
        value={'role':'THEORY_RESULT_AUDIT_CODE_AND_INPUTS_BEFORE_FIRST_AUDIT',
            'created_at_utc':datetime.now(timezone.utc).isoformat(),
            'source_commit':SOURCE_COMMIT,'new_factorizations':0,'new_box_polynomial_evaluations':0,
            'files':{name:digest(root/name) for name in FILES}}
        (root/SEAL).write_bytes(encoded(value))
        print(json.dumps({'audit_preseal':'WRITTEN','scientific_calculations':0},sort_keys=True))
        return
    if args.write:assert not (root/OUTPUT).exists()
    value=build(root)
    data=encoded(value)
    if args.write:(root/OUTPUT).write_bytes(data)
    else:assert (root/OUTPUT).read_bytes()==data
    print(json.dumps({'execution_status':'PASS','output_sha256':sha256(data).hexdigest(),
        'summary':value['summary']},sort_keys=True))


if __name__=='__main__':main()
