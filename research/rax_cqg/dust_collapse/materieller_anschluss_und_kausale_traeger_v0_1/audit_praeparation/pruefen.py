"""Exact archived-preparation compatibility and canonical covariance resources.

No old study files are changed.  The only write in normal execution is this
audit's own deterministic result register; --check is read-only.
"""
from fractions import Fraction as F
from hashlib import sha1, sha256
from pathlib import Path
import argparse
import ast
import gzip
import json

ROOT=Path(__file__).resolve().parent
COEFF=(1,-9,16,-8)


def origins():
    provenance=json.loads((ROOT/'Herkunft.json').read_text())
    for item in provenance['files']:
        raw=(ROOT/item['local']).read_bytes()
        assert len(raw)==item['bytes']
        assert sha256(raw).hexdigest()==item['sha256']
        assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==item['git_blob']
    return {'commit':provenance['commit'],'original_files':len(provenance['files']),
            'provenance_sha256':sha256((ROOT/'Herkunft.json').read_bytes()).hexdigest()}


def interval(value):
    lo,hi=map(F,value)
    assert lo<=hi
    return lo,hi


def intersect(values):
    low=max(v[0] for v in values);high=min(v[1] for v in values)
    return [str(low),str(high)] if low<=high else None


def largest_ideal(allowed,order):
    # A vertex can belong to an ideal inside allowed exactly when its entire
    # principal past does.  Transitivity is checked before this function is used.
    result={i for i in allowed if {a for a,b in order if b==i}<=allowed}
    assert all(a in result for a,b in order if b in result)
    assert result<=allowed
    for i in allowed-result:
        assert any(a not in allowed for a,b in order if b==i)
    return sorted(result)


def interval_audit(snapshot):
    states=snapshot['states'];order=set(map(tuple,snapshot['old_orders']['23']))
    assert all((a,d) in order for a,b in order for c,d in order if b==c)
    for n in (25,26):
        extended=set(map(tuple,snapshot['old_orders'][str(n)]))
        assert {(a,b) for a,b in extended if a<23 and b<23}==order
        assert not any(a>=23 and b<23 for a,b in extended)
    comparisons={};groups={};checked=0;disjoint_count=0
    for mass in ('heavy','light'):
        base=states['N23_'+mass]
        selected={name:v for name,v in states.items() if name.split('_')[1]==mass}
        assert len(selected)==17
        for name,new in selected.items():
            if new['n']==23:
                continue
            entries=[];incompatible=set();compatible=set(range(23))
            for field in ('y','w'):
                for i in range(23):
                    a=interval(base[field][i]);b=interval(new[field][i]);checked+=1
                    overlap=intersect([a,b])
                    classification=('IDENTICAL_POINT_VALUE' if a==b and a[0]==a[1] else
                                    'IDENTICAL_ENCLOSURE_ONLY' if a==b else
                                    'OVERLAPPING_ENCLOSURES_ONLY' if overlap is not None else
                                    'DISJOINT')
                    row={'field':field,'site':i,'N23':list(map(str,a)),
                         'continuation':list(map(str,b)),'classification':classification,
                         'intersection':overlap}
                    if overlap is None:
                        incompatible.add(i);compatible.discard(i);disjoint_count+=1
                        if a[1]<b[0]:
                            row['order']='N23_upper < continuation_lower';gap=b[0]-a[1]
                        else:
                            assert b[1]<a[0]
                            row['order']='continuation_upper < N23_lower';gap=a[0]-b[1]
                        assert gap>0
                        row['strict_positive_gap']=str(gap)
                    entries.append(row)
            allowed=largest_ideal(compatible,order)
            witnesses={}
            for i in set(range(23))-set(allowed):
                bad=next(j for j in sorted(incompatible) if j==i or (j,i) in order)
                fields=[e['field'] for e in entries if e['site']==bad and e['classification']=='DISJOINT']
                witnesses[str(i)]={'incompatible_ancestor_or_self':bad,'disjoint_fields':fields}
            comparisons[name]={'reference':'N23_'+mass,'coordinates':entries,
                              'maximal_not_excluded_initial_ideal':allowed,
                              'maximality_witnesses':witnesses,
                              'existence_of_common_exact_preparation':'NOT_PROVED'}
        field_data={}
        for field in ('y','w'):
            rows={}
            for i in range(23):
                values=[interval(v[field][i]) for v in selected.values()]
                rows[str(i)]={'joint_intersection':intersect(values),
                              'identical_enclosures':len(set(values))==1,
                              'identical_point_value':len(set(values))==1 and values[0][0]==values[0][1],
                              'range_of_lower_endpoints':[str(min(x[0] for x in values)),str(max(x[0] for x in values))],
                              'range_of_upper_endpoints':[str(min(x[1] for x in values)),str(max(x[1] for x in values))]}
            field_data[field]=rows
        possible={i for i in range(23) if all(field_data[f][str(i)]['joint_intersection'] is not None for f in ('y','w'))}
        points={i for i in range(23) if all(field_data[f][str(i)]['identical_point_value'] for f in ('y','w'))}
        disjoint_sites={field:sorted(set.intersection(*(
            {e['site'] for e in c['coordinates'] if e['field']==field and e['classification']=='DISJOINT'}
            for name,c in comparisons.items() if name.split('_')[1]==mass))) for field in ('y','w')}
        assert disjoint_sites=={'y':[15,16,17,18,19,20,21,22],'w':[4,5,6,16,18,19,21]}
        assert largest_ideal(possible,order)==[0,1,2,3]
        clock_anchors={str(i):str(interval(base['y'][i])[0]) for i in range(23)
                       if field_data['y'][str(i)]['identical_point_value']}
        selected_anchors=(2,7) if mass=='heavy' else (0,1)
        x,y=(F(clock_anchors[str(i)]) for i in selected_anchors)
        assert x!=y
        affine_slope=(y-x)/(y-x);affine_shift=x-affine_slope*x
        assert affine_slope==1 and affine_shift==0
        assert all(interval(v['w'][0])==(F(1,8),F(1,8)) for v in selected.values())
        groups[mass]={'states':list(selected),'site_classification':field_data,
                      'disjoint_against_N23_in_every_continuation':disjoint_sites,
                      'coordinatewise_compatible_sites':sorted(possible),
                      'maximal_not_excluded_initial_ideal':largest_ideal(possible,order),
                      'identical_point_sites_for_both_y_and_w':sorted(points),
                      'largest_ideal_certified_by_identical_point_values':largest_ideal(points,order),
                      'held_singleton_clock_anchors':clock_anchors,
                      'calibration_preserving_affine_clock_map':{
                          'anchor_sites':list(selected_anchors),
                          'slope':str(affine_slope),'shift':str(affine_shift),
                          'anchor_scope':'heavy uses past v2 and future boundary v7; light uses two past anchors v0,v1',
                          'other_branch_dependent_clock_gauges':'NOT_TESTED; no gauge fit performed'},
                      'held_weight_anchor_w0':'1/8',
                      'uniform_weight_rescaling_preserving_w0':'1',
                      'initial_value_solution_existence':'NOT_PROVED'}
    assert checked==32*23*2 and disjoint_count==32*15
    return {'state_count':len(states),'same_mass_comparisons':len(comparisons),
            'interval_coordinate_comparisons':checked,'strict_disjointness_certificates':disjoint_count,
            'old_order_restriction_identical':True,'old_N23_nodes_form_downset':True,
            'scope_from_original_snapshot':snapshot['scope'],
            'abstract_seven_prefix_native_T_w_data':'UNSPECIFIED; the seven fixed scalar zeros are not native matter records',
            'raw_clock_coordinate':'y; common positive normalization T=sqrt(2/(19*a))*y preserves each disjointness certificate',
            'calibration_scope':'Fixed archived normalization and held boundary calibration; not a universal claim after arbitrary branch-dependent unit/gauge changes.',
            'groups':groups,'comparisons':comparisons}


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]


def product(left,right):
    columns=transpose(right)
    return [[sum(x*y for x,y in zip(row,col)) for col in columns] for row in left]


def det(matrix):
    # Fraction-free elimination, independent of the old solvers.
    a=[row.copy() for row in matrix];previous=1;sign=1
    for k in range(len(a)-1):
        pivot=next((i for i in range(k,len(a)) if a[i][k]),None)
        if pivot is None:return 0
        if pivot!=k:a[k],a[pivot]=a[pivot],a[k];sign=-sign
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                a[i][j],rest=divmod(a[i][j]*a[k][k]-a[i][k]*a[k][j],previous)
                assert rest==0
            a[i][k]=0
        previous=a[k][k]
    return sign*a[-1][-1]


def gram(matrix,weights):
    return [[sum(x*y*w for x,y,w in zip(a,b,weights)) for b in matrix] for a in matrix]


def append_probe_block(field,probe_diagonal):
    n=len(field)
    out=[[*row,0,0] for row in field]+[[0]*(n+2) for _ in range(2)]
    out[n][n]=out[n+1][n+1]=probe_diagonal
    return out


def n19_declared_variances():
    source=(ROOT/'quellen/N19_Feldkraft.py').read_text()
    definition=next(node for node in ast.parse(source).body if isinstance(node,ast.FunctionDef) and node.name=='magnitude')
    scope={'F':F,'SOURCE':'A','POINTER':'D'}
    exec(compile(ast.Module(body=[definition],type_ignores=[]),'<pinned N19 magnitude function>','exec'),scope)
    values={kind:{var:str(scope['magnitude'](var,mode)) for var in ('q','p')}
            for kind,mode in [('field',16),('source','A'),('pointer','D')]}
    assert values=={'field':{'q':'1/2','p':'1/2'},'source':{'q':'1','p':'1/4'},'pointer':{'q':'1','p':'1/4'}}
    return values


def resources(model,reference):
    old_cases={};new_cases={};new_covariance_entries=0
    for key,archived in reference['cases'].items():
        name,attachment=key.split('/')
        old_n=archived['field_pairs'];old_m=old_n+2
        old_F=[row[:old_n] for row in archived['pure_field_position_matrix']]
        old_P=[row[:old_n] for row in archived['pure_field_momentum_matrix']]
        assert product(old_F,transpose(old_P))==eye(old_n)
        assert det(old_F)==1
        nodes=[*model['bases'][name]['nodes'],'r','r_star']
        assert len(nodes)==old_n
        source=nodes.index('v21');receiver=nodes.index('r_star')
        Q=[[ *row,-row[source],0] for row in old_F]
        Q.append([0]*old_n+[1,0])
        Q.append([*old_F[receiver],-old_F[receiver][source],1])
        assert det(Q)==1
        twice_Q_cov=gram(Q,[1]*old_n+[2,2])
        assert det(twice_Q_cov)==4
        old_on=archived['cases']['v21']['on']
        assert F(twice_Q_cov[-1][-1],2)==F(old_on['reference_variance'])
        old_cases[key]={'field_pairs':old_n,'total_pairs':old_m,
                       'full_Q_covariance_rank':old_m,
                       'full_Q_covariance_determinant':str(F(1,2**old_n)),
                       'twice_Q_covariance':twice_Q_cov,
                       'full_P_and_QP_preparation':'NOT_NUMERICALLY_SPECIFIED_IN_PR460_Q_ONLY_CONTRACT',
                       'pointer_variance_with_existing_v21_source':old_on['reference_variance'],
                       'field_Q_covariance_rank_lower_bound':old_n}

        # Remove only the old geometric test point r*. It was maximal, so the
        # retained F block is exactly the response on the existing order.
        n=old_n-1;m=n+2;new_nodes=nodes[:-1]
        order=set(map(tuple,model['bases'][name]['receivers'][attachment[1:]]))
        coeff={}
        for i,j in order:
            k=sum((i,x) in order and (x,j) in order for x in new_nodes)
            if k<4:coeff[i,j]=COEFF[k]
        minus_A=[[int(x==y)-coeff.get((y,x),0) for y in new_nodes] for x in new_nodes]
        new_F=[row[:n] for row in old_F[:n]];new_P=transpose(minus_A)
        assert product(minus_A,new_F)==eye(n) and product(new_F,minus_A)==eye(n)
        assert new_P==[row[:n] for row in old_P[:n]]
        assert det(new_F)==det(new_P)==1
        # New explicit N19 product-state adoption, no source/detector gate yet.
        # The matrices are scaled by four, keeping every coefficient integral.
        four_VQ=append_probe_block(gram(new_F,[2]*n),4)
        four_VP=append_probe_block(gram(new_P,[2]*n),1)
        expected=[[4*int(i==j) for j in range(m)] for i in range(m)]
        assert product(four_VQ,four_VP)==expected
        assert product(four_VP,four_VQ)==expected
        assert det(four_VQ)==2**(n+4)
        assert det(four_VP)==2**n
        assert n>14 and m>18
        new_cases[key]={'field_modes':new_nodes,'field_pairs':n,'total_pairs':m,
                       'phase_dimension':2*m,'full_covariance_rank':2*m,
                       'Q_covariance_rank':m,'P_covariance_rank':m,
                       'four_times_Sigma_QQ':four_VQ,'four_times_Sigma_PP':four_VP,
                       'Sigma_QP':'zero m-by-m matrix by the explicitly adopted independent product preparation and block-diagonal transfer',
                       'full_covariance_determinant':str(F(1,4**m)),
                       'symplectic_covariance_identity':'Sigma*Omega*Sigma=Omega/4',
                       'symplectic_eigenvalues':['1/2']*m,
                       'hypothetical_seven_prefix_pairs_plus_two_probes_input_rank_bound':18,
                       'additional_pair_count_vs_hypothetical_seven_prefix_pairs_plus_two_probes':m-9,
                       'preparation_status':'NEW_EXPLICIT_ADOPTION_OF_EXISTING_N19_STATE; NOT_NATIVE_DERIVATION',
                       'scope':'Baseline field transport plus two independent probes; any subsequent declared symplectic gate preserves full rank and symplectic eigenvalues.'}
        new_covariance_entries+=2*m*m
    return {'old_PR460_Q_only_cases':old_cases,
            'new_explicit_full_N19_preparation_on_existing_orders':new_cases,
            'new_QQ_and_PP_entries':new_covariance_entries,
            'initial_N19_variances_from_original_function':n19_declared_variances(),
            'initial_new_cross_covariances':'all zero, explicitly adopted; hbar=1',
            'seven_fixed_scalar_values_covariance_rank':0,
            'seven_hypothetical_canonical_pairs_linear_output_rank_upper_bound':14,
            'seven_pairs_plus_two_probe_pairs_linear_output_rank_upper_bound':18,
            'state_family_across_endtypes':'Same local covariance rule on phase spaces of dimensions 56,60,62; a common initial state, inter-branch embedding, or causal ancilla/speicher birth rule is NOT_DERIVED.',
            'rank_scope':'Linear/Gaussian maps and the declared canonical phase space only; not a universal information bound or a classification result.'}


def compute():
    if not __debug__:raise SystemExit('Run without -O; assertions are part of the audit.')
    provenance=origins()
    snapshot=json.loads(gzip.decompress((ROOT/'quellen/Stationaritaetsdaten.json.gz').read_bytes()))
    model=json.loads((ROOT/'quellen/modell.json').read_text())
    reference=json.loads((ROOT/'quellen/Kanonische_Ergebnisse.json').read_text())
    native=json.loads((ROOT/'quellen/action_contract.json').read_text())
    assert native['parameters']['direct_dust_scalar_coupling']==0
    assert set(native['field_content'])=={'T','w','Phi'}
    assert not native['unique_physical_CST_derivation']
    assert model['fixed_prefix_values']=={f'p{i}':'0' for i in range(7)}
    return {'status':'PASS','provenance':provenance,
            'plan_sha256':sha256((ROOT/'Pruefplan.md').read_bytes()).hexdigest(),
            'preparation_compatibility':interval_audit(snapshot),
            'canonical_resources':resources(model,reference),
            'native_positivity':{'native_fields':list(native['field_content']),
                                 'density_atom_extension':native['atom_extension'],
                                 'positive_weight_implies_device_record':'NOT_ESTABLISHED',
                                 'positive_weight_fixes_device_state_or_commutator':'NO_SUCH_RULE_IN_EXAMINED_CONTRACT',
                                 'canonical_Omega_origin':'Explicit added device phase-space definition; not inferred from w>0'},
            'physical_shared_material_preparation':'NOT_ESTABLISHED',
            'physical_device_state_derivation':'NOT_DERIVED',
            'endtype_classification':'NOT_ESTABLISHED','P3':'HOLD',
            'pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN'}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--check',action='store_true')
    args=parser.parse_args();result=compute()
    content=json.dumps(result,indent=2,sort_keys=True,ensure_ascii=False)+'\n'
    target=ROOT/'Ergebnisse.json'
    if args.check:assert target.read_text()==content
    else:target.write_text(content)
    print(json.dumps({'status':result['status'],
                      'comparisons':result['preparation_compatibility']['same_mass_comparisons'],
                      'disjointness_certificates':result['preparation_compatibility']['strict_disjointness_certificates'],
                      'new_QQ_PP_entries':result['canonical_resources']['new_QQ_and_PP_entries'],
                      'maximal_not_excluded_initial_ideal':{mass:v['maximal_not_excluded_initial_ideal'] for mass,v in result['preparation_compatibility']['groups'].items()},
                      'full_covariance_ranks':{key:v['full_covariance_rank'] for key,v in result['canonical_resources']['new_explicit_full_N19_preparation_on_existing_orders'].items()}},indent=2))
