#!/usr/bin/env python3
"""Exact full-action Hessian, residual map and boundary-response certificates.

Reads only the pinned raw JSON snapshot and the frozen contracts. No prior
or parallel scientific implementation is imported. Default/--check is a
read-only, byte-for-byte reproduction of the two deterministic JSON files.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import itertools
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SOURCE_COMMIT = 'c33e9d85711ee13654dcc49cbf4957b2d3f1df43'
SNAPSHOT_SHA = 'd81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f'
PLAN_SHA = '318099ba239af992ecaca7f957e287261664759b90bc923dcfb66081fcf4f257'
ARITHMETIC_SHA = '08d694af1a467b2db2564347fcf9873523aee32e122c635a0a165772c9fd2792'
CONTRACT_SHA = '9d30a81ce240324fcc1e0f8cd90cc6bb918b725191e0d3a31c8fc83189d46010'
EARLY = (0, 1, 2, 3)
LATE = (7, 8, 9, 10)
OLD_FREE_Y = (4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22)
OLD_FREE_W = (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21)
NULL_W = (15, 17, 20, 22)
Y = sp.symbols('y0:26')
WEIGHT = sp.symbols('w0:26')
NATIVE_T = sp.symbols('T0:26')
TAU, W = sp.symbols('tau W')
SCALE = sp.Symbol('s', positive=True)
COUPLING = sp.Symbol('a', positive=True)
BOUNDARY = tuple(Y[i] for i in EARLY)+tuple(WEIGHT[i] for i in EARLY)+tuple(Y[i] for i in LATE)+tuple(WEIGHT[i] for i in LATE)+(TAU, W)
TARGET_ROWS = (0, 1, 2, 3)
TARGET_COLUMNS = tuple(range(8, 18))
EARLY_WEIGHT_ROWS = (4, 5, 6, 7)
BOUNDARY_CLOCK_POSITIONS = (0, 1, 2, 3, 8, 9, 10, 11, 16)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def exact(left, right=0, label='scalar identity'):
    require(sp.cancel(sp.expand(left-right)) == 0, label)


def matrix_exact(left, right, label, counts=None, count_key=None):
    require(left.shape == right.shape, label+' shape')
    for entry in left-right:
        exact(entry, 0, label)
    if counts is not None:
        counts[count_key] += left.rows*left.cols


def abstract_zero(expression, shape, label):
    value = sp.simplify(sp.expand(expression))
    require(value.shape == shape, label+' shape')
    if isinstance(value, sp.BlockMatrix):
        require(all(sp.simplify(block) == sp.ZeroMatrix(*block.shape) for block in value.blocks), label)
    else:
        require(value == sp.ZeroMatrix(*shape), label)


def encoded(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2)+'\n').encode()


def polynomial_terms(expression):
    expression = sp.expand(expression)
    variables = sorted(expression.free_symbols, key=str)
    if not variables:
        return [] if expression == 0 else [{'coefficient': str(expression), 'powers': []}]
    return [{'coefficient': str(c), 'powers': [[str(v), e] for v, e in zip(variables, powers) if e]}
            for powers, c in sp.Poly(expression, *variables).terms()]


def matrix_record(matrix, row_labels, column_labels):
    matrix = matrix.applyfunc(sp.expand)
    return {'shape': list(matrix.shape), 'row_labels': list(map(str, row_labels)),
            'column_labels': list(map(str, column_labels)),
            'entries': [[sp.sstr(e) for e in row] for row in matrix.tolist()],
            'nonzero_polynomials': [{'row': i, 'column': j, 'terms': polynomial_terms(matrix[i, j])}
                                    for i in range(matrix.rows) for j in range(matrix.cols) if matrix[i, j] != 0]}


def rationals(matrix):
    return [[str(e) for e in row] for row in matrix.tolist()]


def source_row_map(k, m):
    n = k+m
    permutation = list(range(k, n))+list(range(k))
    p = sp.zeros(n)
    for row, column in enumerate(permutation):
        p[row, column] = 1
    scales = [sp.Integer(1)]*m+[-sp.Rational(1, 2)]*k
    l = sp.diag(*scales)*p
    inverse = sp.zeros(n)
    for i in range(k):
        inverse[i, m+i] = -2
    for i in range(m):
        inverse[k+i, i] = 1
    matrix_exact(l*inverse, sp.eye(n), 'left inverse of residual row map')
    matrix_exact(inverse*l, sp.eye(n), 'right inverse of residual row map')
    return l, inverse, p, permutation, scales


def get_order_kernel(snapshot, n):
    raw_order = snapshot['old_orders'][str(n)]
    order = set(map(tuple, raw_order))
    require(len(order) == len(raw_order), 'duplicate order pair')
    require(all(0 <= i < n and 0 <= j < n and i != j and (j, i) not in order for i, j in order), 'invalid strict order')
    require(all((i, k) in order for i, j in order for jj, k in order if j == jj), 'non-transitive order')
    rows = snapshot['old_coefficients'][str(n)]
    coefficients = {(i, j): sp.Rational(c) for i, j, c in rows}
    require(len(coefficients) == len(rows) and set(coefficients) <= order, 'coefficient inventory differs')
    return order, coefficients


def direct_full_hessian(n, coefficients, clocks, weights, active):
    """Independent assembly of each original cubic edge's second variation."""
    positions = {v: i for i, v in enumerate(active)}
    h = sp.zeros(len(active))
    for (a, b), c in coefficients.items():
        if b in NULL_W:
            continue
        ia, ib = positions[clocks[a]], positions[clocks[b]]
        iw = positions[weights[b]]
        h[ia, ia] += 2*c*weights[b]
        h[ib, ib] += 2*c*weights[b]
        h[ia, ib] -= 2*c*weights[b]
        h[ib, ia] -= 2*c*weights[b]
        dw = 2*c*(clocks[b]-clocks[a])
        h[ia, iw] -= dw
        h[iw, ia] -= dw
        h[ib, iw] += dw
        h[iw, ib] += dw
    return h


def original_rows_and_jacobian(coefficients, clocks, weights, free_y, free_w):
    """Original density/flow convention, independently assembled by edges."""
    k, m = len(free_y), len(free_w)
    clock_index = {site: i for i, site in enumerate(free_y)}
    weight_index = {site: i for i, site in enumerate(free_w)}
    f = sp.Matrix([sp.Integer(19)]*m+[sp.Integer(0)]*k)
    j = sp.zeros(k+m)
    for (a, b), c in coefficients.items():
        dt = clocks[b]-clocks[a]
        if b in weight_index:
            row = weight_index[b]
            f[row] += c*dt**2
            for site, sign in ((a, -1), (b, 1)):
                if site in clock_index:
                    j[row, clock_index[site]] += 2*sign*c*dt
        for site, sign in ((a, 1), (b, -1)):
            if site not in clock_index:
                continue
            row = m+clock_index[site]
            f[row] += sign*c*weights[b]*dt
            for variable_site, delta_sign in ((a, -1), (b, 1)):
                if variable_site in clock_index:
                    j[row, clock_index[variable_site]] += sign*delta_sign*c*weights[b]
            if b in weight_index:
                j[row, k+weight_index[b]] += sign*c*dt
    return f, j


class SymmetricMatrixSymbol(sp.MatrixSymbol):
    def _eval_transpose(self):
        return self


def abstract_schur_proofs(n):
    """Exact matrix algebra under the verified symmetry/invertibility hypotheses."""
    a = SymmetricMatrixSymbol('Hzz', n, n)
    b = sp.MatrixSymbol('Hzb', n, 18)
    c = SymmetricMatrixSymbol('Hbb', 18, 18)
    derivative = -a.I*b
    response = (c+b.T*derivative)/38
    abstract_zero(a*derivative+b, (n, 18), 'implicit stationary derivative')
    abstract_zero(response-(c-b.T*a.I*b)/38, (18, 18), 'response chain rule')
    abstract_zero(response.T-response, (18, 18), 'symmetric Schur response')
    full = sp.BlockMatrix([[a, b], [b.T, c]])
    triangular = sp.BlockMatrix([[sp.Identity(n), derivative], [sp.ZeroMatrix(18, n), sp.Identity(18)]])
    diagonal = sp.BlockMatrix([[a, sp.ZeroMatrix(n, 18)], [sp.ZeroMatrix(18, n), c-b.T*a.I*b]])
    abstract_zero(sp.block_collapse(triangular.T*full*triangular-diagonal), (n+18, n+18), 'actual Schur block congruence')
    shift_z = sp.MatrixSymbol('u_z', n, 1)
    abstract_zero(-a.I*(-a*shift_z)-shift_z, (n, 1), 'clock-shift inverse inference')
    native_z = sp.MatrixSymbol('L_z', n, n)
    native_b = sp.MatrixSymbol('L_b', 18, 18)
    hszz = -native_z.T.I*a*native_z.I/38
    hszb = -native_z.T.I*b*native_b.I/38
    hsbz = -native_b.T.I*b.T*native_z.I/38
    hsbb = -native_b.T.I*c*native_b.I/38
    native_response = -(hsbb-hsbz*hszz.I*hszb)
    abstract_zero(native_response-native_b.T.I*response*native_b.I, (18, 18), 'native response congruence')
    preconditioner = sp.MatrixSymbol('A', n, n)
    original_j = sp.MatrixSymbol('J', n, n)
    abstract_zero((preconditioner*original_j).I*preconditioner-original_j.I, (n, n), 'preconditioner on the right of inverse series')
    return {'exact_matrix_identities': 7,
            'hypotheses': ['Hzz is symmetric and invertible', 'Hbb is symmetric', 'Hbz=transpose(Hzb)',
                           'L_z and L_b are invertible positive clock-scaling diagonal matrices'],
            'free_solution_derivative': '-inverse(Hzz)*Hzb',
            'response': '(Hbb-Hbz*inverse(Hzz)*Hzb)/38',
            'congruence': '[[I,-inverse(Hzz)*Hzb],[0,I]]^T * H_full * [[I,-inverse(Hzz)*Hzb],[0,I]] = diag(Hzz,38*R)',
            'native_response': 'inverse(transpose(L_b))*R*inverse(L_b)',
            'inverse_order': 'inverse(A*J)*A=inverse(J)'}


def generic_series_and_minor_proofs():
    e = sp.Symbol('e', commutative=False)
    exact((1-e)*sum(e**i for i in range(9)), 1-e**9, 'nine-term noncommutative geometric polynomial')
    q = sp.Symbol('q', nonnegative=True)
    exact((1-q)*(q**9/(1-q)), q**9, 'tail geometric denominator')
    x = sp.Matrix(4, 4, sp.symbols('b0:16'))
    permutations = []
    determinant = 0
    for permutation in itertools.permutations(range(4)):
        inversions = sum(permutation[i] > permutation[j] for i in range(4) for j in range(i+1, 4))
        sign = (-1)**inversions
        determinant += sign*sp.prod(x[i, permutation[i]] for i in range(4))
        permutations.append({'columns': list(permutation), 'sign': sign})
    exact(determinant, x.det(), 'fixed twenty-four-term Leibniz determinant')
    exact((x/SCALE**2).det(), determinant/SCALE**8, 'native four-clock minor scaling')
    return {'neumann_terms': 9, 'powers': list(range(9)),
            'finite_polynomial_identity': '(I-M)*(I+M+...+M^8)=I-M^9',
            'tail_norm': 'q^9/(1-q), under 0<=q<1',
            'minor_permutations': permutations, 'minor_polynomial': sp.sstr(sp.expand(determinant)),
            'native_minor': 'det(raw_four_clock_minor)/s^8',
            'exact_generic_scalar_identities': 4}


def build(source_root, plan_path, arithmetic_path):
    require(sp.__version__ == '1.14.0', 'deterministic register requires SymPy 1.14.0')
    snapshot_path = source_root/'quellen/vorstudie/quellen/Stationaritaetsdaten.json.gz'
    contract_path = source_root/'Anschlussvertrag.md'
    pinned = [('raw_snapshot', snapshot_path, SNAPSHOT_SHA), ('published_contract', contract_path, CONTRACT_SHA),
              ('current_plan', plan_path, PLAN_SHA), ('arithmetic_addendum', arithmetic_path, ARITHMETIC_SHA)]
    sources = []
    for role, path, expected in pinned:
        raw = path.read_bytes()
        require(hashlib.sha256(raw).hexdigest() == expected, f'{role} pinned hash changed')
        sources.append({'role': role, 'bytes': len(raw), 'sha256': expected,
                        'package_path': str(path.relative_to(HERE.parent)) if path.is_relative_to(HERE.parent) else str(path),
                        'git_blob_sha1': hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()})
    snapshot = json.loads(gzip.decompress(snapshot_path.read_bytes()))
    require(tuple(snapshot['free_clock_sites_N23']) == OLD_FREE_Y, 'old free clock mask')
    require(tuple(snapshot['free_weight_sites_N23']) == OLD_FREE_W, 'old free weight mask')
    require(snapshot['density_constant'] == 19, 'density constant')
    require(all(state['w'][i] == ['0', '0'] for state in snapshot['states'].values() for i in NULL_W), 'fixed null stratum')
    old_order, old_kernel = get_order_kernel(snapshot, 23)
    modifications = []
    for i, j in sorted(old_order):
        layer = sum((i, k) in old_order and (k, j) in old_order for k in range(23))
        geometric = (1, -9, 16, -8)[layer] if layer < 4 else 0
        archived = old_kernel.get((i, j), sp.Integer(0))
        if archived != geometric:
            modifications.append([i, j, str(geometric), str(archived)])
    require(len(modifications) == 6, 'six fixed old kernel modifications expected')
    counts = {k: 0 for k in ('full_hessian_edge_assembly_entries', 'full_hessian_symmetry_entries',
                             'native_hessian_normalization_entries', 'original_free_residual_components',
                             'original_residual_jacobian_derivative_entries', 'original_J_equals_L_Hzz_entries',
                             'original_boundary_J_equals_L_Hzb_entries', 'previous_variable_permutation_entries',
                             'clock_shift_hessian_components', 'early_weight_interior_zero_entries',
                             'early_weight_late_terminal_zero_entries', 'target_direct_Hbb_zero_entries',
                             'abstract_matrix_identities', 'full_clock_gradient_identities')}
    families = {}
    for n in (25, 26):
        order, coefficients = get_order_kernel(snapshot, n)
        terminal = n-1
        births = tuple(range(23, terminal))
        free_y, free_w = OLD_FREE_Y+births, OLD_FREE_W+births
        k, m = len(free_y), len(free_w)
        require((k, m) == ((16, 12) if n == 25 else (17, 13)), 'unequal block dimensions')
        require({p for p in order if max(p) < 23} == old_order, 'old order restriction')
        require({p: c for p, c in coefficients.items() if max(p) < 23} == old_kernel, 'old kernel restriction')
        require(all(i in EARLY for i, j in order if j in EARLY), 'early set is not an ideal')
        require(all((i, j) not in order for i in births for j in births), 'new sites not incomparable')
        clocks = list(Y[:n]); clocks[terminal] = TAU
        weights = [sp.Integer(0) if i in NULL_W else WEIGHT[i] for i in range(n)]; weights[terminal] = W
        z = tuple(clocks[i] for i in free_y)+tuple(weights[i] for i in free_w)
        active = z+BOUNDARY
        require(len(set(active)) == 2*n-4 and len(active) == 2*n-4, 'all active variables partitioned exactly')
        q_action = 19*sum(weights)+sum(c*weights[j]*(clocks[j]-clocks[i])**2 for (i, j), c in coefficients.items())
        h_full = sp.hessian(q_action, active)
        h_direct = direct_full_hessian(n, coefficients, clocks, weights, active)
        matrix_exact(h_full, h_direct, 'full Hessian versus independent edge assembly', counts, 'full_hessian_edge_assembly_entries')
        matrix_exact(h_full, h_full.T, 'full Hessian symmetry', counts, 'full_hessian_symmetry_entries')
        nz = len(z)
        hzz, hzb = h_full[:nz, :nz], h_full[:nz, nz:]
        hbz, hbb = h_full[nz:, :nz], h_full[nz:, nz:]
        l, linverse, row_permutation, row_indices, row_scales = source_row_map(k, m)
        gradient = sp.Matrix([sp.diff(q_action, variable) for variable in z])
        source_f, source_j = original_rows_and_jacobian(coefficients, clocks, weights, free_y, free_w)
        matrix_exact(source_f, l*gradient, 'original complete density and flow residuals', counts, 'original_free_residual_components')
        matrix_exact(source_j, source_f.jacobian(z), 'original direct Jacobian against residual derivative', counts, 'original_residual_jacobian_derivative_entries')
        matrix_exact(source_j, l*hzz, 'original Jacobian equals L times symmetric Hessian', counts, 'original_J_equals_L_Hzz_entries')
        source_jb = source_f.jacobian(BOUNDARY)
        matrix_exact(source_jb, l*hzb, 'original boundary Jacobian equals L Hzb', counts, 'original_boundary_J_equals_L_Hzb_entries')
        previous_order = tuple(Y[i] for i in OLD_FREE_Y)+tuple(WEIGHT[i] for i in OLD_FREE_W)+tuple(v for site in births for v in (Y[site], WEIGHT[site]))
        variable_permutation = sp.zeros(nz)
        variable_indices = [previous_order.index(variable) for variable in z]
        for row, column in enumerate(variable_indices):
            variable_permutation[row, column] = 1
        matrix_exact(variable_permutation*variable_permutation.T, sp.eye(nz), 'variable permutation is orthogonal')
        previous_hessian = sp.hessian(q_action, previous_order)
        matrix_exact(hzz, variable_permutation*previous_hessian*variable_permutation.T, 'previous birth-pair variable permutation', counts, 'previous_variable_permutation_entries')
        native_clocks = list(NATIVE_T[:n])
        native_action = -sum(weights)/2-COUPLING*sum(c*weights[j]*(native_clocks[j]-native_clocks[i])**2 for (i, j), c in coefficients.items())/4
        to_native = {clocks[i]: native_clocks[i] for i in range(n)}
        native_variables = tuple(to_native.get(variable, variable) for variable in active)
        native_hessian = sp.hessian(native_action, native_variables)
        to_raw = {native_clocks[i]: SCALE*clocks[i] for i in range(n)}
        normalized_native_hessian = native_hessian.subs(to_raw, simultaneous=True).subs(COUPLING, sp.Rational(2, 19)/SCALE**2)
        scales = [SCALE if variable in clocks else sp.Integer(1) for variable in active]
        mapped_native = sp.Matrix(len(active), len(active), lambda i, j: -38*scales[i]*normalized_native_hessian[i, j]*scales[j])
        matrix_exact(h_full, mapped_native, 'all native Hessian component normalizations', counts, 'native_hessian_normalization_entries')
        shift_z = sp.Matrix([sp.Integer(1)]*k+[sp.Integer(0)]*m)
        shift_b = sp.Matrix([sp.Integer(i in BOUNDARY_CLOCK_POSITIONS) for i in range(18)])
        require(sum(shift_b) == 9, 'all nine boundary clocks included')
        matrix_exact(hzz*shift_z+hzb*shift_b, sp.zeros(nz, 1), 'interior clock-shift Hessian rows', counts, 'clock_shift_hessian_components')
        matrix_exact(hbz*shift_z+hbb*shift_b, sp.zeros(18, 1), 'boundary clock-shift Hessian rows', counts, 'clock_shift_hessian_components')
        exact(sum(sp.diff(q_action, clock) for clock in clocks), 0, 'full action clock-shift first derivative')
        counts['full_clock_gradient_identities'] += 1
        weight_interior = hbz.extract(EARLY_WEIGHT_ROWS, tuple(range(nz)))
        weight_late = hbb.extract(EARLY_WEIGHT_ROWS, TARGET_COLUMNS)
        matrix_exact(weight_interior, sp.zeros(4, nz), 'early weight reactions independent of every interior variable', counts, 'early_weight_interior_zero_entries')
        matrix_exact(weight_late, sp.zeros(4, 10), 'all early weight late-terminal derivatives exactly zero', counts, 'early_weight_late_terminal_zero_entries')
        direct_target = hbb.extract(TARGET_ROWS, TARGET_COLUMNS)
        matrix_exact(direct_target, sp.zeros(4, 10), 'actual direct early-clock/late-argument Hessian is zero', counts, 'target_direct_Hbb_zero_entries')
        abstract = abstract_schur_proofs(nz)
        counts['abstract_matrix_identities'] += abstract['exact_matrix_identities']
        row_labels = [f'density_w{i}' for i in free_w]+[f'flow_y{i}' for i in free_y]
        families[f'N{n}'] = {
            'N': n, 'kernel': 'archived_pairs', 'new_incomparable_sites': list(births), 'terminal_site': terminal,
            'full_scaled_action': sp.sstr(q_action),
            'free_clock_count': k, 'free_weight_count': m, 'free_dimension': nz,
            'free_clock_sites': list(free_y), 'free_weight_sites': list(free_w),
            'original_variable_order': list(map(str, z)), 'boundary_argument_order': list(map(str, BOUNDARY)),
            'fixed_null_weight_sites': list(NULL_W), 'zero_weight_clocks_remain_free': True,
            'tau_and_y7_are_independent_arguments': True,
            'blocks': {'Hzz': matrix_record(hzz, z, z), 'Hzb': matrix_record(hzb, z, BOUNDARY),
                       'Hbz': matrix_record(hbz, BOUNDARY, z), 'Hbb': matrix_record(hbb, BOUNDARY, BOUNDARY)},
            'original_residual_map': {'formula': 'F=L*gradient_z(Q)', 'row_order': row_labels,
                                      'residuals': [sp.sstr(sp.expand(e)) for e in source_f],
                                      'row_permutation_indices': row_indices, 'row_scales': list(map(str, row_scales)),
                                      'row_permutation_matrix': rationals(row_permutation), 'L': rationals(l), 'inverse_L': rationals(linverse),
                                      'J_relation': 'J=L*Hzz', 'boundary_J_relation': 'J_b=L*Hzb',
                                      'inverse_relation': 'inverse(Hzz)=inverse(J)*L',
                                      'J': matrix_record(source_j, row_labels, z), 'J_b': matrix_record(source_jb, row_labels, BOUNDARY)},
            'previous_birth_pair_variable_order': {'labels': list(map(str, previous_order)),
                                                   'permutation_to_original_indices': variable_indices,
                                                   'P': rationals(variable_permutation),
                                                   'relation': 'z_original=P*z_previous; Hzz_original=P*Hzz_previous*transpose(P); J_original=L*P*Hzz_previous*transpose(P)'},
            'clock_shift': {'free_vector': list(map(int, shift_z)), 'boundary_vector': list(map(int, shift_b)),
                            'interior_identity': 'Hzz*u_z+Hzb*u_b=0', 'boundary_identity': 'Hbz*u_z+Hbb*u_b=0',
                            'response_identity': 'R*u_b=0; the actual two block identities plus invertible Hzz suffice'},
            'early_weight_zero_response': {'interior_Hessian_zero_shape': [4, nz], 'direct_late_Hessian_zero_shape': [4, 10],
                                          'response_zero_shape': [4, 10], 'status': 'EXACT_ZERO'},
            'direct_target_Hbb': {'shape': [4, 10], 'status': 'EXACT_ZERO',
                                 'meaning': 'Any target response is mediated by the stationary interior Schur term, not by a direct Hbb edge.'},
            'abstract_matrix_proofs': abstract,
        }
    generic = generic_series_and_minor_proofs()
    require(counts['full_hessian_edge_assembly_entries'] == 4420, 'full Hessian count')
    require(counts['original_J_equals_L_Hzz_entries'] == 1684, 'Jacobian relation count')
    require(counts['original_boundary_J_equals_L_Hzb_entries'] == 1044, 'boundary Jacobian relation count')
    require(counts['early_weight_late_terminal_zero_entries'] == 80, 'exact early-weight zero count')
    result = {
        'schema': 'native_boundary_response_theory_v0_1', 'execution_status': 'PASS',
        'status': 'PASS_FULL_HESSIAN_RESIDUAL_MAP_SCHUR_AND_NORM_CERTIFICATES',
        'source_commit': SOURCE_COMMIT, 'source_snapshot_sha256': SNAPSHOT_SHA,
        'plan_sha256': PLAN_SHA, 'arithmetic_addendum_sha256': ARITHMETIC_SHA,
        'source_contract_sha256': CONTRACT_SHA, 'sympy_version': sp.__version__,
        'boundary_argument_order': list(map(str, BOUNDARY)),
        'target_rows': list(map(str, BOUNDARY[:4])),
        'target_columns': list(map(str, BOUNDARY[8:])),
        'six_old_kernel_modifications_pure_then_archived': modifications,
        'families': families,
        'normalization': {'Q': '-38*S(s*y,w)', 'scale': 's>0, a>0, s^2=2/(19*a); no numerical choice',
                          'boundary_covector': 'p=-dS_on; raw p_b=(partial_b Q)/38',
                          'raw_response': 'R=Hessian_b(Q_on)/38',
                          'native_response': 'R_native=L_b^(-T)*R_raw*L_b^(-1), L_b=diag(s on nine clock slots,1 on nine weight slots)',
                          'target_clock_columns': 'R_native=R_raw/s^2', 'target_weight_columns': 'R_native=R_raw/s',
                          'fixed_four_clock_minor': 'det_native=det_raw/s^8; sign and rank preserved for every fixed s>0'},
        'stationary_branch': {
            'regularity_source': 'Original uniform ||D^(-1)*(I-A*J)*D||_infinity<=q<1 on the original full box and held parameter set.',
            'regularity_inference': 'I-AJ is similar to a strict contraction. AJ and therefore square A and J are invertible. L is invertible, so Hzz=L^(-1)J is invertible.',
            'local_branch': 'The implicit function theorem supplies a local formal open continuation of the fixed-stratum full stationary problem.',
            'no_parameter_domain_expansion': 'Archived singleton parameter intervals remain singletons for certified value claims.',
        },
        'fixed_neumann_and_direct_tail': {
            'D': 'diag(original positive variable radii), not the contracted radii',
            'q': 'original certified rational weighted contraction bound, not a newly optimized bound',
            'E': 'I-A*J', 'M_true': 'D^(-1)*(I-A*J)*D',
            'J_inverse': 'D*(sum_{k=0}^8 M_true^k + R_E)*D^(-1)*A',
            'R_E_norm': '<=q^9/(1-q)', 'powers': list(range(9)),
            'C_true': 'H_Iz*D', 'V_true': 'D^(-1)*A*L*H_zB', 'B0_true': 'H_IB',
            'target_response': '(B0_true-C_true*(sum M_true^k+R_E)*V_true)/38',
            'component_remainder_bound': 'eps_ij=ceil_grid(||C_i,:||_1*[q^9/(1-q)]*||V_:,j||_infinity/38)',
            'component_bound_proof': '|sum_ab C_ia (R_E)_ab V_bj| <= sum_a |C_ia| [sum_b |(R_E)_ab|] max_b|V_bj| <= ||C_i,:||_1 ||R_E||_infinity ||V_:,j||_infinity',
            'original_q_despite_rounding': 'q bounds each true M on the subset box. An outward-rounded matrix enclosure may have a larger box norm; that does not alter the true-matrix Neumann proof.',
            'no_independence_assumption': 'All matrices may depend on the same variables; inclusion and supremum norm bounds remain conservative without independence.',
        },
        'frozen_outward_arithmetic': {
            'dyadic_bits': 256, 'grid_denominator': str(2**256),
            'enclosure': '[floor(a*2^256)/2^256,ceil(b*2^256)/2^256] contains every rational interval [a,b]',
            'initial_rounding': ['M=D^(-1)(I-AJ)D', 'C=H_Iz D', 'V=D^(-1)A L H_zB', 'B0=H_IB'],
            'iteration': 'T0=V; Tk=round(M*T(k-1)), k=1,...,8; sum all nine terms exactly on the grid',
            'finite_response': 'K=round((B0-round(C*(T0+...+T8)))/38)',
            'tail_rounding': 'Compute the scalar exact rational bound, then ceil to the same grid.',
            'output': 'K_ij+[-eps_ij,eps_ij]',
            'dot_products': 'Exact rational full dot sum before each outward rounding, never round inward.',
            'induction': 'Tk contains M_true^k V_true; hence its sum contains the exact fixed finite Neumann action.',
            'determinants': 'Exact rational twenty-four-term Leibniz formula on the final 4x4 interval minor; no intermediate rounding or pivot changes.',
            'no_adaptive_precision': True,
        },
        'generic_series_and_minor_proofs': generic,
        'check_counts': counts,
        'mathematical_scope': 'Only the frozen archived_pairs action and formal local boundary response; interval classification is a separate numerical role.',
        'rank_rule': 'A null-free fixed 4x4 determinant interval certifies row rank four of the 4x10 block for every held parameter tuple. A zero-containing interval is OPEN, not a rank-defect proof.',
        'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN',
        'physical_boundary_impulse': 'NOT_DERIVED', 'physical_material_transfer': 'NOT_DERIVED',
        'retarded_dynamics': 'NOT_DERIVED', 'common_physical_initial_preparation': 'NOT_PROVED',
    }
    source_register = {'schema': 'native_boundary_response_theory_sources_v0_1', 'source_commit': SOURCE_COMMIT,
                       'sources': sources, 'scientific_implementation_imports': [],
                       'raw_snapshot_repository_path': 'research/rax_cqg/dust_collapse/native_fruehe_randkovektoren_v0_1/quellen/vorstudie/quellen/Stationaritaetsdaten.json.gz'}
    return result, source_register


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-root', type=Path, default=HERE.parent/'quellen/vorstudie')
    parser.add_argument('--plan', type=Path, default=HERE.parent/'Pruefplan.md')
    parser.add_argument('--arithmetic', type=Path, default=HERE.parent/'Implementationsfestlegung.md')
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--write', action='store_true')
    modes.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result, sources = build(args.source_root, args.plan, args.arithmetic)
    data, source_data = encoded(result), encoded(sources)
    if args.write:
        (HERE/'Theorieregister.json').write_bytes(data)
        (HERE/'Quellen.json').write_bytes(source_data)
    else:
        require((HERE/'Theorieregister.json').read_bytes() == data, 'theory register not reproduced byte-for-byte')
        require((HERE/'Quellen.json').read_bytes() == source_data, 'source register not reproduced byte-for-byte')
    print(json.dumps({'status': result['status'], 'full_hessian_entries': 4420,
                      'original_J_equals_L_Hzz_entries': 1684, 'original_boundary_J_entries': 1044,
                      'early_weight_late_terminal_zero_entries': 80, 'dyadic_bits': 256,
                      'neumann_terms': 9, 'theory_sha256': hashlib.sha256(data).hexdigest(),
                      'source_register_sha256': hashlib.sha256(source_data).hexdigest()}, sort_keys=True))


if __name__ == '__main__':
    main()
