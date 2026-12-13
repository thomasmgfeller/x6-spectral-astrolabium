"""Integrate the fixed response computation and independently derived records.

No new response case, matrix inverse, parameter point or Neumann term is used.
Determinants are replayed from the stored final blocks. The width diagnosis is
explicitly post-result descriptive analysis of existing intervals only.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Active assertions are required; do not use Python -O.')
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
PIN = 'c33e9d85711ee13654dcc49cbf4957b2d3f1df43'
PLAN = '318099ba239af992ecaca7f957e287261664759b90bc923dcfb66081fcf4f257'
ARITHMETIC = '08d694af1a467b2db2564347fcf9873523aee32e122c635a0a165772c9fd2792'
GRID = 2**256
ROWS = ['y0','y1','y2','y3']
COLS = ['y7','y8','y9','y10','w7','w8','w9','w10','tau','W']
BOUNDARY = ROWS+['w0','w1','w2','w3']+COLS
FILES = {
    'theory':'audit_theorie/Theorieregister.json',
    'numeric':'audit_intervalle/Antwortregister.json',
    'numeric_summary':'audit_intervalle/SUMMARY.json',
    'independent':'audit_unabhaengig/Unabhaengiges_Register.json',
    'independent_summary':'audit_unabhaengig/SUMMARY.json',
}


def read(name):
    return json.loads((ROOT/name).read_text(encoding='utf-8'))


def digest(name):
    return sha256((ROOT/name).read_bytes()).hexdigest()


def jhash(value):
    return sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def interval(value):
    assert isinstance(value,list) and len(value)==2
    a,b = map(F,value)
    assert a<=b
    return a,b


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def multiply(a,b):
    values = [x*y for x in a for y in b]
    return min(values),max(values)


def determinant(matrix):
    value=(F(0),F(0))
    for perm in permutations(range(4)):
        term=(F(1),F(1))
        for i,j in enumerate(perm):
            term=multiply(term,matrix[i][j])
        inversions=sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
        if inversions%2:
            term=(-term[1],-term[0])
        value=add(value,term)
    return value


def ceil_grid(value):
    return F(-((-value.numerator*GRID)//value.denominator),GRID)


def decimal(value,digits=24,up=False):
    value=F(value); scale=10**digits
    k=-((-value.numerator*scale)//value.denominator) if up else value.numerator*scale//value.denominator
    rounded=F(k,scale)
    assert rounded>=value if up else rounded<=value
    sign='-' if k<0 else ''; k=abs(k)
    return sign+str(k//scale)+'.'+str(k%scale).zfill(digits)


def supabs(value):
    a,b=interval(value)
    return max(abs(a),abs(b))


def locator(value):
    name,separator,pointer=value.partition('#')
    assert separator and pointer.startswith('/')
    path=(ROOT/name).resolve()
    assert ROOT in path.parents and path.is_file(),value
    found=read(name)
    for part in pointer[1:].split('/'):
        part=part.replace('~1','/').replace('~0','~')
        found=found[int(part)] if isinstance(found,list) else found[part]
    return found


def build():
    assert digest('Pruefplan.md')==PLAN
    assert digest('Implementationsfestlegung.md')==ARITHMETIC
    source=read('Quellen.json')
    assert source['source_publication_commit']==PIN and source['source_file_count']==102
    for row in source['source_files']:
        raw=(ROOT/row['path']).read_bytes()
        assert len(raw)==row['bytes'] and sha256(raw).hexdigest()==row['sha256']
    data={key:read(value) for key,value in FILES.items()}
    t,n,s,a,u=(data[key] for key in ('theory','numeric','numeric_summary','independent','independent_summary'))
    assert t['execution_status']=='PASS'
    assert t['status']=='PASS_FULL_HESSIAN_RESIDUAL_MAP_SCHUR_AND_NORM_CERTIFICATES'
    assert t['source_commit']==n['source_commit']==a['source_commit']==PIN
    assert t['plan_sha256']==n['plan_sha256']==a['plan_sha256']==PLAN
    assert t['arithmetic_addendum_sha256']==n['implementation_sha256']==a['implementation_freeze_sha256']==ARITHMETIC
    assert n['summary']==s
    assert n['rows']==a['rows']==t['target_rows']==ROWS
    assert n['columns']==a['columns']==t['target_columns']==COLS
    assert n['boundary_order']==t['boundary_argument_order']==BOUNDARY
    assert a['grid_bits']==s['rounding_bits']==256
    for value in (t,s,a,u):
        assert value['P3']=='HOLD' and value['pilot_radii']=='8 NOT_RUN' and value['P3_checkpoints']=='60 NOT_RUN'
    cross=u['cross_checks']
    assert cross['status']=='PASS'
    assert cross['numeric_register_sha256']==digest(FILES['numeric'])
    assert cross['theory_register_sha256']==digest(FILES['theory'])
    assert cross['independent_register_sha256']==digest(FILES['independent'])
    assert u['negative_controls']==a['structural_checks']['negative_controls']
    assert set(u['negative_controls'])=={'N25','N26'}
    assert all(len(x)==4 and all(x.values()) for x in u['negative_controls'].values())
    names={f'N{order}_{family}_{power}' for order in (25,26) for family in ('heavy','light') for power in range(20,28)}
    assert set(n['cases'])==set(a['cases'])==names
    old=read('quellen/vorstudie/audit_intervalle/Intervallregister.json')['cases']
    original=read('quellen/vorstudie/quellen/vorstudie/audit_herkunft/Zertifikatsregister.json')['replayed_archived_certificates']
    counts=Counter(); signs=Counter(); records=[]; margins=[]; diagnostics=[]
    component_count=matrix_count=term_count=jacobian_count=0
    for name in sorted(names):
        c=n['cases'][name]; d=a['cases'][name]; oc=old[name]; cert=original[name]
        family=t['families']['N'+str(c['n'])]
        assert c['free_coordinate_order']==cert['variable_order']
        assert [kind+str(site) for kind,site in c['free_coordinate_order']]==d['free_order']==family['original_variable_order']
        dim=28 if c['n']==25 else 30
        assert len(c['free_coordinate_order'])==family['free_dimension']==dim
        assert c['free_clock_sites']==family['free_clock_sites']==cert['free_clock_sites']
        assert c['free_weight_sites']==family['free_weight_sites']==cert['free_weight_sites']
        assert family['fixed_null_weight_sites']==[15,17,20,22]
        assert family['tau_and_y7_are_independent_arguments'] and family['zero_weight_clocks_remain_free']
        expected_boundary_coordinates=[[kind,site] for kind,sites in [('y',range(4)),('w',range(4)),('y',range(7,11)),('w',range(7,11))] for site in sites]+[['y',c['n']-1],['w',c['n']-1]]
        assert c['boundary_coordinate_order']==expected_boundary_coordinates
        assert all(site in c['free_clock_sites'] for site in (15,17,20,22))
        assert c['additional_image_steps']==c['new_parameter_points']==c['new_roots']==0
        assert c['neumann_terms']==9 and c['neumann_max_power']==8 and c['rounding_bits']==256
        assert c['minor_row_labels']==ROWS and c['minor_column_labels']==COLS[:4] and len(c['minor_leibniz_terms'])==24
        assert [entry['permutation'] for entry in c['minor_leibniz_terms']]==[list(p) for p in permutations(range(4))]
        assert c['original_q']==d['original_q']==cert['contraction_upper']==oc['original_contraction_upper']
        q=F(c['original_q']); assert 0<=q<1
        assert F(c['original_selfmap_upper'])==F(cert['image_upper'])<1
        assert list(map(F,c['original_radii_D']))==list(map(F,d['original_D']))==list(map(F,cert['original_radii']))
        assert all(F(x)>0 for x in c['original_radii_D'])
        assert c['stored_centre']==cert['stored_centre']
        assert c['original_preconditioner_sha256']==d['original_preconditioner_sha256']==jhash(cert['rational_preconditioner'])
        assert locator(c['original_preconditioner_source'])==cert['rational_preconditioner']
        assert F(locator(c['q_source']))==q
        assert c['source_final_state_sha256']==jhash(oc['final_state'])
        assert c['source_case_sha256']==jhash(oc)
        assert c['response_bounds']==d['response_bounds']
        assert c['epsilon_grid_upper']==d['epsilon_bounds']
        assert c['minor_bounds']==d['minor_bounds']
        matrix_names={'B0':'B0','C':'C','M':'M','V':'V','core_K':'core',
                      'rounded_C_times_sum':'CS8','sum_T0_through_T8':'S8'}
        assert set(c['matrix_sha256'])==set(matrix_names)
        assert set(d['matrix_sha256'])==set(matrix_names.values())
        assert all(c['matrix_sha256'][key]==d['matrix_sha256'][other] for key,other in matrix_names.items())
        assert c['neumann_term_sha256']==d['nine_term_sha256'] and len(c['neumann_term_sha256'])==9
        assert c['neumann_remainder_norm']==d['neumann_remainder_norm']
        assert F(c['neumann_remainder_norm'])==q**9/(1-q)
        assert c['C_row_l1_upper']==d['rounded_C_row_norms']
        assert c['V_column_linf_upper']==d['rounded_V_column_norms']
        for key,field in [('C','rounded_C'),('V','rounded_V'),('B0','rounded_B0'),('core_K','core_bounds')]:
            assert c['matrix_sha256'][key]==jhash(c[field]),(name,key)
        cnorm=[sum((supabs(x) for x in row),F(0)) for row in c['rounded_C']]
        vnorm=[max(supabs(row[j]) for row in c['rounded_V']) for j in range(10)]
        assert cnorm==list(map(F,c['C_row_l1_upper']))
        assert vnorm==list(map(F,c['V_column_linf_upper']))
        assert all(interval(x)==(F(0),F(0)) for row in c['rounded_B0'] for x in row)
        assert c['residual_hessian_interval_entry_matches']==d['original_J_to_Hzz_interval_entries']==dim**2
        assert F(c['actual_M_interval_norm_upper'])==F(d['actual_M_interval_norm_upper'])
        assert F(c['rounded_M_interval_norm_upper'])==F(d['rounded_M_interval_norm_upper'])
        assert 0<=F(c['actual_M_interval_norm_upper'])<=q
        assert F(c['actual_M_interval_norm_upper'])<=F(c['rounded_M_interval_norm_upper'])
        assert len(c['response_bounds'])==4 and all(len(row)==10 for row in c['response_bounds'])
        rest=F(c['neumann_remainder_norm']); response=[]
        for i in range(4):
            row=[]
            for j in range(10):
                exact=cnorm[i]*rest*vnorm[j]/38
                assert exact==F(c['epsilon_exact_before_rounding'][i][j])
                eps=ceil_grid(exact)
                assert eps==F(c['epsilon_grid_upper'][i][j])
                core=interval(c['core_bounds'][i][j]); value=interval(c['response_bounds'][i][j])
                assert value==(core[0]-eps,core[1]+eps)
                assert all((x*GRID).denominator==1 for x in value)
                assert c['response_decimal_outer_24'][i][j]==[decimal(value[0]),decimal(value[1],up=True)]
                row.append(value); component_count+=1
            response.append(row)
        det=determinant([row[:4] for row in response])
        assert det==interval(c['minor_bounds'])
        status='UNIFORM_RANK_FOUR' if det[0]>0 or det[1]<0 else 'OPEN'
        sign='POSITIVE' if det[0]>0 else 'NEGATIVE' if det[1]<0 else 'UNRESOLVED'
        assert status==c['minor_status']==d['minor_status']
        assert sign==c['minor_sign']
        outer=[decimal(det[0]),decimal(det[1],up=True)]
        assert outer==c['minor_decimal_outer_24']
        counts[status]+=1; signs[sign]+=1
        if status=='UNIFORM_RANK_FOUR':
            margin=det[0] if det[0]>0 else -det[1]
            margins.append((margin,name))
        else:
            margin=None
            for i in range(4):
                for j in range(4):
                    core=interval(c['core_bounds'][i][j]); width=core[1]-core[0]
                    twice=2*F(c['epsilon_grid_upper'][i][j])
                    assert width>twice>0
                    diagnostics.append({'case':name,'row':ROWS[i],'column':COLS[j],
                                        'core_width':width,'twice_eps':twice,
                                        'core_to_tail_ratio':width/twice,
                                        'tail_fraction_of_complete_width':twice/(width+twice)})
        records.append({'case':name,'order':c['n'],'family':c['family'],'m':c['power'],
                        'W':str(F(1,2**c['power'])),'minor_interval_exact':[str(x) for x in det],
                        'minor_interval_outer_decimal_24':outer,'minor_status':status,'minor_sign':sign,
                        'certified_distance_from_zero_exact':str(margin) if margin is not None else None,
                        'certified_distance_from_zero_lower_decimal_24':decimal(margin) if margin is not None else None,
                        'original_q':str(q)})
        matrix_count+=7;term_count+=9;jacobian_count+=dim**2
    expected_open=sorted(f'N{order}_{family}_{power}' for order in (25,26) for family in ('heavy','light') for power in (20,21))
    assert sorted(row['case'] for row in records if row['minor_status']=='OPEN')==expected_open==u['open_cases']
    assert dict(counts)==s['minor_status_counts']==a['counts']['minor_statuses']==u['counts']['minor_statuses']
    assert dict(counts)=={'OPEN':8,'UNIFORM_RANK_FOUR':24}
    assert dict(signs)==s['minor_sign_counts']=={'NEGATIVE':12,'POSITIVE':12,'UNRESOLVED':8}
    assert component_count==cross['exact_matches']['response_intervals']==1280
    assert term_count==cross['exact_matches']['neumann_term_hashes']==288
    assert matrix_count==cross['exact_matches']['matrix_hashes']==224
    assert jacobian_count==s['hessian_residual_interval_matches']==26944
    assert cross['exact_matches']['fixed_minor_determinants']==32
    assert cross['exact_matches']['epsilon_bounds']==1280 and cross['exact_matches']['tail_norms']==32
    assert cross['exact_matches']['formal_hessian_block_entries']==t['check_counts']['full_hessian_symmetry_entries']==4420
    assert cross['exact_matches']['formal_residual_jacobian_entries']==1684
    assert cross['exact_matches']['formal_boundary_residual_derivatives']==1044
    assert t['check_counts']['early_weight_late_terminal_zero_entries']==80
    assert t['check_counts']['target_direct_Hbb_zero_entries']==80
    assert u['counts']['replayed_image_steps']==160
    assert len(diagnostics)==128
    max_share=max(diagnostics,key=lambda row:row['tail_fraction_of_complete_width'])
    min_ratio=min(diagnostics,key=lambda row:row['core_to_tail_ratio'])
    minimum,minimum_case=min(margins)
    width_analysis={
        'classification':'POST_RESULT_DESCRIPTIVE_ANALYSIS_OF_EXISTING_BOUNDS_ONLY',
        'existing_minor_entries':len(diagnostics),'new_response_or_determinant_evaluations':0,
        'maximum_tail_share_exact':str(max_share['tail_fraction_of_complete_width']),
        'maximum_tail_share_upper_decimal_18':decimal(max_share['tail_fraction_of_complete_width'],18,up=True),
        'maximum_tail_share_upper_percent_decimal_12':decimal(100*max_share['tail_fraction_of_complete_width'],12,up=True),
        'maximum_share_location':{k:max_share[k] for k in ('case','row','column')},
        'minimum_core_to_tail_ratio_exact':str(min_ratio['core_to_tail_ratio']),
        'minimum_core_to_tail_ratio_lower_decimal_6':decimal(min_ratio['core_to_tail_ratio'],6),
        'meaning':'The stored Neumann-tail contribution is a small fraction of each stored minor-entry width. This is not a proof that no near-threshold determinant decision could change.',
        'next_method_executed':False,
    }
    return {
        'schema':'boundary_response_integrated_v0_1','execution_status':'PASS',
        'source_publication_commit':PIN,'source_pr':465,'plan_sha256':PLAN,'arithmetic_sha256':ARITHMETIC,
        'input_register_sha256':{key:digest(path) for key,path in FILES.items()},
        'counts':{'cases':32,'response_intervals':1280,'fixed_minors':32,'neumann_terms_per_case':9,
                  'neumann_term_hashes_matched':288,'matrix_hashes_matched':224,'epsilon_bounds_matched':1280,
                  'original_J_Hzz_interval_entries':26944,'formal_hessian_block_entries':4420,
                  'formal_original_J_entries':1684,'formal_boundary_J_entries':1044,
                  'early_weight_late_terminal_zero_entries':80,'direct_target_Hbb_zero_entries':80,
                  'original_certificates_replayed':32,'prior_image_steps_replayed':160,
                  'new_image_steps':0,'new_roots':0,'new_parameter_points':0,'source_files':102,
                  'negative_control_types':4,'negative_control_checks':8},
        'rows':ROWS,'columns':COLS,'minor_status_counts':dict(counts),'minor_sign_counts':dict(signs),
        'case_results':records,'open_cases':expected_open,
        'minimum_certified_minor_separation':{'case':minimum_case,'exact_lower_bound':str(minimum),
                                             'lower_decimal_24':decimal(minimum),
                                             'normalization':'det of the fixed 4x4 block of R=Hessian(Q_on)/38; native determinant divided by s^8'},
        'width_diagnosis':width_analysis,'negative_controls':u['negative_controls'],
        'scope':'Every original held parameter tuple in each named certified archived_pairs box; derivatives are of the formal local stationary extension and do not enlarge singleton admissible domains.',
        'normalization':t['normalization'],
        'reciprocity':'R_LI=transpose(R_IL) as an exact stationary Hessian identity. No signal propagator or physical causality claim.',
        'physical_boundary_impulse':'NOT_DERIVED','physical_material_transfer':'NOT_DERIVED',
        'common_physical_initial_preparation':'NOT_PROVED','retarded_dynamics':'NOT_DERIVED',
        'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN','next_contract':'NEXT_CONTRACT_NOT_RUN',
    }


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--write',action='store_true');group.add_argument('--check',action='store_true')
    args=parser.parse_args(); value=build()
    raw=(json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    target=ROOT/'Integrationsregister.json'
    if args.write:
        assert not (ROOT/'SHA256SUMS').exists(),'Do not mutate a sealed package'
        target.write_bytes(raw)
    else:
        assert target.read_bytes()==raw,'Integrated record differs'
    print(json.dumps({'execution_status':value['execution_status'],'counts':value['counts'],
                      'minor_status_counts':value['minor_status_counts'],
                      'maximum_tail_share_percent_upper':value['width_diagnosis']['maximum_tail_share_upper_percent_decimal_12'],
                      'minimum_minor_bound':value['minimum_certified_minor_separation']['lower_decimal_24'],
                      'P3':value['P3']},ensure_ascii=False,sort_keys=True))


if __name__=='__main__':
    main()
