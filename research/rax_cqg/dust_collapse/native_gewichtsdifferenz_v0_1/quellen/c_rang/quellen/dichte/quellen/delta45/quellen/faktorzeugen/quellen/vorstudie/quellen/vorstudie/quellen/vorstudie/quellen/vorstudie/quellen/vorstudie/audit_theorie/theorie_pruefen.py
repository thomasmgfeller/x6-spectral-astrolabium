#!/usr/bin/env python3
"""Independent full-action derivation of the frozen early boundary covectors.

Only the pinned raw order/coefficient snapshot is read. No implementation or
result of the interval, provenance, or previous theory audit is imported.
The default/--check mode is read-only and reproduces both JSON registers.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SOURCE_SHA256 = 'd81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f'
SOURCE_COMMIT = 'ca2fb584f8d97ff360415f757d4aae9c004339b1'
SOURCE_REPO_PATH = 'research/rax_cqg/dust_collapse/native_reduzierte_verklebung_v0_1/quellen/Stationaritaetsdaten.json.gz'
EARLY = (0, 1, 2, 3)
LATE = (7, 8, 9, 10)
OLD_FREE_Y = (4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22)
OLD_FREE_W = (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21)
NULL_W = (15, 17, 20, 22)
Y = sp.symbols('y0:26')
WEIGHT = sp.symbols('w0:26')
T = sp.symbols('T0:26')
TAU, W = sp.symbols('tau W')
SCALE = sp.Symbol('s', positive=True)
A = sp.Symbol('a', positive=True)
NULL_SUBS = {WEIGHT[i]: sp.Integer(0) for i in NULL_W}
BOUNDARY_LABELS = [f'y{i}' for i in EARLY] + [f'w{i}' for i in EARLY] + [f'y{i}' for i in LATE] + [f'w{i}' for i in LATE] + ['tau', 'W']


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def exact(left, right=0, label='identity'):
    require(sp.cancel(sp.expand(left-right)) == 0, label)


def encoded(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2)+'\n').encode()


def polynomial_record(expression):
    expression = sp.expand(expression)
    variables = sorted(expression.free_symbols, key=str)
    if not variables:
        return {'expression': sp.sstr(expression), 'terms': [] if expression == 0 else [{'coefficient': str(expression), 'powers': []}]}
    polynomial = sp.Poly(expression, *variables)
    return {
        'expression': sp.sstr(expression),
        'terms': [
            {'coefficient': str(coefficient),
             'powers': [[str(variable), power] for variable, power in zip(variables, monomial) if power]}
            for monomial, coefficient in polynomial.terms()
        ],
    }


def get_order_and_kernel(snapshot, n):
    raw_order = snapshot['old_orders'][str(n)]
    order = set(map(tuple, raw_order))
    require(len(order) == len(raw_order), 'duplicate strict relation')
    require(all(0 <= i < n and 0 <= j < n and i != j and (j, i) not in order for i, j in order), 'invalid strict order')
    require(all((i, k) in order for i, j in order for jj, k in order if j == jj), 'order is not transitive')
    raw_coefficients = snapshot['old_coefficients'][str(n)]
    coefficients = {(i, j): sp.Rational(c) for i, j, c in raw_coefficients}
    require(len(coefficients) == len(raw_coefficients), 'duplicate coefficient')
    require(set(coefficients) <= order, 'noncausal coefficient')
    return order, coefficients


def full_objective(n, coefficients):
    return 19*sum(WEIGHT[:n]) + sum(c*WEIGHT[j]*(Y[j]-Y[i])**2 for (i, j), c in coefficients.items())


def full_native_action(n, coefficients):
    return -sum(WEIGHT[:n])/2 - A*sum(c*WEIGHT[j]*(T[j]-T[i])**2 for (i, j), c in coefficients.items())/4


def direct_clock_gradient(site, coefficients):
    incoming = sum(c*WEIGHT[site]*(Y[site]-Y[i]) for (i, j), c in coefficients.items() if j == site)
    outgoing = sum(c*WEIGHT[j]*(Y[site]-Y[j]) for (i, j), c in coefficients.items() if i == site)
    return 2*(incoming+outgoing)


def direct_weight_gradient(site, coefficients):
    return sp.Integer(19)+sum(c*(Y[site]-Y[i])**2 for (i, j), c in coefficients.items() if j == site)


def expected_early_weight_gradients():
    return [sp.Integer(19),
            19+(Y[1]-Y[0])**2,
            19-9*(Y[2]-Y[0])**2+(Y[2]-Y[1])**2,
            19+16*(Y[3]-Y[0])**2-9*(Y[3]-Y[1])**2+(Y[3]-Y[2])**2]


def build(source):
    require(sp.__version__ == '1.14.0', 'deterministic register requires SymPy 1.14.0')
    raw = source.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == SOURCE_SHA256, 'pinned source hash changed')
    snapshot = json.loads(gzip.decompress(raw))
    require(tuple(snapshot['free_clock_sites_N23']) == OLD_FREE_Y, 'free old clock mask differs')
    require(tuple(snapshot['free_weight_sites_N23']) == OLD_FREE_W, 'free old weight mask differs')
    require(snapshot['density_constant'] == 19, 'density constant differs')
    require(tuple(snapshot['kernel_coefficients']) == (1, -9, 16, -8), 'geometric layer coefficients differ')
    order_old, kernel_old = get_order_and_kernel(snapshot, 23)
    geometric_old = {}
    for i, j in sorted(order_old):
        size = sum((i, k) in order_old and (k, j) in order_old for k in range(23))
        coefficient = (1, -9, 16, -8)[size] if size < 4 else 0
        if coefficient:
            geometric_old[i, j] = sp.Integer(coefficient)
    modifications = [[i, j, str(geometric_old.get((i, j), 0)), str(kernel_old.get((i, j), 0))]
                     for i, j in sorted(set(geometric_old)|set(kernel_old))
                     if geometric_old.get((i, j), 0) != kernel_old.get((i, j), 0)]
    expected_modifications = [
        [15, 16, '1', '99999999999/100000000000'],
        [16, 18, '1', '99999999999/100000000000'],
        [17, 18, '1', '99999999999/100000000000'],
        [18, 7, '1', '99999999999/100000000000'],
        [22, 7, '1', '-81/8'],
        [22, 21, '1', '101'],
    ]
    require(modifications == expected_modifications, 'six archived modifications differ')
    families = {}
    early_components = {}
    counter = {name: 0 for name in (
        'native_action_coordinate_identities', 'boundary_full_derivative_identities',
        'boundary_stratum_commutation_identities', 'boundary_native_normalization_identities',
        'early_weight_identity_checks', 'all_clock_shift_polynomial_identities',
        'all_clock_gradient_balance_identities', 'held_free_clock_balance_identities',
        'joint_first_variation_identities', 'early_held_only_cancellation_identities',
        'early_pair_weight_equality_identities', 'early_pair_clock_difference_identities')}
    for n in (25, 26):
        order, coefficients = get_order_and_kernel(snapshot, n)
        terminal = n-1
        births = tuple(range(23, terminal))
        free_y = OLD_FREE_Y+births
        free_w = OLD_FREE_W+births
        held_y = EARLY+LATE+(terminal,)
        held_w = EARLY+LATE+(terminal,)
        require(set(free_y).isdisjoint(held_y) and set(free_y)|set(held_y) == set(range(n)), 'clock role partition failed')
        require(set(free_w).isdisjoint(held_w) and (set(free_w)|set(held_w)).isdisjoint(NULL_W), 'weight role overlap')
        require(set(free_w)|set(held_w)|set(NULL_W) == set(range(n)), 'weight role partition failed')
        require(len(free_y)+len(free_w) == (28 if n == 25 else 30), 'wrong free dimension')
        require({pair for pair in order if pair[0] < 23 and pair[1] < 23} == order_old, 'old order restriction changed')
        require({pair: c for pair, c in coefficients.items() if pair[0] < 23 and pair[1] < 23} == kernel_old, 'old kernel restriction changed')
        require(all(i in EARLY for i, j in order if j in EARLY), 'early collar is not an initial ideal')
        require(any(i not in EARLY+LATE and j in EARLY+LATE for i, j in order), 'full old collar unexpectedly initial')
        require(all((i, j) not in order for i in births for j in births), 'birth sites not incomparable')
        require(not any(i == terminal for i, j in order), 'terminal has future successors')
        q_unrestricted = full_objective(n, coefficients)
        native_unrestricted = full_native_action(n, coefficients)
        q_restricted = sp.expand(q_unrestricted.subs(NULL_SUBS))
        native_to_raw = {T[i]: SCALE*Y[i] for i in range(n)}
        normalized_native = native_unrestricted.subs(native_to_raw, simultaneous=True).subs(A, sp.Rational(2, 19)/SCALE**2)
        exact(q_unrestricted, -38*normalized_native, 'full native/raw normalization')
        counter['native_action_coordinate_identities'] += 1
        terminal_rename = {Y[terminal]: TAU, WEIGHT[terminal]: W}
        boundary_slots = [('clock', i) for i in EARLY]+[('weight', i) for i in EARLY]+[('clock', i) for i in LATE]+[('weight', i) for i in LATE]+[('clock', terminal), ('weight', terminal)]
        records = []
        full_derivatives = {}
        for label, (kind, site) in zip(BOUNDARY_LABELS, boundary_slots):
            variable = Y[site] if kind == 'clock' else WEIGHT[site]
            differentiated = sp.diff(q_unrestricted, variable).subs(NULL_SUBS)
            explicit = (direct_clock_gradient(site, coefficients) if kind == 'clock' else direct_weight_gradient(site, coefficients)).subs(NULL_SUBS)
            exact(differentiated, explicit, f'{n} {label} full derivative')
            counter['boundary_full_derivative_identities'] += 1
            exact(differentiated, sp.diff(q_restricted, variable), f'{n} {label} fixed stratum commutation')
            counter['boundary_stratum_commutation_identities'] += 1
            native_variable = T[site] if kind == 'clock' else WEIGHT[site]
            native_covector = -sp.diff(native_unrestricted, native_variable).subs(NULL_SUBS)
            native_covector = native_covector.subs(native_to_raw, simultaneous=True).subs(A, sp.Rational(2, 19)/SCALE**2)
            raw_covector = differentiated/38
            exact(native_covector, raw_covector/SCALE if kind == 'clock' else raw_covector, f'{n} {label} native covector')
            counter['boundary_native_normalization_identities'] += 1
            named_covector = sp.expand(raw_covector.subs(terminal_rename, simultaneous=True))
            full_derivatives[label] = named_covector
            records.append({'label': label, 'kind': kind, 'source_site': site,
                            'raw_covector': polynomial_record(named_covector),
                            'native_covector': sp.sstr(named_covector/SCALE if kind == 'clock' else named_covector),
                            'derivative_of_full_Q': sp.sstr(sp.expand(38*named_covector))})
        for i, expected in zip(EARLY, expected_early_weight_gradients()):
            exact(38*full_derivatives[f'w{i}'], expected, f'{n} early weight {i}')
            counter['early_weight_identity_checks'] += 1
        clock_gradients = [sp.diff(q_restricted, Y[i]) for i in range(n)]
        h = sp.Symbol('h')
        exact(q_restricted.subs({Y[i]: Y[i]+h for i in range(n)}, simultaneous=True), q_restricted, 'common clock shift of full action')
        counter['all_clock_shift_polynomial_identities'] += 1
        exact(sum(clock_gradients), 0, 'all clocks exact gradient balance')
        counter['all_clock_gradient_balance_identities'] += 1
        held_sum = sum(full_derivatives[f'y{i}'] for i in EARLY+LATE)+full_derivatives['tau']
        free_sum = sum(clock_gradients[i] for i in free_y).subs(terminal_rename, simultaneous=True)
        exact(38*held_sum, -free_sum, 'held clock reactions versus full free stationarity')
        counter['held_free_clock_balance_identities'] += 1
        # Verify the actual polynomial first variation with all active arguments
        # independent. The on-shell envelope step is the subsequently stated
        # mathematical consequence of the already-certified free stationarity.
        active = tuple(Y[:n])+tuple(WEIGHT[i] for i in range(n) if i not in NULL_W)
        directions = sp.symbols(f'd0:{len(active)}')
        epsilon = sp.Symbol('epsilon')
        varied = q_restricted.subs({x: x+epsilon*d for x, d in zip(active, directions)}, simultaneous=True)
        first_variation = sp.diff(varied, epsilon).subs(epsilon, 0)
        chain_variation = sum(sp.diff(q_restricted, x)*d for x, d in zip(active, directions))
        exact(first_variation, chain_variation, 'full joint first variation')
        counter['joint_first_variation_identities'] += 1
        free_symbols = {Y[i] for i in free_y}|{WEIGHT[i] for i in free_w}
        boundary_symbols = {Y[i] for i in EARLY+LATE}|{WEIGHT[i] for i in EARLY+LATE}|{TAU, W}
        early_components[n] = {'components': full_derivatives, 'free_symbols': free_symbols,
                               'boundary_symbols': boundary_symbols}
        families[f'N{n}'] = {
            'N': n, 'kernel': 'archived_pairs', 'terminal_site': terminal,
            'birth_sites': list(births),
            'free_clock_sites': list(free_y), 'free_weight_sites': list(free_w),
            'held_clock_sites': list(held_y), 'held_weight_sites': list(held_w),
            'fixed_zero_weight_stratum': list(NULL_W),
            'boundary_labels': BOUNDARY_LABELS, 'boundary_components': records,
            'full_stratum_objective': sp.sstr(q_restricted.subs(terminal_rename, simultaneous=True)),
            'strict_order_relation_count': len(order),
            'archived_nonzero_pair_count': len(coefficients),
            'early_set_is_initial_ideal': True, 'whole_old_held_collar_is_initial_ideal': False,
            'full_clock_shift_identity': 'sum_all_clock_sites(dQ/dy_i)=0',
            'off_shell_boundary_balance': '38*(sum_early(p_y)+sum_late(p_y)+p_tau)=-sum_free_clock_sites(dQ/dy_i)',
            'on_shell_boundary_balance': 'sum_early(p_y)+sum_late(p_y)+p_tau=0',
            'on_shell_requires_all_free_clock_equations': True,
            'tau_and_y7_are_separate_symbols': True,
        }
    pairs = {'clock_differences': [], 'weight_equalities': []}
    for i in EARLY:
        label = f'y{i}'
        parts = {}
        for n in (25, 26):
            record = early_components[n]
            expression = record['components'][label]
            common = sum(term for term in sp.Add.make_args(sp.expand(expression)) if term.free_symbols <= record['boundary_symbols'])
            remainder = sp.expand(expression-common)
            rename_free = {symbol: sp.Symbol(f'{symbol}_N{n}') for symbol in record['free_symbols']}
            parts[n] = {'common': common, 'full': expression.subs(rename_free, simultaneous=True),
                        'remainder': remainder.subs(rename_free, simultaneous=True)}
        exact(parts[25]['common'], parts[26]['common'], f'{label} common held-only part')
        counter['early_held_only_cancellation_identities'] += 1
        difference = sp.expand(parts[26]['full']-parts[25]['full'])
        reduced_difference = sp.expand(parts[26]['remainder']-parts[25]['remainder'])
        exact(difference, reduced_difference, f'{label} shared-parameter cancellation')
        counter['early_pair_clock_difference_identities'] += 1
        pairs['clock_differences'].append({
            'component': label, 'direction': 'N26_MINUS_N25',
            'shared_boundary_only_term': polynomial_record(parts[25]['common']),
            'cancelled_difference': polynomial_record(reduced_difference),
            'algebraic_identity': reduced_difference == 0,
            'comparison_status': 'EXACT_EQUAL' if reduced_difference == 0 else 'INTERVAL_COMPARISON_REQUIRED',
            'native_clock_difference': 'raw_clock_difference/s, with the same positive s in both histories',
        })
        weight = f'w{i}'
        exact(early_components[26]['components'][weight], early_components[25]['components'][weight], f'{weight} exact equality')
        counter['early_pair_weight_equality_identities'] += 1
        pairs['weight_equalities'].append({'component': weight,
                                          'common_covector': polynomial_record(early_components[25]['components'][weight]),
                                          'difference': '0', 'comparison_status': 'EXACT_EQUAL',
                                          'scope': 'Identical early held clock tuple; no interval subtraction is used.'})
    require(counter['boundary_full_derivative_identities'] == 36, 'boundary count')
    require(counter['early_weight_identity_checks'] == 8, 'early identity count')
    require(counter['boundary_native_normalization_identities'] == 36, 'native normalization count')
    result = {
        'schema': 'native_early_boundary_covector_theory_v0_1',
        'status': 'PASS_EXACT_BOUNDARY_DERIVATIVES_NORMALIZATION_AND_IDENTITIES',
        'source_snapshot_sha256': SOURCE_SHA256,
        'source_publication_commit': SOURCE_COMMIT,
        'source_snapshot_internal_commit': snapshot['source_commit'],
        'sympy_version': sp.__version__,
        'scope': 'Only the frozen archived_pairs mathematical action at N25/N26; no pure_BD certificate transfer.',
        'six_old_kernel_modifications_pure_then_archived': modifications,
        'normalization': {
            'native_action': 'S(T,w)=-sum(w)/2-a*sum(kappa_ij*w_j*(T_j-T_i)^2)/4, up to terms independent of the varied T,w',
            'scaled_action': 'Q(y,w)=-38*S(s*y,w)=19*sum(w)+sum(kappa_ij*w_j*(y_j-y_i)^2)',
            'scale': 's>0; a>0; s^2=2/(19*a); a and s held during the boundary variations',
            'raw_clock_covector': 'p_y=(partial Q/partial y)/38 at the full free stationary solution',
            'native_clock_covector': 'p_T=p_y/s',
            'weight_covector': 'p_w=(partial Q/partial w)/38',
            'negative_action_differential_convention': 'p=-d S_on',
            'no_numerical_scale_is_chosen': True,
        },
        'envelope_theorem': {
            'hypothesis': 'At each certified full free root, the full free Jacobian/Hessian is nonsingular, with the fixed zero-weight stratum and 18 boundary argument slots maintained.',
            'local_branch': 'The implicit function theorem gives a local smooth free solution z_star(b); uniqueness in the original full box identifies its certified germ.',
            'identity': 'd_b Q(z_star(b),b)=partial_b Q+sum_z(partial_z Q)*(partial_b z_star)=partial_b Q',
            'reason_interior_term_vanishes': 'Every originally free derivative partial_z Q vanishes at the full stationary solution, including clocks with fixed zero weights.',
            'boundary_reactions_are_not_free_equations': True,
            'no_global_branch_or_physical_evolution_claim': True,
        },
        'boundary_labels': BOUNDARY_LABELS,
        'families': families,
        'pair_comparison': pairs,
        'comparison_rules': {
            'direction': 'N26_MINUS_N25',
            'parameter_domain': 'X25 x X26 x P with one shared held old parameter tuple P and the same terminal (tau,W) and scale.',
            'null_free_interval': 'UNIFORMLY_SEPARATED',
            'symbolic_identity': 'EXACT_EQUAL',
            'zero_containing_outer_interval': 'OPEN; neither equality nor existence of an equality parameter follows.',
            'only_eight_discrete_terminal_weights': True,
        },
        'check_counts': counter,
        'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN',
        'physical_boundary_impulse': 'NOT_DERIVED', 'physical_material_transfer': 'NOT_DERIVED',
        'common_physical_initial_preparation': 'NOT_PROVED',
    }
    sources = {
        'schema': 'native_early_boundary_covector_theory_sources_v0_1',
        'sources': [{'repository': 'thomasmgfeller/x6-spectral-astrolabium',
                     'commit': SOURCE_COMMIT, 'repository_path': SOURCE_REPO_PATH,
                     'bundled_path': 'quellen/vorstudie/quellen/Stationaritaetsdaten.json.gz',
                     'bytes': len(raw), 'sha256': SOURCE_SHA256,
                     'git_blob_sha1': hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest(),
                     'role': 'Raw strict orders, exact archived coefficients and fixed-stratum masks; no source implementations are imported.'}],
    }
    return result, sources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=HERE.parent/'quellen/vorstudie/quellen/Stationaritaetsdaten.json.gz')
    parser.add_argument('--output', type=Path, default=HERE/'Theorieregister.json')
    parser.add_argument('--sources-output', type=Path, default=HERE/'Quellen.json')
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--write', action='store_true')
    modes.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result, sources = build(args.source)
    data, source_data = encoded(result), encoded(sources)
    if args.write:
        args.output.write_bytes(data)
        args.sources_output.write_bytes(source_data)
    else:
        require(args.output.read_bytes() == data, 'theory register does not reproduce byte-for-byte')
        require(args.sources_output.read_bytes() == source_data, 'source register does not reproduce byte-for-byte')
    print(json.dumps({'status': result['status'], 'boundary_components': 36,
                      'early_weight_identity_checks': 8, 'exact_early_weight_pair_equalities': 4,
                      'clock_difference_direction': 'N26_MINUS_N25',
                      'theory_sha256': hashlib.sha256(data).hexdigest(),
                      'source_register_sha256': hashlib.sha256(source_data).hexdigest()}, sort_keys=True))


if __name__ == '__main__':
    main()
