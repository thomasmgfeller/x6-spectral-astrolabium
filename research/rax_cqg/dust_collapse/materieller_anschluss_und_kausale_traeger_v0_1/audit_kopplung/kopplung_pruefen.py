"""Necessary contact conditions, conditional algebra only; no physical g is selected."""
from hashlib import sha1, sha256
from pathlib import Path
import argparse
import json
import sympy as sp

ROOT = Path(__file__).resolve().parent
PIN = '1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3'


def read(path):
    return json.loads(path.read_text())


def zero(expr):
    assert sp.simplify(expr) == 0, str(expr)


def zero_matrix(matrix):
    for value in matrix:
        zero(value)


def poisson(n):
    return sp.BlockMatrix([[sp.zeros(n), sp.eye(n)], [-sp.eye(n), sp.zeros(n)]]).as_explicit()


def sparse(matrix, names):
    return {f'{names[i]} | {names[j]}': str(sp.simplify(matrix[i,j]))
            for i in range(matrix.rows) for j in range(matrix.cols)
            if sp.simplify(matrix[i,j]) != 0}


def sources():
    doc = read(ROOT / 'Quellen.json')
    assert doc['commit'] == PIN
    for item in doc['files']:
        raw = (ROOT/item['local_path']).read_bytes()
        assert len(raw) == item['bytes']
        assert sha256(raw).hexdigest() == item['sha256']
        assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == item['git_blob_sha']
    expected, name = (ROOT/'PLAN.sha256').read_text().split()
    assert sha256((ROOT/name).read_bytes()).hexdigest() == expected
    native = read(ROOT/'quellen/wirkung/action_contract.json')
    boundary = read(ROOT/'quellen/canonical_boundary_v0_1/canonical_contract.json')
    assert native['parameters']['direct_dust_scalar_coupling'] == 0
    assert boundary['scope']['canonical_momenta'] == 'additional cotangent construction, not a derived physical CST phase space'
    assert boundary['claims']['physical_hamiltonian_derived'] is False
    assert boundary['conditional_reduction']['classification'] == 'second class'
    return {'direct_original_files': len(doc['files']), 'plan_sha256': expected,
            'native_action_model': native['model_id'],
            'existing_boundary_canonical_structure': boundary['scope']['canonical_momenta'],
            'existing_conditional_reduction': boundary['conditional_reduction'],
            'source_search_scope': 'Named joint-action/device sources and six targeted neighboring study directories; not exhaustive repository search.'}


def missing_inputs():
    return [
        {'id':'M1_CARRIER_AND_EVENT',
         'needed':'Positive material role, causal contact event and record persistence, including endpoint/trigger rule.',
         'not_supplied_by':'Positive support label alone or final-poset terminal selection.',
         'status':'REQUIRES_DECLARED_CAUSAL_CARRIER_CONTRACT'},
        {'id':'M2_VARIATIONAL_OR_POISSON_STRUCTURE',
         'needed':'Transport of a justified joint variational/Poisson structure to the current material carrier, including constraints and strata.',
         'not_supplied_by':'Existing conditional four-predecessor cotangent construction or adding a global P_w on the isolated w=0 atom.',
         'status':'NOT_DERIVED_FOR_CURRENT_NATIVE_CONTACT'},
        {'id':'M3_FIELD_DEVICE_IDENTIFICATION',
         'needed':'Whether q_phi is the scalar Phi or a separate memory; units/calibration, momenta, constraints, reduced brackets and boundary data.',
         'not_supplied_by':'Renaming X, Phi and q or retaining only X=kappa*Phi.',
         'status':'IDENTIFICATION_NOT_SELECTED'},
        {'id':'M4_INTERACTION_AND_SWITCH',
         'needed':'Physical basis, units, support and duration of the interaction, and an endtype-independent g or alternative declared term.',
         'not_supplied_by':'Canonical admissibility of arbitrary smooth g or fitting the old gains.',
         'status':'NO_PHYSICAL_G_SELECTED'},
        {'id':'M5_COMPLETE_FREE_AND_FIXED_EQUATIONS',
         'needed':'All reciprocal field/device and free clock/density equations; held variables carry separately recorded boundary reactions.',
         'not_supplied_by':'Dropping g_T and g_w derivatives or reusing stationary old data after an unrecorded extra load.',
         'status':'CONDITIONAL_NECESSARY_TERMS_DERIVED'},
        {'id':'M6_SOURCES_AND_COMMON_PREPARATION',
         'needed':'Separate J_w, j_phi and q_A roles, common matter/state preparation and source-independent choice of solution family.',
         'not_supplied_by':'Identifying density and scalar sources or selecting a different background after learning the source/endtype.',
         'status':'COMMON_NATIVE_PREPARATION_NOT_DERIVED'},
        {'id':'M7_RECORD_COVARIANCE_AND_RESOURCES',
         'needed':'All extra memories and their joint preparation, covariance, reciprocal momentum noise, resource budget and readout criterion.',
         'not_supplied_by':'Vanishing mean momentum, distinct mean gains or unbudgeted squeezing/correlation.',
         'status':'PHYSICAL_RECORD_AND_CLASSIFICATION_NOT_QUALIFIED'}]


def compute_report():
    if not __debug__:
        raise RuntimeError('Run without -O; exact assertions are required.')
    origin = sources()
    checks = []
    q, D, T, p, pD, PT, Pw = sp.symbols('q D T p p_D P_T P_w', real=True)
    w = sp.Symbol('w', positive=True)
    lam = sp.Symbol('lambda', real=True)
    g = sp.Function('g', real=True)(w,T)
    gw, gT = sp.diff(g,w), sp.diff(g,T)
    H = g*q*pD
    expected = {q:g*pD, pD:g*q, T:gT*q*pD, w:gw*q*pD}
    for variable, value in expected.items():
        zero(sp.diff(H,variable)-value)
        zero(sp.diff(-lam*H,variable)+lam*value)
    checks.append('full_generator_and_first_order_action_derivatives')

    coordinates = sp.Matrix([q,D,T,w,p,pD,PT,Pw])
    names = list(map(str,coordinates))
    J = poisson(4)
    flow = sp.Matrix([q,D+lam*g*q,T,w,p-lam*g*pD,pD,
                      PT-lam*gT*q*pD,Pw-lam*gw*q*pD])
    hamilton = J*sp.Matrix([sp.diff(H,x) for x in coordinates])
    zero_matrix(flow-coordinates-lam*hamilton)
    # H contains no p, P_T or P_w: q,T,w,p_D stay constant along this impulse.
    replacements = dict(zip(coordinates,flow))
    zero_matrix(hamilton.subs(replacements, simultaneous=True)-hamilton)
    jac = flow.jacobian(coordinates)
    zero_matrix(jac*J*jac.T-J)
    checks.append('exact_conditional_four_pair_flow_symplectic_64_entries')

    omitted = flow.copy();omitted[6],omitted[7] = PT,Pw
    bad_jac = omitted.jacobian(coordinates)
    defect = sp.simplify(bad_jac*J*bad_jac.T-J)
    nonzero_defect = sparse(defect,names)
    assert len(nonzero_defect) == 8
    zero(defect[1,6]-lam*q*gT)
    zero(defect[1,7]-lam*q*gw)
    zero(defect[4,6]+lam*pD*gT)
    zero(defect[4,7]+lam*pD*gw)
    checks.append('omitting_material_momentum_kicks_has_eight_nonzero_bracket_entries')

    gc = sp.Symbol('g_constant', real=True)
    small_coordinates = sp.Matrix([q,D,p,pD])
    small_flow = sp.Matrix([q,D+lam*gc*q,p-lam*gc*pD,pD])
    small_jac = small_flow.jacobian(small_coordinates)
    zero_matrix(small_jac*poisson(2)*small_jac.T-poisson(2))
    zero_matrix(defect.subs(g,gc).doit())
    checks.append('external_parameter_or_constant_gain_two_pair_map_remains_canonical')

    reaction_w = sp.diff(-lam*H,w)
    reaction_T = sp.diff(-lam*H,T)
    zero(sp.expand(reaction_w).coeff(q).coeff(pD)+lam*gw)
    zero(sp.expand(reaction_T).coeff(q).coeff(pD)+lam*gT)
    checks.append('no_load_on_all_open_device_inputs_requires_zero_gain_gradient')

    mu = sp.Symbol('mu_q',real=True)
    Vq, VpD = sp.symbols('V_q V_pD',nonnegative=True)
    derivative = sp.Symbol('g_material_derivative',real=True)
    kick = -lam*derivative*q*pD
    moments_q = {0:1,1:mu,2:mu**2+Vq}
    moments_pD = {0:1,1:0,2:VpD}
    def expectation(expression):
        return sp.expand(sum(c*moments_q[i]*moments_pD[j]
                             for (i,j),c in sp.Poly(expression,q,pD).terms()))
    mean = expectation(kick)
    variance = expectation(kick**2)-mean**2
    zero(mean)
    zero(variance-lam**2*derivative**2*(mu**2+Vq)*VpD)
    checks.append('zero_mean_probe_momentum_does_not_remove_reaction_variance')

    X = sp.Symbol('X',real=True)
    h = sp.Function('h',real=True)(q,T,w)
    # Independent first-variation jets avoid ambiguous nested Subs(Derivative)
    # representations of an otherwise arbitrary multivariate SymPy function.
    Eq, EX, ET, Ew = sp.symbols('E_q E_X E_T E_w',real=True)
    dq, dX, dT, dw = sp.symbols('dq dX dT dw',real=True)
    constraint_multiplier = sp.Symbol('eta',real=True)
    dh = sp.diff(h,q)*dq+sp.diff(h,T)*dT+sp.diff(h,w)*dw
    variation = Eq*dq+EX*dX+ET*dT+Ew*dw
    pullback_variation = sp.expand(variation.subs(dX,dh))
    augmented_variation = sp.expand(variation+constraint_multiplier*(dX-dh))
    zero(augmented_variation.coeff(dX).subs(constraint_multiplier,-EX))
    eliminated_variation = sp.expand(augmented_variation.subs(constraint_multiplier,-EX))
    zero(eliminated_variation-pullback_variation)
    chain_rules = {}
    for variable, differential, direct in ((q,dq,Eq),(T,dT,ET),(w,dw,Ew)):
        expected_pullback = direct+EX*sp.diff(h,variable)
        zero(pullback_variation.coeff(differential)-expected_pullback)
        zero(eliminated_variation.coeff(differential)-expected_pullback)
        chain_rules[str(variable)] = str(expected_pullback)
    checks.append('configuration_identification_chain_rule_and_constraint_reactions')
    # Algebraic counterexample only: T is a fixed external datum in this example.
    example = (X-T)**2+q**2
    example_reduced = example.subs(X,q)
    zero(sp.diff(example_reduced,q).subs(q,T/2))
    independent_gradients = [sp.diff(example,q).subs({q:T/2,X:T/2}),
                             sp.diff(example,X).subs({q:T/2,X:T/2})]
    assert independent_gradients == [T,-T]
    checks.append('identified_stationarity_is_not_two_original_independent_equations')

    P_X = sp.Symbol('P_X',real=True)
    kappa = sp.Symbol('kappa',nonzero=True,real=True)
    ambient = sp.Matrix([q,X,p,P_X])
    restricted_coordinates = sp.Matrix([q,p,P_X])
    embedding = sp.Matrix([q,kappa*q,p,P_X])
    emb_jac = embedding.jacobian(restricted_coordinates)
    restricted_form = sp.simplify(emb_jac.T*poisson(2)*emb_jac)
    assert restricted_form.rank() == 2
    zero_matrix(restricted_form*sp.Matrix([0,-kappa,1]))
    transform = sp.Matrix([q,X-kappa*q,p+kappa*P_X,P_X])
    transform_jac = transform.jacobian(ambient)
    zero_matrix(transform_jac*poisson(2)*transform_jac.T-poisson(2))
    checks.append('coordinate_equality_alone_is_presymplectic_rank_two_on_three_variables')
    checks.append('constant_calibration_requires_transformed_conjugate_momentum')

    kap = sp.Function('kappa_material',real=True)(w,T)
    ambient_full = sp.Matrix([q,X,T,w,p,P_X,PT,Pw])
    material_transform = sp.Matrix([q,X-kap*q,T,w,p+kap*P_X,P_X,
                                    PT+q*P_X*sp.diff(kap,T),
                                    Pw+q*P_X*sp.diff(kap,w)])
    transform_jac = material_transform.jacobian(ambient_full)
    zero_matrix(transform_jac*J*transform_jac.T-J)
    checks.append('material_dependent_calibration_requires_material_momentum_terms_64_entries')

    z1,z2 = sp.symbols('z1 z2',real=True)
    w1,w2 = sp.symbols('w1 w2',positive=True)
    intensity = w1*z1**2+w2*z2**2
    hypothetical = intensity*pD
    intensity_derivatives = {}
    for i,(z,weight) in enumerate(((z1,w1),(z2,w2)),start=1):
        zero(sp.diff(hypothetical,weight)-pD*z**2)
        zero(sp.diff(hypothetical,z)-2*pD*weight*z)
        intensity_derivatives[f'weight_{i}'] = str(sp.diff(hypothetical,weight))
        intensity_derivatives[f'amplitude_{i}'] = str(sp.diff(hypothetical,z))
    zero(sp.diff(hypothetical,pD)-intensity)
    checks.append('passive_intensity_observable_would_need_reciprocal_generator_derivatives')

    return {
        'execution_status':'PASS', 'source_commit':PIN,
        'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
        'provenance':origin,
        'physical_contact_status':'UNDERDETERMINED_BY_INSPECTED_EXISTING_MODEL',
        'mathematical_check_count':len(checks), 'checks':checks,
        'weighted_generator':{
            'status':'CONDITIONAL_ALGEBRA_ONLY_NO_PHYSICAL_G_CHOSEN',
            'generator':str(H), 'real_smooth_gain':'g(w,T) is unspecified on a connected open positive chart',
            'generator_derivatives':{str(x):str(v) for x,v in expected.items()},
            'first_order_action_increment':str(-lam*H),
            'additional_canonical_assumption':[list(pair) for pair in zip(names[:4],names[4:])],
            'finite_map':{name:str(value) for name,value in zip(names,flow)},
            'omitted_material_kick_bracket_defect':nonzero_defect,
            'no_load_for_all_open_inputs_condition':'g_T=0 and g_w=0, for lambda != 0; held native data have boundary reactions instead of free EOM.',
            'constant_gain_scope':'No direct native T/w derivative in this isolated gate; indirect response through other already specified material-device terms is not excluded.',
            'atom_scope':'The isolated w=0 stratum is not covered by the open cotangent chart or a globally assumed canonical P_w.'},
        'reaction_fluctuation':{
            'assumptions':['q and p_D independent','mean(p_D)=0','gain derivative evaluated at fixed material coordinates'],
            'mean_kick':str(mean),'variance_kick':str(sp.factor(variance)),
            'meaning':'Zero mean is not an identity of zero reaction on each state or realization.'},
        'identification':{
            'status':'CONDITIONAL_CONFIGURATION_AND_PHASE_SPACE_IDENTITIES',
            'configuration_pullback':chain_rules,
            'multiplier_constraint':'eta*(X-h(q,T,w))',
            'counterexample':'S=(X-T)^2+q^2 with fixed T!=0, X=q: reduced stationary q=T/2 has original gradients (T,-T).',
            'constant_calibration_restricted_dimension':3,
            'constant_calibration_restricted_two_form_rank':2,
            'kernel_direction_in_q_p_PX':['0',str(-kappa),'1'],
            'canonical_transform':list(map(str,transform)),
            'reduction_input_missing':'A constraint/quotient or gauge/Dirac prescription plus state and boundary transport; no unique choice inferred from X=kappa*q.',
            'material_calibration_transform':list(map(str,material_transform))},
        'existing_alternative_routes':{
            'cotangent_boundary':'Present as a conditional construction and second-class reduction; not a derived physical Hamiltonian or current carrier phase space.',
            'passive_scattering':{
                'existing_observable':'I_r=sum_{s<j<r} w_j*(G_js*G_rj)^2; incoherent test intensities at fixed kernel',
                'existing_scope':'Explicit extra test-field rule; native dust kept source-free and apparatus backreaction omitted.',
                'not_an_existing_action':'No generator H_I=I_r*p_D is inferred from the passive rule.',
                'conditional_generator_derivatives':intensity_derivatives},
            'native_link_devices':'Existing clock-gap/weight device actions and a positive quadratic clock-link term are documented; neither identifies its coordinate with Phi by itself.'},
        'missing_model_inputs':missing_inputs(),
        'source_symbols_kept_distinct':['J_w','j_phi','q_A'],
        'new_native_coupling_selected':False,
        'new_physical_symplectic_structure_derived':False,
        'new_coupled_matter_run':'NOT_RUN',
        'physical_detector':'NOT_ESTABLISHED', 'classification':'NOT_ESTABLISHED',
        'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN'
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    report = compute_report()
    out = ROOT/'Kopplungsregister.json'
    if args.write:
        out.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
        (ROOT/'Fehlende_Modelleingaben.json').write_text(json.dumps({
            'source_commit':PIN,'scope':'Necessary inputs for this declared contact task, not a uniqueness theorem for a minimal parametrization.',
            'inputs':missing_inputs()},indent=2,ensure_ascii=False)+'\n')
    else:
        assert report == read(out)
        assert missing_inputs() == read(ROOT/'Fehlende_Modelleingaben.json')['inputs']
    print(json.dumps({k:report[k] for k in ['execution_status','source_commit',
                'physical_contact_status','mathematical_check_count','checks','P3']},indent=2,ensure_ascii=False))
