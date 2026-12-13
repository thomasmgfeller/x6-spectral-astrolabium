"""Exact variation of the three original native dust actions, no new model.

The source map and fixed plan must exist before execution.  Standard execution
reproduces the register read-only; --write explicitly regenerates it.
"""
from pathlib import Path
from hashlib import sha1, sha256
from fractions import Fraction
import argparse
import gzip
import json

import sympy as sp


ROOT = Path(__file__).resolve().parent
PACKAGE = ROOT.parent
EXPECTED_SYMPY = '1.14.0'
PIN = 'e02a0df9b43ae70808d640923b0e4f65336d8b6c'
PLAN_HASHES = {
    'Pruefplan.md':'46725d5c790eea029d9d3b91144810a08fb29f2369691ee3e723c160bf3901a7',
    'Pruefplan_Nachtrag.md':'4046553037524930120435a8eeac4b1350eb73f3575d7fab9c1d70ea66cc2554',
}
LAYERS = (1, -9, 16, -8)
VARIANTS = ('pure_BD','archived_pairs')


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def exact_zero(expression):
    expanded = sp.expand(expression)
    if expanded != 0:
        expanded = sp.simplify(expanded)
    assert expanded == 0, str(expanded)


def serialize(expression):
    return sp.sstr(sp.expand(expression))


def source_inputs():
    spec = read_json(PACKAGE/'Quellen.json')
    assert spec['commit'] == PIN
    files = {}
    for item in spec['files']:
        path = PACKAGE/item['local']
        raw = path.read_bytes()
        assert len(raw) == item['bytes'], item['local']
        assert sha256(raw).hexdigest() == item['sha256'], item['local']
        assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == item['git_blob_sha1'], item['local']
        files[item['local']] = path
    for name,digest in PLAN_HASHES.items():
        assert sha256((PACKAGE/name).read_bytes()).hexdigest() == digest
    snapshot = json.loads(gzip.decompress(files['quellen/Stationaritaetsdaten.json.gz'].read_bytes()))
    contract = read_json(files['quellen/wirkung_contract.json'])
    assert contract['model_id'] == 'CST-DUST-KG-MIN-v0.1'
    assert contract['parameters']['direct_dust_scalar_coupling'] == 0
    assert snapshot['density_constant'] == 19
    assert snapshot['kernel_coefficients'] == list(LAYERS)
    # The original module imports historical dependencies. It is not executed.
    # The independently implemented product identity below is compared with the
    # separately assembled weighted pair action in both operator variants.
    return snapshot, {
        'source_commit':spec['commit'],
        'source_map_sha256':sha256((PACKAGE/'Quellen.json').read_bytes()).hexdigest(),
        'plan_sha256':PLAN_HASHES,
        'source_files':spec['files'],
        'snapshot_internal_source_commit':snapshot['source_commit'],
        'original_action_module_executed':False,
        'action_source':'quellen/wirkung_model.py plus quellen/wirkung_contract.json',
        'imported_sibling_audits':False,
    }


def original_coefficients(snapshot, n, variant):
    relation = {tuple(pair) for pair in snapshot['old_orders'][str(n)]}
    assert all(0 <= i < n and 0 <= j < n and i != j for i,j in relation)
    assert not any((j,i) in relation for i,j in relation)
    assert all((i,k) in relation for i,j in relation for jj,k in relation if j == jj)
    rows = snapshot['old_coefficients'][str(n)]
    coefficients = {(i,j):sp.Rational(value) for i,j,value in rows}
    assert len(coefficients) == len(rows)
    assert all(pair in relation and value != 0 for pair,value in coefficients.items())
    independently_counted = {}
    for i,j in relation:
        size = sum((i,k) in relation and (k,j) in relation for k in range(n))
        value = LAYERS[size] if size < 4 else 0
        if value:
            independently_counted[i,j] = sp.Integer(value)
    differences = {pair:coefficients.get(pair,0)-independently_counted.get(pair,0)
                   for pair in relation
                   if coefficients.get(pair,0) != independently_counted.get(pair,0)}
    expected = {pair:-sp.Rational(1,10**11)
                for pair in ((15,16),(16,18),(17,18),(18,7))}
    expected.update({(22,7):-sp.Rational(89,8),(22,21):sp.Integer(100)})
    assert differences == expected
    assert all(i < 23 and j < 23 for i,j in differences)
    assert variant in VARIANTS
    return relation, coefficients if variant == 'archived_pairs' else independently_counted


def gamma_product(matrix, values):
    squared = values.applyfunc(lambda value:value**2)
    Bf = matrix*values
    B1 = matrix*sp.ones(len(values),1)
    return (matrix*squared-2*values.multiply_elementwise(Bf)
            +squared.multiply_elementwise(B1))/2


def freedom_data(snapshot, n):
    old_clock = set(snapshot['free_clock_sites_N23'])
    old_weight = set(snapshot['free_weight_sites_N23'])
    assert old_clock == {4,5,6,11,12,13,14,15,16,17,18,19,20,21,22}
    assert old_weight == {4,5,6,11,12,13,14,16,18,19,21}
    assert snapshot['additional_free_sites_N25_N26'] == 'range(23,n-1), for both old clocks and weights; terminal fixed'
    selected = {key:value for key,value in snapshot['states'].items() if value['n'] == n}
    assert selected
    atoms = {i for i in range(n)
             if all(list(map(Fraction,state['w'][i])) == [Fraction(0),Fraction(0)]
                    for state in selected.values())}
    assert atoms == {15,17,20,22}
    positive = {i for i in range(n)
                if all(Fraction(state['w'][i][0]) > 0 for state in selected.values())}
    assert atoms | positive == set(range(n))
    assert atoms.isdisjoint(old_weight)
    new = set(range(23,n))
    new_free = set(range(23,n-1)) if n > 23 else set()
    new_fixed = new-new_free
    assert new <= positive
    rows = {}
    for i in range(n):
        old = i < 23
        clock_free = i in old_clock if old else i in new_free
        weight_free = i in old_weight if old else i in new_free
        rows[str(i)] = {
            'site':f'v{i}', 'old_site':old,
            'clock_variation':'free' if clock_free else 'held_boundary',
            'weight_variation':('free_positive' if weight_free else
                                'fixed_zero_atom' if i in atoms else 'held_positive_boundary'),
            'weight_stratum':'zero_atom' if i in atoms else 'positive_in_every_archived_state',
        }
    terminal_data = {}
    if n > 23:
        for key,state in sorted(selected.items()):
            terminal_data[key] = {'site':f'v{n-1}',
                                  'raw_clock_interval':state['y'][n-1],
                                  'weight_interval':state['w'][n-1]}
    return {
        'old_free_clocks':sorted(old_clock),
        'old_held_clocks':sorted(set(range(23))-old_clock),
        'old_free_weights':sorted(old_weight),
        'old_held_weights':sorted(set(range(23))-old_weight),
        'old_fixed_zero_atoms':sorted(atoms),
        'new_free_clocks_and_weights':sorted(new_free),
        'new_held_clocks_and_weights':sorted(new_fixed),
        'new_terminal_original_data':terminal_data,
        'sites':rows,
        'atom_derivative_scope':'Ambient polynomial derivative only; not an infinitesimal density variation in the isolated zero stratum and not a derived physical force.',
    }


def native_actions(snapshot, clocks, weights, raw_clocks, scale, variant):
    models = {}
    bridge = sp.sqrt(sp.Rational(2,19)/scale)
    counters = {'full_clock_chain_rule_rows':0, 'full_weight_bridge_rows':0,
                'full_gamma_density_bridge_rows':0}
    for n in (23,25,26):
        relation, coeff = original_coefficients(snapshot,n,variant)
        B = -scale*sp.eye(n)
        for (i,j),value in coeff.items():
            B[j,i] = scale*value
        T = sp.Matrix(clocks[:n]);w = sp.Matrix(weights[:n])
        gamma_original = gamma_product(B,T)
        original = sp.expand(-w.dot(sp.ones(n,1)+gamma_original)/2)
        pair_action = -sum(weights[:n])/2-sum(
            scale*value*weights[j]*(clocks[j]-clocks[i])**2/4
            for (i,j),value in coeff.items())
        exact_zero(original-pair_action)
        raw = sp.expand(sum(weights[:n])*19+sum(
            value*weights[j]*(raw_clocks[j]-raw_clocks[i])**2
            for (i,j),value in coeff.items()))
        replace = {clocks[i]:bridge*raw_clocks[i] for i in range(n)}
        pulled = sp.expand(original.subs(replace, simultaneous=True))
        exact_zero(pulled+raw/38)
        clock_gradients = [sp.diff(original,clocks[i]) for i in range(n)]
        weight_gradients = [sp.diff(original,weights[i]) for i in range(n)]
        raw_clock_residuals = [-sp.diff(raw,raw_clocks[i])/2 for i in range(n)]
        raw_density_residuals = [sp.diff(raw,weights[i]) for i in range(n)]
        for i in range(n):
            chain = bridge*clock_gradients[i].subs(replace, simultaneous=True)
            exact_zero(sp.diff(pulled,raw_clocks[i])-chain)
            exact_zero(chain-raw_clock_residuals[i]/19)
            exact_zero(weight_gradients[i].subs(replace, simultaneous=True)
                       +raw_density_residuals[i]/38)
            exact_zero((gamma_original[i]+1).subs(replace, simultaneous=True)
                       -raw_density_residuals[i]/19)
            counters['full_clock_chain_rule_rows'] += 1
            counters['full_weight_bridge_rows'] += 1
            counters['full_gamma_density_bridge_rows'] += 1
        models[n] = {
            'relation':relation, 'coefficients':coeff, 'B':B, 'action':original,
            'clock_gradients':clock_gradients, 'weight_gradients':weight_gradients,
            'raw_action_polynomial':raw, 'raw_clock_residuals':raw_clock_residuals,
            'raw_density_residuals':raw_density_residuals,
            'freedom':freedom_data(snapshot,n),'variant':variant,
        }
    return models,bridge,counters


def compare_extension(n, models, clocks, weights, raw_clocks, scale, bridge):
    old = models[23]; new = models[n]
    relation = new['relation']; coeff = new['coefficients']
    assert {(i,j) for i,j in relation if i < 23 and j < 23} == old['relation']
    assert not any(i >= 23 and j < 23 for i,j in relation)
    assert {(i,j):v for (i,j),v in coeff.items() if j < 23} == old['coefficients']
    added = list(range(23,n))
    delta = sp.expand(new['action']-old['action'])
    delta_pairs = -sum(weights[z] for z in added)/2-sum(
        scale*value*weights[j]*(clocks[j]-clocks[i])**2/4
        for (i,j),value in coeff.items() if j >= 23)
    exact_zero(delta-delta_pairs)
    new_new = {(i,j):v for (i,j),v in coeff.items() if i >= 23 and j >= 23}
    new_new_action = -sum(scale*v*weights[j]*(clocks[j]-clocks[i])**2/4
                         for (i,j),v in new_new.items())
    assert new_new
    replace = {clocks[i]:bridge*raw_clocks[i] for i in range(n)}
    old_rows = {}; new_rows = {}
    counts = {'old_free_clock_rows':0,'old_held_clock_rows':0,
              'old_free_weight_rows':0,'old_held_weight_rows':0}
    for k in range(23):
        actual_T = sp.diff(delta,clocks[k])
        actual_w = sp.diff(delta,weights[k])
        predicted = sum(scale*weights[z]*coeff.get((k,z),0)*(clocks[z]-clocks[k])/2
                        for z in added)
        exact_zero(actual_T-predicted)
        exact_zero(actual_T-new['clock_gradients'][k]+old['clock_gradients'][k])
        exact_zero(actual_w)
        exact_zero(actual_w-new['weight_gradients'][k]+old['weight_gradients'][k])
        raw_delta_G = new['raw_clock_residuals'][k]-old['raw_clock_residuals'][k]
        raw_predicted = sum(weights[z]*coeff.get((k,z),0)*(raw_clocks[z]-raw_clocks[k])
                            for z in added)
        exact_zero(raw_delta_G-raw_predicted)
        exact_zero(bridge*actual_T.subs(replace, simultaneous=True)-raw_delta_G/19)
        role = new['freedom']['sites'][str(k)]
        counts['old_free_clock_rows' if role['clock_variation'] == 'free' else 'old_held_clock_rows'] += 1
        counts['old_free_weight_rows' if role['weight_variation'] == 'free_positive' else 'old_held_weight_rows'] += 1
        old_rows[str(k)] = {
            **role,
            'delta_clock_derivative':serialize(actual_T),
            'delta_support_momentum_if_p_minus_dS':serialize(-actual_T),
            'delta_weight_derivative':serialize(actual_w),
            'raw_delta_G':serialize(raw_delta_G),
            'new_row_coefficients':{str(z):str(coeff.get((k,z),0)) for z in added},
            'clock_use':'stationarity condition on the unchanged old solution' if role['clock_variation'] == 'free' else 'held-boundary reaction ledger, not a free EOM',
        }
    for z in added:
        derivative_T = sp.diff(delta,clocks[z]); derivative_w = sp.diff(delta,weights[z])
        exact_zero(derivative_T-new['clock_gradients'][z])
        exact_zero(derivative_w-new['weight_gradients'][z])
        new_rows[str(z)] = {
            **new['freedom']['sites'][str(z)],
            'clock_derivative':serialize(derivative_T),
            'weight_derivative':serialize(derivative_w),
            'raw_G':serialize(new['raw_clock_residuals'][z]),
            'raw_D':serialize(new['raw_density_residuals'][z]),
        }

    # The sign proof is conditional on the actual strict causal relations and
    # positive new weights.  No interval midpoint or old numerical EOM is used.
    witness = 15
    assert witness in new['freedom']['old_free_clocks']
    contributing = [z for z in added if coeff.get((witness,z),0)]
    assert contributing
    assert all((witness,z) in relation for z in contributing)
    assert all(coeff[witness,z] == -8 for z in contributing)
    gaps = {z:sp.Symbol(f'delta_{z}_15',positive=True) for z in contributing}
    actual_witness = sp.diff(delta,clocks[witness])
    gap_polynomial = sp.expand(actual_witness.subs(
        {clocks[z]:clocks[witness]+gaps[z] for z in contributing}, simultaneous=True))
    predicted_gap = -4*scale*sum(weights[z]*gaps[z] for z in contributing)
    exact_zero(gap_polynomial-predicted_gap)
    assert gap_polynomial.is_negative is True
    step = sp.Symbol('h',nonzero=True,real=True)
    finite_difference = sp.expand((delta.subs(clocks[witness],clocks[witness]+step)
                                  -delta.subs(clocks[witness],clocks[witness]-step))/(2*step))
    exact_zero(finite_difference-actual_witness)
    raw_gap_polynomial = -8*sum(weights[z]*gaps[z] for z in contributing)
    assert raw_gap_polynomial.is_negative is True
    # Raw y-gaps are distinct physical coordinates but the same formal positive
    # indeterminates may verify their sign-polynomial independently.
    raw_actual = new['raw_clock_residuals'][witness]-old['raw_clock_residuals'][witness]
    raw_substitution = {raw_clocks[z]:raw_clocks[witness]+gaps[z] for z in contributing}
    exact_zero(raw_actual.subs(raw_substitution, simultaneous=True)-raw_gap_polynomial)

    formal_zero = {weights[z]:0 for z in added}
    exact_zero(delta.subs(formal_zero, simultaneous=True))
    for k in range(23):
        exact_zero(sp.diff(delta,clocks[k]).subs(formal_zero, simultaneous=True))
    zero_weight_derivatives = {}
    for z in added:
        exact_zero(sp.diff(delta,clocks[z]).subs(formal_zero, simultaneous=True))
        density_at_zero = sp.expand(sp.diff(delta,weights[z]).subs(formal_zero, simultaneous=True))
        assert density_at_zero != 0
        zero_weight_derivatives[str(z)] = serialize(density_at_zero)

    return {
        'n':n, 'variant':new['variant'], 'counts':counts,
        'old_N23_is_ideal':True,
        'old_coefficients_unchanged':True,
        'delta_action':serialize(delta),
        'new_new_interactions':[{'past':i,'future':j,'coefficient':str(v)}
                                 for (i,j),v in sorted(new_new.items())],
        'new_new_action_contribution':serialize(new_new_action),
        'old_rows':old_rows,'new_rows':new_rows,
        'old_free_and_held_roles':new['freedom'],
        'v15_certificate':{
            'old_clock_is_free':True,
            'own_old_weight_is_fixed_zero_atom':True,
            'contributing_new_sites':contributing,
            'strict_order_relations':[[witness,z] for z in contributing],
            'native_positive_gap_form':str(predicted_gap),
            'raw_positive_gap_form':str(raw_gap_polynomial),
            'positive_assumptions':['a>0',*[f'w{z}>0 and T{z}-T15>0' for z in contributing]],
            'sign':'STRICTLY_NEGATIVE',
            'gap_scope':'Positive placeholders justified by actual strict relations; not an assertion of independently variable physical gaps.',
            'central_finite_difference_identity':'EXACT_FOR_QUADRATIC_ACTION',
            'scope':'Excludes the frozen old stationary solution with the old v15 equation still free, positive new contributing weights and no compensating new source or boundary force.',
        },
        'formal_zero_weight_control':{
            'new_weights_set_to_zero':added,
            'delta_action_and_all_clock_loads':'ZERO',
            'ambient_new_weight_derivatives_need_not_vanish':zero_weight_derivatives,
            'scope':'Formal restriction only, not a physical vacuum preparation or an assertion of new free density equations on the zero atom.',
        },
        'native_consistency':'EXCLUDED_UNDER_FROZEN_OLD_STATIONARY_HISTORY_CONTRACT',
        'old_stationarity_scope':f'Old stationarity is assumed for {new["variant"]}; no stationary archive state is transferred to the other variant.',
        'existence_of_other_recalibrated_or_readjusted_solutions':'NOT_TESTED_OR_EXCLUDED',
    }


def calculate():
    assert __debug__, 'Run without -O'
    assert sp.__version__ == EXPECTED_SYMPY
    snapshot,provenance = source_inputs()
    scale = sp.Symbol('a',positive=True)
    clocks = sp.symbols('T0:26',real=True)
    raw_clocks = sp.symbols('y0:26',real=True)
    weights = tuple(sp.Symbol(f'w{i}',nonnegative=True) if i < 23 else sp.Symbol(f'w{i}',positive=True)
                    for i in range(26))
    families = {}; extensions = {}; full_actions = {}; variant_bridge_counts = {}
    variant_row_counts = {}
    expected_rows = {'old_free_clock_rows':30,'old_held_clock_rows':16,
                     'old_free_weight_rows':22,'old_held_weight_rows':24}
    for variant in VARIANTS:
        models,bridge,bridge_counts = native_actions(snapshot,clocks,weights,raw_clocks,scale,variant)
        families[variant] = models
        variant_bridge_counts[variant] = bridge_counts
        assert bridge_counts == {'full_clock_chain_rule_rows':74,'full_weight_bridge_rows':74,
                                 'full_gamma_density_bridge_rows':74}
        extensions[variant] = {f'N{n}':compare_extension(n,models,clocks,weights,raw_clocks,scale,bridge)
                               for n in (25,26)}
        totals = {name:sum(case['counts'][name] for case in extensions[variant].values())
                  for name in expected_rows}
        assert totals == expected_rows
        variant_row_counts[variant] = totals
        full_actions[variant] = {f'N{n}':{
            'action':serialize(model['action']),
            'raw_R':serialize(model['raw_action_polynomial']),
            'coefficient_count':len(model['coefficients']),
            'relation_count':len(model['relation']),
            'gamma_product_action_equals_independent_pair_action':True,
        } for n,model in models.items()}

    differences = {}; correction_rows = {}
    old_correction = families['archived_pairs'][23]['action']-families['pure_BD'][23]['action']
    correction_pair_formula = 0
    for pair in sorted(families['archived_pairs'][23]['relation']):
        arch = families['archived_pairs'][23]['coefficients'].get(pair,0)
        bd = families['pure_BD'][23]['coefficients'].get(pair,0)
        if arch != bd:
            i,j = pair
            differences[f'{i},{j}'] = {'past':i,'future':j,'archive':str(arch),
                                       'pure_BD':str(bd),'archive_minus_BD':str(arch-bd)}
            correction_pair_formula -= scale*weights[j]*(arch-bd)*(clocks[j]-clocks[i])**2/4
    assert len(differences) == 6
    exact_zero(old_correction-correction_pair_formula)
    for n in (23,25,26):
        correction = families['archived_pairs'][n]['action']-families['pure_BD'][n]['action']
        exact_zero(correction-old_correction)
        exact_zero(correction-correction_pair_formula)
        correction_rows[f'N{n}'] = serialize(correction)
        if n > 23:
            delta_arch = families['archived_pairs'][n]['action']-families['archived_pairs'][23]['action']
            delta_bd = families['pure_BD'][n]['action']-families['pure_BD'][23]['action']
            exact_zero(delta_arch-delta_bd)
            assert extensions['archived_pairs'][f'N{n}']['old_rows'] == extensions['pure_BD'][f'N{n}']['old_rows']
            assert extensions['archived_pairs'][f'N{n}']['new_rows'] == extensions['pure_BD'][f'N{n}']['new_rows']
            assert {pair:value for pair,value in families['archived_pairs'][n]['coefficients'].items() if pair[1] >= 23} == {
                pair:value for pair,value in families['pure_BD'][n]['coefficients'].items() if pair[1] >= 23}

    correction_derivative = sp.diff(old_correction,clocks[15])
    predicted_correction_derivative = -scale*weights[16]*(clocks[16]-clocks[15])/(2*10**11)
    exact_zero(correction_derivative-predicted_correction_derivative)
    assert (15,16) in families['archived_pairs'][23]['relation']
    assert families['archived_pairs'][23]['freedom']['sites']['16']['weight_stratum'] == 'positive_in_every_archived_state'
    old_gap = sp.Symbol('delta_16_15',positive=True)
    positive_w16 = sp.Symbol('positive_w16',positive=True)
    correction_gap_form = sp.expand(correction_derivative.subs(
        {clocks[16]:clocks[15]+old_gap,weights[16]:positive_w16}, simultaneous=True))
    assert correction_gap_form.is_negative is True
    assert (-correction_gap_form).is_positive is True
    raw_correction_derivative = bridge*correction_derivative.subs(
        {clocks[i]:bridge*raw_clocks[i] for i in range(23)}, simultaneous=True)
    exact_zero(raw_correction_derivative+weights[16]*(raw_clocks[16]-raw_clocks[15])/(19*10**11))
    return {
        'execution_status':'PASS', 'sympy_version':sp.__version__,
        'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
        'provenance':provenance,
        'scope':'Two explicitly different full kernels in the declared Gamma dust action. Exact necessary consistency of the two actual multi-birth extensions; no new coupling and no midpoint stationarity.',
        'index_convention':'c_(past,future); B_(future,past)=a*c_(past,future).',
        'kernel_identification':{
            'status':'FAIL_GEOMETRIC_KERNEL_IDENTIFICATION',
            'geometries':3,'distinct_old_pair_deviations':6,'deviating_entries':18,
            'deviations':differences,
            'meaning':'Unchanged snapshot weights are not the unmodified geometric BD kernel; source bytes remain authentic.',
            'pure_BD':'Geometric interval coefficients in the declared original Gamma action.',
            'archived_pairs':'Explicit algebraic reconstruction using all archived pair weights in the same Gamma action form; not silently identified with pure BD.',
        },
        'full_actions':full_actions,
        'old_kernel_correction':{
            'definition':'D_O=S_archived_pairs-S_pure_BD',
            'pair_formula':str(correction_pair_formula),
            'full_polynomials':correction_rows,
            'D25_equals_D26_equals_D23':True,
            'delta_actions_equal_across_variants':True,
            'all_new_coefficients_equal_across_variants':True,
            'all_old_and_new_derivative_rows_equal_across_variants':True,
            'v15_derivative':serialize(correction_derivative),
            'v15_positive_gap_form':str(correction_gap_form),
            'v15_raw_chain_rule_derivative':serialize(raw_correction_derivative),
            'source_order_15_before_16':True,'source_w16_positive_in_every_archived_N23_state':True,
            'stationarity_implication':'If E_T15_archived_pairs=0, a>0, w16>0 and T16>T15, then E_T15_pure_BD>0.',
            'scope':'No numerical old archive state is promoted to a stationary pure-BD solution; the implication is conditional and exact.',
        },
        'normalization_bridge':{
            'T_from_y_factor':str(bridge),
            'raw_R_definition':'R=sum_x w_x*(19+sum_(i<x) c_(i,x)*(y_x-y_i)^2)',
            'action_identity':'S_native(T(y),w)=-R(y,w)/38',
            'raw_G_definition':'G_k=-1/2*partial R/partial y_k',
            'raw_D_definition':'D_k=partial R/partial w_k',
            'clock_chain_rule':'partial_y S_native = sqrt(2/(19*a))*partial_T S_native|T(y) = G/19',
            'weight_identity':'partial_w S_native|T(y)=-D/38',
            'density_identity':'Gamma[T(y)]+1=D/19',
            'meaning':'Exact algebraic normalization bridge; no fitted scale, gauge change or physical units calibration.',
            'checks_per_variant':variant_bridge_counts,
            'full_clock_chain_rule_checks_in_two_variants':148,
            'full_weight_bridge_checks_in_two_variants':148,
            'full_gamma_density_checks_in_two_variants':148,
        },
        'old_variation_row_counts':expected_rows,
        'old_row_checks_per_variant':variant_row_counts,
        'old_variation_row_checks_in_two_variants':{key:2*value for key,value in expected_rows.items()},
        'extensions':extensions,
        'N23_stationarity_input':'Conditional exact old solution for the same explicitly named kernel; no box midpoint EOM and no transfer of stationarity between kernels.',
        'shared_solution_from_smaller_initial_ideal':'NOT_TESTED_OR_PROVED',
        'native_retarded_initial_value_dynamics':'NOT_DERIVED',
        'physical_material_transfer':'NOT_DERIVED',
        'new_coupling_or_gain_selected':False,
        'canonical_additional_apparatus':'PRESERVED_AS_SEPARATE_CONDITIONAL_REFERENCE',
        'physical_classification':'NOT_ESTABLISHED',
        'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN',
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--write',action='store_true')
    group.add_argument('--check',action='store_true',help='Read-only reproduction; also the default.')
    args = parser.parse_args()
    report = calculate()
    destination = ROOT/'Variationsregister.json'
    if args.write:
        destination.write_text(json.dumps(report,indent=2,sort_keys=True,ensure_ascii=False)+'\n',encoding='utf-8')
    else:
        assert report == read_json(destination), 'stored variation register differs'
    print(json.dumps({
        'execution_status':report['execution_status'],
        'old_variation_row_counts':report['old_variation_row_counts'],
        'kernel_identification':report['kernel_identification']['status'],
        'extensions':{variant:{key:value['native_consistency'] for key,value in cases.items()}
                      for variant,cases in report['extensions'].items()},
        'P3':report['P3'],
    },indent=2,ensure_ascii=False))
