"""Direct G differentiation, exact C comparison and fixed fraction-free rank witnesses.

No state intervals are read by this program. The output is deterministic.
Default/--check reproduces the original fixed rank calculation without mutation.
"""
from __future__ import annotations
import argparse
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import signal
import sys

if not __debug__:
    raise RuntimeError('Active assertions are required.')
sys.dont_write_bytecode = True
import sympy as sp
from sympy.polys.rings import ring
from quellen_pruefen import verify, encoded, PLAN_SHA, SOURCE_COMMIT

ROOT = Path(__file__).resolve().parent
OLD = ROOT / 'quellen/vorstudie/Gemischte_Karte_Register.json'
OLD_SHA = '56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881'
Q_NAMES = ['w7', 'w8', 'w9', 'w10', 'tau', 'W']
OUTPUT = ROOT / 'Abhaengigkeitsregister.json'
MAX_TERMS = 200000


def polynomial(expr):
    expr = sp.expand(expr)
    variables = sorted(expr.free_symbols, key=str)
    if not variables:
        return [] if expr == 0 else [{'coefficient': str(expr), 'powers': []}]
    terms = []
    for powers, coefficient in sp.Poly(expr, *variables, domain=sp.QQ).terms():
        terms.append({'coefficient': str(coefficient),
                      'powers': [[str(v), int(p)] for v, p in zip(variables, powers) if p]})
    return sorted(terms, key=lambda t: tuple((v, p) for v, p in t['powers']))


def expression(terms, symbols):
    value = sp.Integer(0)
    for term in terms:
        value += sp.Rational(term['coefficient']) * sp.prod(symbols[v] ** p for v, p in term['powers'])
    return sp.expand(value)


def record(matrix, rows, columns):
    return {'shape': list(matrix.shape), 'row_labels': rows, 'column_labels': columns,
            'entries': [[polynomial(matrix[i, j]) for j in range(matrix.cols)] for i in range(matrix.rows)]}


def rank_witness(matrix, rows, columns):
    variables = sorted(set().union(*(x.free_symbols for x in matrix)), key=str)
    # All actual matrices have variables; the fixed fallback supports implementation controls only.
    generators = variables or [sp.Symbol('_unused_constant_generator')]
    polynomial_ring, *_ = ring(generators, sp.QQ)
    original = [[polynomial_ring.from_expr(matrix[i, j]) for j in range(matrix.cols)] for i in range(matrix.rows)]
    a = [[x.copy() for x in row] for row in original]
    row_ids = list(range(matrix.rows))
    selected_rows, selected_cols, steps = [], [], []
    previous = polynomial_ring.one
    r = 0
    divisions = 0
    maximum_terms = max(len(x) for row in a for x in row)
    def poly(x):
        return polynomial(x.as_expr())
    def matrix_hash():
        return sha256(encoded([[poly(x) for x in row] for row in a])).hexdigest()
    initial_hash = matrix_hash()
    for col in range(matrix.cols):
        candidate = next((i for i in range(r, matrix.rows) if a[i][col] != 0), None)
        if candidate is None:
            steps.append({'column_index': col, 'status': 'ZERO_REMAINING_COLUMN',
                          'remaining_rows': row_ids[r:]})
            continue
        chosen_original = row_ids[candidate]
        a[r], a[candidate] = a[candidate], a[r]
        row_ids[r], row_ids[candidate] = row_ids[candidate], row_ids[r]
        pivot = a[r][col]
        assert pivot != 0 and previous != 0
        step = {'column_index': col, 'pivot_row_position': r,
                'chosen_remaining_row_position': candidate, 'original_row_index': chosen_original,
                'row_label': rows[chosen_original], 'column_label': columns[col],
                'pivot_polynomial': poly(pivot), 'previous_symbolic_denominator': poly(previous),
                'row_swap_positions': [r, candidate]}
        for i in range(r + 1, matrix.rows):
            eliminated = a[i][col]
            for j in range(col + 1, matrix.cols):
                numerator = pivot * a[i][j] - eliminated * a[r][j]
                maximum_terms = max(maximum_terms, len(numerator))
                assert maximum_terms <= MAX_TERMS, 'Fixed polynomial budget exceeded'
                quotient, remainder = divmod(numerator, previous)
                assert remainder == 0, 'Non-exact fraction-free division'
                assert quotient * previous == numerator
                a[i][j] = quotient
                divisions += 1
            a[i][col] = polynomial_ring.zero
        selected_rows.append(chosen_original)
        selected_cols.append(col)
        previous = pivot
        r += 1
        step['matrix_after_sha256'] = matrix_hash()
        steps.append(step)
    assert all(a[i][j] == 0 for i in range(r, matrix.rows) for j in range(matrix.cols))
    # Direct determinant of exactly the selected ORIGINAL rows/columns, in pivot order.
    determinant = polynomial_ring.zero
    nonzero_products = 0
    for perm in permutations(range(r)):
        sign = -1 if sum(perm[i] > perm[j] for i in range(r) for j in range(i + 1, r)) % 2 else 1
        product = polynomial_ring.one * sign
        for i in range(r):
            product *= original[selected_rows[i]][selected_cols[perm[i]]]
            if product == 0:
                break
        if product != 0:
            nonzero_products += 1
        determinant += product
    assert determinant != 0
    assert determinant == previous
    witness = poly(determinant)
    assert not any(v.startswith('pbar') for t in witness for v, _ in t['powers'])
    return {'generic_rank': r, 'global_symbolic_rank_upper_bound': r,
            'upper_bound_reason': 'NUMBER_OF_COLUMNS' if r == matrix.cols else 'EXACT_FRACTION_FREE_ELIMINATION_POLYNOMIAL_IDENTITIES',
            'selected_row_indices': selected_rows, 'selected_column_indices': selected_cols,
            'selected_row_labels': [rows[i] for i in selected_rows],
            'selected_column_labels': [columns[i] for i in selected_cols],
            'witness_polynomial': witness, 'witness_polynomial_sha256': sha256(encoded(witness)).hexdigest(),
            'witness_total_degree': int(sp.Poly(determinant.as_expr(), *generators).total_degree()),
            'witness_terms': len(witness), 'direct_original_subdeterminant_check': 'PASS',
            'direct_nonzero_leibniz_products': nonzero_products, 'last_pivot_equals_direct_minor': 'PASS',
            'fraction_free_exact_divisions': divisions, 'maximum_intermediate_terms': maximum_terms,
            'input_matrix_sha256': initial_hash, 'pivot_steps': steps,
            'interval_evaluations_by_this_program': 0,
            'uneliminated_variable_denominators_in_witness': [],
            'stationary_rank_from_generic_rank_alone': 'NOT_PROVED'}


def timeout_handler(signum, frame):
    raise TimeoutError('Fixed 240-second per-order budget exceeded; no alternative witness permitted.')


def build():
    sources = verify()
    assert sp.__version__ == '1.14.0'
    raw = OLD.read_bytes()
    assert sha256(raw).hexdigest() == OLD_SHA
    old = json.loads(raw)
    families, witnesses, summaries = {}, {}, {}
    for n in (25, 26):
        signal.signal(signal.SIGALRM, timeout_handler)
        signal.alarm(240)
        try:
            key = f'N{n}'
            f = old['families'][key]
            v = f['variables']
            assert v['c'][4:] == Q_NAMES
            names = sorted(set(v['unknowns'] + v['inputs']))
            symbols = {name: sp.Symbol(name) for name in names}
            grows = f['polynomials']['G']['row_labels']
            assert grows == f['row_labels']
            g = sp.Matrix([expression(row[0], symbols) for row in f['polynomials']['G']['entries']])
            c = g.jacobian([symbols[name] for name in Q_NAMES])
            frozen_c = f['polynomials']['G_c']
            assert frozen_c['column_labels'][4:] == Q_NAMES
            for i in range(c.rows):
                for j in range(6):
                    assert sp.expand(c[i, j] - expression(frozen_c['entries'][i][j + 4], symbols)) == 0
            cr = record(c, grows, Q_NAMES)
            assert not any(vv.startswith('pbar') for row in cr['entries'] for cell in row for t in cell for vv, _ in t['powers'])
            a_names = v['e'] + v['c'][:4] + v['pbar']
            assert len(a_names) == 12 and len(v['unknowns']) == (32 if n == 25 else 34)
            assert set(a_names + Q_NAMES).isdisjoint(v['unknowns'])
            families[key] = {'N': n, 'C': cr, 'unknowns': v['unknowns'],
                             'early_packet': a_names, 'q': Q_NAMES,
                             'terminal_site': n - 1, 'fixed_zero_weight_sites': f['fixed_zero_weight_sites']}
            witnesses[key] = rank_witness(c, grows, Q_NAMES)
            summaries[key] = {'shape': list(c.shape), 'polynomial_cells': c.rows * c.cols,
                              'nonzero_cells': sum(bool(x) for row in cr['entries'] for x in row),
                              'rational_coefficient_terms': sum(len(x) for row in cr['entries'] for x in row),
                              'generic_rank': witnesses[key]['generic_rank'],
                              'witness_terms': witnesses[key]['witness_terms'],
                              'witness_degree': witnesses[key]['witness_total_degree']}
        finally:
            signal.alarm(0)
    return {'schema': 'six_argument_dependence_primary_v0_1', 'execution_status': 'PASS',
            'source_commit': SOURCE_COMMIT, 'source_pr': 468, 'plan_sha256': PLAN_SHA,
            'source_integrity': sources, 'source_mixed_register_sha256': OLD_SHA,
            'method': 'Direct partial differentiation of pinned complete G; exact G_c comparison; deterministic fraction-free polynomial elimination; direct Leibniz witness',
            'sympy_version': sp.__version__, 'families': families, 'rank_witnesses': witnesses,
            'families_sha256': sha256(encoded(families)).hexdigest(), 'summaries': summaries,
            'direct_derivative_comparisons': 396, 'scientific_symbolic_rank_runs': 2,
            'scientific_witness_selections': 2, 'new_root_searches': 0,
            'new_parameter_points': 0, 'new_interval_evaluations_by_this_program': 0,
            'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--write', action='store_true')
    group.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.write:
        assert not (ROOT / 'SHA256SUMS').exists() and not OUTPUT.exists(), 'No replacement of a sealed first scientific rank run'
    value = build()
    raw = encoded(value)
    if args.write:
        OUTPUT.write_bytes(raw)
    else:
        assert OUTPUT.read_bytes() == raw, 'Primary rank register differs'
    print(json.dumps({'execution_status': 'PASS', 'summaries': value['summaries'],
                      'register_sha256': sha256(raw).hexdigest()}, sort_keys=True))


if __name__ == '__main__':
    main()
