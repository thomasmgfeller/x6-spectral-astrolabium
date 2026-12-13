"""Integrate exact mixed-map results with inherited regularity premises."""
from __future__ import annotations
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Active assertions are required.')
sys.dont_write_bytecode=True
from quellen_pruefen import verify,PLAN_SHA,SOURCE_COMMIT
ROOT=Path(__file__).resolve().parent


def encoded(value):
    return (json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()


def read(name):
    return json.loads((ROOT/name).read_text())


def build():
    source=verify();main=read('Gemischte_Karte_Register.json')
    independent=read('audit_unabhaengig/Unabhaengiges_Register.json')
    comparison=read('audit_unabhaengig/Vergleichsregister.json')
    theory=read('audit_theorie/Theorieregister.json')
    old=read('quellen/vorstudie/Integrationsregister.json')
    assert all(d['execution_status']=='PASS' for d in (main,independent,comparison,theory,old))
    assert main['families']==independent['families']
    assert comparison['families_sha256']==main['families_sha256']==sha256(encoded(main['families'])).hexdigest()
    assert comparison['counts']=={'matrix_records':30,'nonzero_polynomial_cells':1666,'polynomial_cells':7406,'rational_coefficient_terms':5535}
    assert main['plan_sha256']==theory['plan_sha256']==comparison['plan_sha256']==PLAN_SHA
    assert old['combined_rank_counts']=={'UNIFORM_RANK_FOUR':32,'OPEN':0}
    assert len(old['combined_cases'])==len(theory['inherited_regularity_premises'])==32
    cases={}
    for key,value in sorted(old['combined_cases'].items()):
        assert value['rank']==4
        assert theory['inherited_regularity_premises'][key]['inner_J']=='INHERITED_REGULAR'
        assert theory['inherited_regularity_premises'][key]['response_B']=='INHERITED_REGULAR'
        assert value['certificate']==theory['inherited_regularity_premises'][key]['source']
        cases[key]={'interior_J':'INHERITED_REGULAR','response_B':value['certificate'],
                    'mixed_Jacobian':'REGULAR_BY_EXACT_SCHUR_FACTORIZATION',
                    'local_chart':'FORMAL_LOCAL_IMPLICIT_CHART','new_numeric_solution':'NOT_RUN',
                    'new_finite_neighborhood_radius':'NOT_COMPUTED'}
    assert set(cases)=={f'N{n}_{family}_{m}' for n in (25,26) for family in ('heavy','light') for m in range(20,28)}
    assert main['check_counts']['mixed_equations']==66
    assert main['check_counts']['mixed_unknown_jacobian_entries']==2180
    assert sum(main['check_counts'][key] for key in ('mixed_e_jacobian_entries','mixed_c_jacobian_entries','mixed_pbar_jacobian_entries'))==1188
    assert main['check_counts']['early_weight_non_early_zero_entries']==theory['check_counts']['early_weight_non_early_derivative_zeros']==344
    assert theory['check_counts']['abstract_matrix_identities']==22
    for n in (25,26):
        f=main['families'][f'N{n}'];v=f['variables'];dim=32 if n==25 else 34
        assert len(v['unknowns'])==len(f['row_labels'])==dim
        assert len(v['inputs'])==18 and len(v['c'])==10
        assert v['unknowns']==v['z']+v['l']
        assert v['inputs']==v['e']+v['c']+v['pbar']
        assert v['c'][4:]==['w7','w8','w9','w10','tau','W']
    contract=(ROOT/'Anschlussvertrag.md').read_text()
    assert 'NEXT_CONTRACT_NOT_RUN' in contract
    input_names=['Gemischte_Karte_Register.json','audit_unabhaengig/Unabhaengiges_Register.json',
       'audit_unabhaengig/Vergleichsregister.json','audit_theorie/Theorieregister.json',
       'quellen/vorstudie/Integrationsregister.json','Anschlussvertrag.md']
    return {'schema':'mixed_boundary_map_integration_v0_1','execution_status':'PASS',
      'completed_contract':'SYMBOLIC_MIXED_BOUNDARY_MAP_COMPLETED',
      'source_commit':SOURCE_COMMIT,'source_pr':467,'source_integrity':source,
      'plan_sha256':PLAN_SHA,'summaries':main['summaries'],
      'symbolic_systems':2,'actual_equations':66,'mixed_unknown_jacobian_entries':2180,
      'mixed_input_jacobian_entries':1188,'preserved_full_hessian_entries':4420,
      'independent_exact_comparison':comparison['counts'],
      'independent_families_sha256':comparison['families_sha256'],
      'theory_abstract_matrix_identities':22,
      'early_weight_derivative_counts':{'active_action_arguments':344,'including_pbar_arguments':376},
      'inherited_stationary_cases':32,'locally_regular_mixed_charts':32,
      'inherited_rank_certificate_counts':{'original_determinant_intervals':24,'fixed_block_norm':8},
      'case_register':cases,'data_balance':theory['data_balance'],
      'map':'(e,c,pbar) -> (z,l), local implicit parameterization of the same stationary relation',
      'identities':{'Jacobian':'[[J,F_l],[H_ez/38,H_el/38]]',
        'J':'L*H_zz','direct_H_el':'EXACT_ZERO','B':'(H_el-H_ez*inverse(J)*F_l)/38',
        'determinant':'det(G_u)=det(J)*det(B)',
        'l_pbar':'inverse(B)','z_pbar':'-inverse(J)*F_l*inverse(B)',
        'R_II':'(H_ee-H_ez*inverse(J)*F_e)/38','l_e':'-inverse(B)*R_II'},
      'new_parameter_points':0,'new_root_searches':0,'new_response_intervals':0,'new_image_cuts':0,
      'new_numeric_scales':0,'old_source_bytes_changed':0,
      'finite_inverse_neighborhood':'NOT_CERTIFIED','global_inverse':'NOT_PROVED',
      'common_image_overlap':'NOT_PROVED','physical_boundary_impulse':'NOT_DERIVED',
      'physical_material_transfer':'NOT_DERIVED','retarded_dynamics':'NOT_DERIVED',
      'common_physical_initial_preparation':'NOT_PROVED','P3':'HOLD',
      'pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN',
      'next_contract':'NEXT_CONTRACT_NOT_RUN',
      'input_sha256':{name:sha256((ROOT/name).read_bytes()).hexdigest() for name in input_names},
      'scope':'Formal local fixed-stratum stationary mathematics on inherited archived_pairs cases; no new physical initial-value principle or expanded parameter window.'}


def main():
    p=argparse.ArgumentParser(description=__doc__);g=p.add_mutually_exclusive_group()
    g.add_argument('--write',action='store_true');g.add_argument('--check',action='store_true');a=p.parse_args()
    if a.write:assert not (ROOT/'SHA256SUMS').exists()
    value=build();raw=encoded(value);path=ROOT/'Integrationsregister.json'
    if a.write:path.write_bytes(raw)
    else:assert path.read_bytes()==raw,'Integration record differs'
    print(json.dumps({'execution_status':'PASS','systems':2,'equations':66,'local_charts':32,
      'polynomial_cells_compared':7406,'P3':'HOLD','integration_sha256':sha256(raw).hexdigest()},sort_keys=True))


if __name__=='__main__':main()
