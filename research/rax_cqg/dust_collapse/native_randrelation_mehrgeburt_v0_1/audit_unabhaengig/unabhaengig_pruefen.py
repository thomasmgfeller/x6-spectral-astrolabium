#!/usr/bin/env python3
"""Independent native boundary-relation audit from the original order snapshot.

No study/audit implementation is imported. Full actions, coefficients,
derivatives and critical-family certificates are reconstructed here.
The default is read-only; --write builds this audit's own result register.
Synthetic controls are implementation checks, not stationary old solutions.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import gzip
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SNAPSHOT_SHA = 'd81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f'
K = (3, 4, 5, 6, 15, 16, 17, 19, 20, 21, 22)
MAXIMAL_PAST = (4, 5, 6, 21)
LAYER = (1, -9, 16, -8)
T = sp.symbols('T0:26')
WEIGHT = sp.symbols('w0:26')
a = sp.Symbol('a', positive=True)


def require(value, message):
    if not value:
        raise AssertionError(message)


def equal(left, right=0):
    require(sp.cancel(sp.expand(left - right)) == 0, 'Polynomial/rational identity failed')


def exact_text(expression):
    return str(sp.factor(expression))


def encode(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode()


def order_coefficients(snapshot, n):
    order = set(map(tuple, snapshot['old_orders'][str(n)]))
    require(all(0 <= i < n and 0 <= j < n and i != j for i, j in order), 'Invalid order')
    require(all((i, k) in order for i, j in order for jj, k in order if j == jj), 'Not transitively closed')
    geometric = {}
    intervals = {}
    for i, j in sorted(order):
        middle = tuple(k for k in range(n) if (i, k) in order and (k, j) in order)
        intervals[i, j] = middle
        geometric[i, j] = sp.Integer(LAYER[len(middle)] if len(middle) < 4 else 0)
    archived = {(i, j): sp.Rational(c) for i, j, c in snapshot['old_coefficients'][str(n)]}
    require(set(archived) <= order, 'Archived noncausal coefficient')
    return order, geometric, archived, intervals


def full_action(n, coefficients):
    # Construct the full action, not only a hardcoded extension polynomial.
    result = -sum(WEIGHT[:n]) / 2
    for (i, j), coefficient in coefficients.items():
        result -= a * WEIGHT[j] * coefficient * (T[j] - T[i]) ** 2 / 4
    return sp.expand(result)


def coefficients_record(row):
    return {str(k): str(row.get(k, 0)) for k in K}


def generic_certificates():
    # A quadratic normal form derived from the source rows below; these
    # identities do not choose any physical old or terminal parameters.
    B, C, x, w, t, W, r, s = sp.symbols('B C x w t W r s')
    A = 18 * x ** 2 - 2 * B * x + C
    block = -w / 2 - a * (w * A + W * (t - x) ** 2) / 4
    F = sp.Matrix([sp.diff(block, x), sp.diff(block, w)])
    equal(F[0], -a * (w * (18*x-B) + W*(x-t)) / 2)
    equal(F[1], -a * (18*x*x-2*B*x+C+2/a) / 4)
    discriminant = B*B-18*(C+2/a)
    equal(18*(18*x*x-2*B*x+C+2/a), (18*x-B)**2-discriminant)
    # Parameterize the critical root polynomial first, before any division.
    c_critical = -2/a - 18*r*r + 2*B*r
    denominator = 18*r-B
    solution_weight = W*(t-r)/denominator
    critical = {x: r, w: solution_weight, C: c_critical}
    for f in F:
        equal(f.subs(critical, simultaneous=True))
    H = F.jacobian([x, w])
    expected = sp.Matrix([[-a*(18*w+W)/2, -a*(18*x-B)/2],
                          [-a*(18*x-B)/2, 0]])
    for entry in H-expected:
        equal(entry)
    equal(H.det(), -a*a*(18*x-B)**2/4)
    H2 = sp.diag(H, H)
    equal(H2.det(), a**4*(18*x-B)**4/16)
    # The full d_(b,u)F contains this Hessian as its inner-variable minor.
    # This is a direct full-rank certificate on the admitted simple branch.
    collision = {x: B/18, C: B*B/18-2/a}
    equal(F[1].subs(collision, simultaneous=True))
    equal(F[0].subs(collision, simultaneous=True), a*W*(t-B/18)/2)
    equal(F[0].subs({x: t}), -a*w*(18*t-B)/2)
    equal(F[0].subs({W: 0}), -a*w*(18*x-B)/2)
    equal(F[0].subs({w: 0}), a*W*(t-x)/2)

    # Direct proof that the boundary response is minus dS_reduced, with
    # d r / d b_i = c_i(r-b_i)/(18r-B). No external Morse-family theorem.
    ci, cj, di, bi, bj, multiplicity = sp.symbols('ci cj di bi bj m')
    dr_i = ci*(r-bi)/s
    dr_j = cj*(r-bj)/s
    w_star = W*(t-r)/s
    ds_i = 18*dr_i-ci
    ds_j = 18*dr_j-cj
    dw_i = -W*dr_i/s-W*(t-r)*ds_i/s**2
    dw_j = -W*dr_j/s-W*(t-r)*ds_j/s**2
    p_i = -a*(multiplicity*w_star*ci*(r-bi)+W*di*(t-bi))/2
    d_reduced_i = a*W*(di*(t-bi)+multiplicity*(t-r)*dr_i)/2
    equal(p_i, -d_reduced_i)
    dp_i_j = -a*multiplicity*ci*(dw_j*(r-bi)+w_star*dr_j)/2
    dp_j_i = -a*multiplicity*cj*(dw_i*(r-bj)+w_star*dr_i)/2
    equal(dp_i_j, dp_j_i)

    # Original reduced equations distinguish discarded boundary/domain cases.
    domain_controls = {
        'negative_terminal_weight_has_algebraic_solution_but_is_excluded':
            {a: 1, B: 0, C: -20, t: 2, W: -1, x: -1, w: sp.Rational(1, 6)},
        'double_root_at_clock_collision_is_algebraic_but_is_excluded':
            {a: 1, B: 0, C: -2, t: 0, W: 1, x: 0, w: 2},
        'simple_root_at_clock_collision_forces_zero_internal_weight':
            {a: 1, B: 0, C: -20, t: 1, W: 1, x: 1, w: 0},
    }
    for control in domain_controls.values():
        for f in F:
            equal(f.subs(control))
    return {
        'critical_equations': [str(sp.factor(f)) for f in F],
        'inner_hessian': [[str(e) for e in row] for row in H.tolist()],
        'one_pair_determinant': '-a**2*(18*x-B)**2/4',
        'two_pair_determinant_on_equal_branch': 'a**4*(18*r-B)**4/16',
        'critical_substitution': 'C=-2/a-18*r**2+2*B*r; w=W*(t-r)/(18*r-B)',
        'double_root_original_clock_equation': 'a*W*(t-B/18)/2, strictly positive in the open domain',
        'zero_gap_original_clock_equation': '-a*w*(18*t-B)/2',
        'zero_terminal_weight_original_clock_equation': '-a*w*(18*x-B)/2; if w>0, a>0 it forces 18*x-B=0, and the density equation then forces D=0. This terminal boundary is excluded.',
        'zero_internal_weight_original_clock_equation': 'a*W*(t-x)/2>0 when a,W>0 and t>x; no admissible critical point.',
        'regularity': 'On the admissible branch D>0, H_uu is invertible; its minor certifies full rank of d_(b,u)F.',
        'lagrangian_certificate': 'p=-d_b S_reduced; the response Jacobian is symmetric; a smooth section over the open admissible base has dimension |K|=11.',
        'synthetic_reduced_domain_control_count': len(domain_controls),
        'synthetic_reduced_domain_controls': {
            label: {str(k): str(v) for k, v in values.items()}
            for label, values in domain_controls.items()
        },
        'domain_control_scope': 'Algebraic normal-form controls only; not realizability claims for full old boundary data or physical preparations.',
    }


def study(source):
    raw = source.read_bytes()
    require(sha256(raw).hexdigest() == SNAPSHOT_SHA, 'Source snapshot identity changed')
    snapshot = json.loads(gzip.decompress(raw))
    old_order, old_geometric, old_archived, _ = order_coefficients(snapshot, 23)
    old_actions = {'pure_BD': full_action(23, old_geometric),
                   'archived_pairs': full_action(23, old_archived)}
    records = {}
    direct_branch_covectors = {}
    derivative_count = 0
    for n in (25, 26):
        order, geometric, archived, intervals = order_coefficients(snapshot, n)
        require({(i, j) for i, j in order if i < 23 and j < 23} == old_order,
                'Old restriction changed')
        require(not any(i >= 23 and j < 23 for i, j in order), 'Old block not initial ideal')
        deltas = {}
        for family, coefficients in [('pure_BD', geometric), ('archived_pairs', archived)]:
            deltas[family] = sp.expand(full_action(n, coefficients)-old_actions[family])
        equal(deltas['pure_BD'], deltas['archived_pairs'])
        delta = deltas['pure_BD']
        intermediates = tuple(range(23, n-1))
        terminal = n-1
        row = {i: geometric.get((i, intermediates[0]), sp.Integer(0)) for i in range(23)}
        terminal_row = {i: geometric.get((i, terminal), sp.Integer(0)) for i in range(23)}
        require(sum(row.values()) == 18, 'Wrong quadratic coefficient')
        require(all(row == {i: geometric.get((i, z), sp.Integer(0)) for i in range(23)}
                    for z in intermediates), 'Intermediate rows differ')
        require(all(geometric.get((z, terminal)) == 1 for z in intermediates), 'Missing new-new coupling')
        require(all((z, zz) not in order for z in intermediates for zz in intermediates),
                'Intermediate clocks are not independent incomparable events')
        past = sorted(i for i in range(23) if (i, intermediates[0]) in order)
        maximal = tuple(i for i in past if not any((i, j) in order for j in past))
        require(maximal == MAXIMAL_PAST, 'Kinematic maximal past changed')
        require(all(sorted(i for i in range(23) if (i, z) in order) == past for z in range(23,n)),
                'Old kinematic predecessor sets differ')
        B = sum(row[i]*T[i] for i in range(23))
        C = sum(row[i]*T[i]**2 for i in range(23))
        D_terminal = sum(terminal_row[i]*(T[terminal]-T[i])**2 for i in range(23))
        compact = -sum(WEIGHT[23:n])/2 - a*(
            sum(WEIGHT[z]*(18*T[z]**2-2*B*T[z]+C) for z in intermediates)
            + WEIGHT[terminal]*(D_terminal+sum((T[terminal]-T[z])**2 for z in intermediates)))/4
        equal(delta, compact)
        free_vars = tuple(v for z in intermediates for v in (T[z], WEIGHT[z]))
        F = sp.Matrix([sp.diff(delta, v) for v in free_vars])
        H = F.jacobian(free_vars)
        expected_blocks = [sp.Matrix([
            [-a*(18*WEIGHT[z]+WEIGHT[terminal])/2, -a*(18*T[z]-B)/2],
            [-a*(18*T[z]-B)/2, 0]]) for z in intermediates]
        for entry in H-sp.diag(*expected_blocks):
            equal(entry)
        full_dF = F.jacobian(tuple(T[i] for i in K)+free_vars)
        require(full_dF[:, len(K):] == H, 'Full differential does not contain Hessian minor')
        covector = {}
        for i in range(23):
            expected_p = -a*(sum(WEIGHT[z]*row[i]*(T[z]-T[i]) for z in intermediates)
                             + WEIGHT[terminal]*terminal_row[i]*(T[terminal]-T[i]))/2
            equal(-sp.diff(delta,T[i]), expected_p)
            equal(sp.diff(delta,WEIGHT[i]))
            derivative_count += 2
            if i in K:
                covector[str(i)] = exact_text(expected_p)
            else:
                equal(expected_p)
        actual_support = tuple(i for i in range(23) if sp.diff(delta,T[i]) != 0)
        require(actual_support == K, 'Old action support changed')
        branch_r = sp.Symbol('r')
        branch_w = sp.Symbol('w'+str(n))
        branch_t = sp.Symbol('tau'+str(n))
        branch_W = sp.Symbol('W'+str(n))
        branch_subs = {T[terminal]:branch_t, WEIGHT[terminal]:branch_W}
        branch_subs.update({T[z]:branch_r for z in intermediates})
        branch_subs.update({WEIGHT[z]:branch_w for z in intermediates})
        direct_branch_covectors[n] = {
            i:sp.diff(-delta,T[i]).subs(branch_subs, simultaneous=True) for i in (15,16)
        }
        q_t = -a*WEIGHT[terminal]*(sum(terminal_row[i]*(T[terminal]-T[i]) for i in range(23))
                                  + sum(T[terminal]-T[z] for z in intermediates))/2
        q_W = -sp.Rational(1,2)-a*(D_terminal+sum((T[terminal]-T[z])**2 for z in intermediates))/4
        equal(sp.diff(delta,T[terminal]), q_t)
        equal(sp.diff(delta,WEIGHT[terminal]), q_W)
        derivative_count += 2
        # Exact centered differences are exact derivatives for each variable:
        # each full action has degree <=2 in a clock and <=1 in each weight.
        h = sp.Symbol('h', nonzero=True)
        for v in free_vars+tuple(T[i] for i in K)+(T[terminal],WEIGHT[terminal]):
            finite = (delta.subs(v,v+h)-delta.subs(v,v-h))/(2*h)
            equal(finite,sp.diff(delta,v))
            derivative_count += 1
        records['N'+str(n)] = {
            'order_pair_count': len(order),
            'new_free_variables': [str(v) for v in free_vars],
            'intermediate_multiplicity': len(intermediates),
            'old_kinematic_predecessors': past,
            'maximal_old_predecessors': list(maximal),
            'old_action_support': list(K),
            'intermediate_coefficients': coefficients_record(row),
            'terminal_old_coefficients': coefficients_record(terminal_row),
            'new_new_pairs': [[z, terminal, '1'] for z in intermediates],
            'intermediate_coefficient_sum': 18,
            'terminal_old_coefficient_sum': str(sum(terminal_row.values())),
            'B': exact_text(B), 'C': exact_text(C),
            'terminal_old_quadratic': exact_text(D_terminal),
            'old_covector_before_substitution': covector,
            'held_terminal_clock_gradient_q': exact_text(q_t),
            'held_terminal_weight_gradient_q': exact_text(q_W),
            'free_equations': [exact_text(f) for f in F],
            'inner_hessian_determinant': exact_text(H.det()),
            'full_differential_shape': list(full_dF.shape),
            'full_differential_inner_minor_is_hessian': True,
            'delta_equal_between_complete_kernel_families': True,
        }
    generic = generic_certificates()
    # A conditional consequence of the same complete covectors, not a new
    # dynamical experiment or a renewed frozen-stationary-history test.
    r, w_star, b15 = sp.symbols('r w_star b15')
    require(all(records[name]['intermediate_coefficients']['15']=='-8'
                and records[name]['terminal_old_coefficients']['15']=='0'
                for name in ('N25','N26')), 'Common-history certificate coefficients changed')
    p25 = -a*records['N25']['intermediate_multiplicity']*w_star*(-8)*(r-b15)/2
    p26 = -a*records['N26']['intermediate_multiplicity']*w_star*(-8)*(r-b15)/2
    equal(p26,2*p25)
    equal(p26-p25,4*a*w_star*(r-b15))
    # Stronger consequence: terminal parameters need not agree. Re-use the
    # direct full-action gradients, then substitute their unique inner branch.
    r, w25, w26, W25, tau25 = sp.symbols('r w25 w26 W25 tau25')
    p25_direct, p26_direct = direct_branch_covectors[25], direct_branch_covectors[26]
    equal(p25_direct[15]-p26_direct[15],4*a*(r-T[15])*(w25-2*w26))
    equal((p25_direct[16]-p26_direct[16]).subs(w25,2*w26),4*a*W25*(tau25-T[16]))
    Xi25 = (r-T[15])*p25_direct[16]+2*(r-T[16])*p25_direct[15]
    Xi26 = (r-T[15])*p26_direct[16]+2*(r-T[16])*p26_direct[15]
    equal(Xi25,4*a*W25*(tau25-T[16])*(r-T[15]))
    equal(Xi26)
    return {
        'schema_version': 'independent_native_boundary_v0_1',
        'execution_status': 'PASS',
        'source_sha256': SNAPSHOT_SHA,
        'source_internal_provenance_commit': snapshot['source_commit'],
        'sympy_version': sp.__version__,
        'implementation': 'Direct complete-order reconstruction and full-action differentiation; no sibling implementation imports.',
        'geometries': records,
        'generic_certificates': generic,
        'verified_derivative_identities': derivative_count,
        'admissibility': {
            'held_parameters': 'a>0, W>0, t; all old clocks preserve all old strict relations',
            'D': 'B**2-18*(C+2/a)',
            'L': 'max(T4,T5,T6,T21)',
            'necessary_and_sufficient': 'D>0 and L<(B+sqrt(D))/18<t',
            'unique_solution': 'Every intermediate x=r=(B+sqrt(D))/18; every intermediate w=W*(t-r)/sqrt(D)',
            'no_unordered_extra_constraint': 'N26 intermediate events are incomparable; their equal solution clocks are allowed.',
            'radical_free_upper': 'q=18*t-B>0 and D<q**2',
            'radical_free_lower': 'For each k in {4,5,6,21}: v=18*T_k-B<=0, or v>0 and D>v**2.',
            'radical_free_common': 'D>0, a>0, W>0 and every old strict relation.',
            'negative_D': 'No real roots of the original weight equation.',
            'zero_D': 'The original clock equation equals a*W*(t-B/18)/2>0 in the open domain.',
            'lower_root': 'Its denominator is -sqrt(D)<0, forcing a negative weight when t>x and W>0.',
            'zero_terminal_or_internal_weight': 'Outside the declared strictly positive domain; no physical vacuum claim.',
            'clock_collisions': 'Outside the strict-order domain, including endpoint equality in the bounds.',
        },
        'branch_classification': {
            'admissible_branches': 'Exactly one where the necessary and sufficient inequalities hold; zero otherwise.',
            'interior_singular_critical_points': 0,
            'local_hessian_inertia': {'N25':[1,1], 'N26':[2,2]},
            'full_critical_differential_ranks': {'N25':2,'N26':4},
            'lagrangian': 'A global exact smooth graph over its open admissible b-domain for fixed allowed terminal and kinematic data; no assertion that the domain is connected.',
        },
        'common_complete_old_history_corollary': {
            'assumptions': 'Identical complete old T,w and the same named old kernel, scale a>0, terminal clock t and positive terminal weight W; both conditional branches admissible.',
            'p25_T15': '4*a*w*(r-T15)>0',
            'p26_T15': '8*a*w*(r-T15)=2*p25_T15',
            'necessary_gluing': 'The same old derivative partial_T15 S_O cannot equal both distinct covectors.',
            'verdict': 'NO_COMMON_COMPLETE_OLD_STATE_FOR_BOTH_GLUINGS_AT_SAME_TERMINAL_DATA',
            'old_stationarity_assumed': False,
            'held_v3': 'The same factor two occurs at held v3, but no new free gluing equation is imposed there.',
            'scope': 'Does not exclude a smaller common initial ideal, different old states or terminal data, or a separately defined physical initial-value theory.',
        },
        'different_terminal_common_old_history_corollary': {
            'assumptions': 'Identical complete old T,w, the same named old kernel and scale a>0. Terminal data may differ between N25 and N26, but remain independently held, strictly positive in weight and strictly after each admissible intermediate clock.',
            'same_intermediate_clock': 'r depends only on the common old clocks and a, so r25=r26.',
            'p15_equality_factor': 'p25_15-p26_15=4*a*(r-T15)*(w25-2*w26)',
            'p16_difference_after_p15_equality': '4*a*W25*(tau25-T16)>0',
            'division_free_separator': 'Xi=(r-T15)*p16+2*(r-T16)*p15',
            'Xi_N25': '4*a*W25*(tau25-T16)*(r-T15)>0',
            'Xi_N26': '0',
            'source_gradient_certificate': 'All four equalities are checked directly from the independently reconstructed complete-action gradients after substitution of the unique critical branch.',
            'necessary_gluing': 'The identical old action derivative at the two free clocks T15 and T16 cannot equal both disjoint conditional covector responses.',
            'verdict': 'NO_COMMON_COMPLETE_OLD_STATE_FOR_BOTH_GLUINGS_EVEN_WITH_DISTINCT_POSITIVE_TERMINAL_DATA',
            'old_stationarity_assumed': False,
            'scope': 'No claim about smaller common initial ideals, different old states or kernels, terminal pullbacks that change the fixed-parameter variations, added interactions, or a separately defined physical initial-value theory.',
        },
        'scope': 'Conditional finite-model boundary relation. No old stationary solution, gluing, common physical preparation or physical impulse is established.',
        'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=HERE.parent/'quellen'/'Stationaritaetsdaten.json.gz')
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    require(not (args.check and args.write), 'Choose --check or --write')
    result = study(args.source)
    raw = encode(result)
    register = HERE/'Unabhaengiges_Register.json'
    if args.write:
        register.write_bytes(raw)
    else:
        require(register.read_bytes() == raw, 'Independent audit register differs')
    print(json.dumps({'status':'PASS','geometries':2,'verified_derivative_identities':result['verified_derivative_identities'],
                      'admissible_branches':'ZERO_OR_ONE','interior_singular_critical_points':0,
                      'register_sha256':sha256(raw).hexdigest()}, sort_keys=True))


if __name__ == '__main__':
    main()
