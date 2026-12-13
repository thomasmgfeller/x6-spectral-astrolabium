"""Reproduce the bounded native multi-birth audits and cross-link their results.

Default execution is read-only and requires the complete SHA256SUMS inventory.
--write-summary is reserved for the initial build.  Algebra PASS does not repair
the explicitly failed identification of archived coefficients with pure BD.
"""
from __future__ import annotations

import argparse
import ast
from functools import lru_cache
from hashlib import sha1, sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys

import sympy as sp

ROOT = Path(__file__).resolve().parent
PIN = 'e02a0df9b43ae70808d640923b0e4f65336d8b6c'
PLAN = '46725d5c790eea029d9d3b91144810a08fb29f2369691ee3e723c160bf3901a7'
ADDENDUM = '4046553037524930120435a8eeac4b1350eb73f3575d7fab9c1d70ea66cc2554'
SOURCE_FAIL = 'FAIL_GEOMETRIC_KERNEL_IDENTIFICATION'
VERDICT = 'EXCLUDED_UNDER_FROZEN_OLD_STATIONARY_HISTORY_CONTRACT'
REGISTERS = {
    'order': 'audit_ordnung/Ordnungsregister.json',
    'variation': 'audit_variation/Variationsregister.json',
    'boundary': 'audit_rand/Randregister.json',
    'rational': 'Differenzenregister.json',
}
STEPS = [
    ('Ordnung und beide vollstaendigen Koeffizientenfamilien', 'audit_ordnung/ordnung_pruefen.py'),
    ('Vollstaendige symbolische Variation und Rohbruecke', 'audit_variation/variation_pruefen.py'),
    ('Native Randrollen, Orientierung und alte Korrektur', 'audit_rand/rand_pruefen.py'),
    ('Exakte rationale zentrale Differenzen', 'differenzen_pruefen.py'),
    ('Vollstaendiger eigenstaendiger HTML-Bericht', 'build_report.py'),
]
FREE_T = {4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22}
FREE_W = {4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21}
NULL_W = {15, 17, 20, 22}
SYMBOLS = {name: sp.Symbol(name) for name in
           ['a'] + [f'{field}{i}' for field in ('T', 'w', 'y') for i in range(26)]}


def read(relative):
    return json.loads((ROOT / relative).read_text(encoding='utf-8'))


def digest(relative):
    return sha256((ROOT / relative).read_bytes()).hexdigest()


def package_files():
    result = {}
    for path in ROOT.rglob('*'):
        relative = path.relative_to(ROOT)
        assert not path.is_symlink(), f'Symlink is not permitted: {relative}'
        if '__pycache__' in relative.parts or path.suffix == '.pyc':
            continue
        if path.is_file() and relative.as_posix() != 'SHA256SUMS':
            result[relative.as_posix()] = path
    return result


def check_manifest(allow_missing=False):
    path = ROOT / 'SHA256SUMS'
    if not path.exists():
        assert allow_missing, 'SHA256SUMS missing; use the complete study package.'
        return None
    entries = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        match = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        assert match, 'Malformed checksum entry'
        expected, relative = match.groups()
        assert relative not in entries, f'Duplicate checksum: {relative}'
        assert not Path(relative).is_absolute() and '..' not in Path(relative).parts
        entries[relative] = expected
    files = package_files()
    assert set(entries) == set(files), {
        'unlisted': sorted(set(files) - set(entries)),
        'missing': sorted(set(entries) - set(files)),
    }
    for relative, file in files.items():
        assert sha256(file.read_bytes()).hexdigest() == entries[relative], relative
    return len(files)


def run_steps():
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONHASHSEED='0')
    for title, script in STEPS:
        print(f'Pruefe: {title}', flush=True)
        run = subprocess.run([sys.executable, '-B', str(ROOT / script), '--check'],
                             cwd=ROOT, env=env, capture_output=True, text=True,
                             timeout=300)
        if run.returncode:
            print(run.stdout, end='')
            print(run.stderr, file=sys.stderr, end='')
            raise AssertionError(f'{script} returned {run.returncode}')
        print(f'PASS Reproduktion: {title}', flush=True)


def verify_source_manifests():
    counts = {}
    for relative, expected_count in (('Quellen.json', 11), ('herkunft/Quellen.json', 5)):
        manifest = read(relative)
        assert manifest['commit'] == PIN
        assert manifest['repository'] == 'thomasmgfeller/x6-spectral-astrolabium'
        assert len(manifest['files']) == expected_count
        base = (ROOT / relative).parent
        seen = set()
        for entry in manifest['files']:
            local = Path(entry['local'])
            assert not local.is_absolute() and '..' not in local.parts
            assert local.as_posix() not in seen
            seen.add(local.as_posix())
            path = base / local
            assert not path.is_symlink()
            data = path.read_bytes()
            assert len(data) == entry['bytes'] and sha256(data).hexdigest() == entry['sha256'], path
            assert sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest() == entry['git_blob_sha1'], path
            if 'commit' in entry:
                assert entry['commit'] == PIN
        counts[relative] = len(seen)
    return counts


@lru_cache(maxsize=None)
def polynomial(expression):
    """Parse only rational polynomials; no eval, imports, calls or attributes."""
    def visit(node):
        if isinstance(node, ast.Expression):
            return visit(node.body)
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return sp.Integer(node.value)
        if isinstance(node, ast.Name) and node.id in SYMBOLS:
            return SYMBOLS[node.id]
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            value = visit(node.operand)
            return value if isinstance(node.op, ast.UAdd) else -value
        if isinstance(node, ast.BinOp):
            left, right = visit(node.left), visit(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div) and right.is_Rational and right != 0:
                return left / right
            if isinstance(node.op, ast.Pow) and right.is_Integer and 0 <= right <= 8:
                return left ** right
        raise ValueError(f'Unexpected polynomial syntax: {ast.dump(node)}')
    return sp.expand(visit(ast.parse(expression, mode='eval')))


def exact_rational(value):
    """Accept integers or explicit rational strings; reject floats and objects."""
    if type(value) is int:
        return sp.Integer(value)
    if type(value) is not str or not re.fullmatch(r'[+-]?[0-9]+(?:/[1-9][0-9]*)?', value):
        raise ValueError(f'Expected an exact integer/fraction string: {value!r}')
    numerator, separator, denominator = value.partition('/')
    return sp.Rational(int(numerator), int(denominator) if separator else 1)


def sparse_polynomial(record):
    terms = record['terms']
    assert record['monomial_count'] == len(terms)
    result = sp.Integer(0)
    seen = set()
    for term in terms:
        names = tuple(term['monomial'])
        assert names not in seen, 'Duplicate sparse monomial'
        seen.add(names)
        result += exact_rational(term['coefficient']) * sp.prod(
            SYMBOLS[name.replace(':', '')] for name in names)
    return sp.expand(result)


def equal(left, right, context):
    assert sp.expand(left - right) == 0, context


def cross_report():
    source_counts = verify_source_manifests()
    o, v, b, d = (read(path) for path in REGISTERS.values())
    assert o['execution_status'] == v['execution_status'] == b['algebra_status'] == 'PASS'
    assert d['status'] == 'PASS_EXACT_RATIONAL_CONTROLS'
    assert o['source_identity_status'] == v['kernel_identification']['status'] == SOURCE_FAIL
    assert b['source_kernel_identification'] == d['source_kernel_identity'] == SOURCE_FAIL
    assert o['source_commit'] == v['provenance']['source_commit'] == b['source_commit'] == d['source_commit'] == PIN
    assert read('Quellen.json')['commit'] == PIN
    assert digest('Pruefplan.md') == PLAN == b['plan_sha256'] == d['plan_sha256']
    assert digest('Pruefplan_Nachtrag.md') == ADDENDUM == b['plan_addendum_sha256'] == d['addendum_sha256']
    assert v['provenance']['plan_sha256'] == {'Pruefplan.md': PLAN, 'Pruefplan_Nachtrag.md': ADDENDUM}
    assert digest('Quellen.json') == v['provenance']['source_map_sha256'] == d['source_manifest_sha256']
    for pin in o['input_pins']:
        assert digest(pin['path']) == pin['sha256'], pin['path']
    failure = read('audit_ordnung/Quellenidentitaet_Fehlbefund.json')
    assert failure['status'] == SOURCE_FAIL and failure['difference_count'] == 18
    assert failure['original_plan_sha256'] == PLAN
    assert digest('audit_ordnung/Quellenidentitaet_Fehlbefund.json') == 'e0cec7e5509c0782f1cc6e41b46ab4522c0940bfc776f5fd266d8f9e87b29cc8'
    for data in (o, v, b, d):
        assert data['P3'] == 'HOLD' and data['pilot_radii'] == '8 NOT_RUN'
        assert data['P3_checkpoints'] == '60 NOT_RUN' and data['physical_material_transfer'] == 'NOT_DERIVED'
    assert not v['new_coupling_or_gain_selected']
    assert not v['provenance']['imported_sibling_audits']
    assert not v['provenance']['original_action_module_executed']
    assert o['counts']['source_identity_mismatches'] == v['kernel_identification']['deviating_entries'] == b['counts']['kernel_mismatch_entries'] == 18
    assert v['kernel_identification']['distinct_old_pair_deviations'] == b['counts']['distinct_modified_old_pairs'] == 6

    correction = sparse_polynomial(o['old_correction'])
    equal(correction, polynomial(b['common_old_action_correction']), 'Boundary old correction')
    for n in (23, 25, 26):
        equal(correction, polynomial(v['old_kernel_correction']['full_polynomials'][f'N{n}']), ('correction', n))
        geometry = o['N23'] if n == 23 else o['extensions'][f'N23_to_N{n}']['order']
        for variant in ('pure_BD', 'archived_pairs'):
            full = v['full_actions'][variant][f'N{n}']
            assert full['gamma_product_action_equals_independent_pair_action']
            assert b['full_action_checks'][f'N{n}'][variant]['Gamma_equals_pair_action']
            equal(polynomial(full['action']), sparse_polynomial(geometry['full_actions'][variant]), ('full action', n, variant))
    expected_old_v15 = -SYMBOLS['a'] * SYMBOLS['w16'] * (SYMBOLS['T16'] - SYMBOLS['T15']) / (2 * 10**11)
    equal(sp.diff(correction, SYMBOLS['T15']), expected_old_v15, 'v15 kernel difference')
    equal(polynomial(v['old_kernel_correction']['v15_derivative']), expected_old_v15, 'symbolic v15 kernel difference')
    equal(sparse_polynomial(o['old_v15_stationarity_difference']['derivative']), expected_old_v15, 'sparse v15 kernel difference')
    assert v['old_kernel_correction']['D25_equals_D26_equals_D23']
    assert v['old_kernel_correction']['delta_actions_equal_across_variants']

    derivatives = {}
    row_counts = {'old_free_clock_rows': 0, 'old_free_weight_rows': 0,
                  'old_held_clock_rows': 0, 'old_held_weight_rows': 0}
    boundary_support = {}
    new_row_instances = 0
    archive_terminal_cases = 0
    for n in (25, 26):
        ext = o['extensions'][f'N23_to_N{n}']
        bc = b['cases'][f'N{n}']
        terminal_data = v['extensions']['pure_BD'][f'N{n}']['old_free_and_held_roles']['new_terminal_original_data']
        assert len(terminal_data) == 16
        for case_name, terminal in terminal_data.items():
            match = re.fullmatch(rf'N{n}_(heavy|light)_(2[0-7])', case_name)
            assert match, case_name
            power = int(match[2])
            assert terminal['site'] == f'v{n-1}' and terminal['raw_clock_interval'] == ['2', '2']
            assert all(exact_rational(value) == sp.Rational(1, 2**power) for value in terminal['weight_interval'])
            archive_terminal_cases += 1
        assert terminal_data == v['extensions']['archived_pairs'][f'N{n}']['old_free_and_held_roles']['new_terminal_original_data']
        assert ext['old_is_initial_ideal'] and ext['old_order_and_open_intervals_unchanged']
        assert ext['old_coefficients_unchanged_within_each_variant'] and ext['difference_actions_equal']
        assert set(ext['free_old_clock_nodes']) == FREE_T and set(ext['free_old_weight_nodes']) == FREE_W
        assert set(ext['fixed_zero_old_weight_nodes']) == NULL_W
        assert bc['nonzero_old_held_clock_reactions'] == [3]
        assert not bc['native_contact_or_compensation_added']
        assert bc['stationarity_assumed_under_each_kernel_separately']
        order_rows = {row['old_node']: row for row in ext['old_clock_rows']}
        support = sorted(k for k, row in order_rows.items() if row['native_load']['terms'])
        assert support == [3, 4, 5, 6, 15, 16, 17, 19, 20, 21, 22]
        boundary_support[f'N{n}'] = support
        expected_new_pairs = [(23, 24)] if n == 25 else [(23, 25), (24, 25)]
        actual_new_pairs = [(row['past'], row['future']) for row in ext['all_new_new_pairs'] if row['strict_relation']]
        assert actual_new_pairs == expected_new_pairs
        for row in ext['all_new_new_pairs']:
            if row['strict_relation']:
                assert row['pure_BD'] == row['archived_pairs'] == '1'
        boundary_rows = {row['site']: row for row in bc['old_held_clock_reactions']}
        free_rows = {row['site']: row for row in bc['old_free_clock_loads_and_formal_compensation']}
        for variant in ('pure_BD', 'archived_pairs'):
            vc = v['extensions'][variant][f'N{n}']
            assert vc['native_consistency'] == ext['conditional_verdicts'][variant]['verdict'] == VERDICT
            action = polynomial(vc['delta_action'])
            equal(action, sparse_polynomial(ext['complete_difference_actions'][variant]), ('delta sparse', n, variant))
            equal(action, polynomial(bc['delta_action']), ('delta boundary', n, variant))
            assert vc['v15_certificate']['old_clock_is_free']
            assert vc['v15_certificate']['own_old_weight_is_fixed_zero_atom']
            for k in range(n):
                rows = vc['old_rows'] if k < 23 else vc['new_rows']
                row = rows[str(k)]
                for field in ('T', 'w'):
                    key = ('delta_' if k < 23 else '') + ('clock_derivative' if field == 'T' else 'weight_derivative')
                    expr = polynomial(row[key])
                    equal(expr, sp.diff(action, SYMBOLS[f'{field}{k}']), ('action gradient', n, variant, field, k))
                    derivatives[n, variant, field, k] = expr
                    if k >= 23:
                        new_row_instances += 1
                if k >= 23:
                    continue
                clock = derivatives[n, variant, 'T', k]
                weight = derivatives[n, variant, 'w', k]
                equal(clock, sparse_polynomial(order_rows[k]['native_load']), ('old sparse row', n, variant, k))
                assert weight == 0
                assert (row['clock_variation'] == 'free') == (k in FREE_T)
                assert (row['weight_variation'] == 'free_positive') == (k in FREE_W)
                if k in NULL_W:
                    assert row['weight_variation'] == 'fixed_zero_atom'
                if variant == 'pure_BD':
                    row_counts['old_free_clock_rows' if k in FREE_T else 'old_held_clock_rows'] += 1
                    row_counts['old_free_weight_rows' if k in FREE_W else 'old_held_weight_rows'] += 1
                if k in FREE_T:
                    equal(clock, polynomial(free_rows[k]['incremental_action_gradient']), ('free boundary load', n, k))
                    equal(-clock, polynomial(free_rows[k]['necessary_extra_action_gradient_if_chosen']), ('formal compensation', n, k))
                    assert not free_rows[k]['new_action_selected']
                else:
                    equal(clock, polynomial(boundary_rows[k]['incremental_action_gradient']), ('held boundary load', n, k))
                    equal(-clock, polynomial(boundary_rows[k]['supporting_covector_orientation']), ('support orientation', n, k))
                    assert not boundary_rows[k]['free_zero_equation_required']
            expected_v15 = -4 * SYMBOLS['a'] * sum(SYMBOLS[f'w{z}'] * (SYMBOLS[f'T{z}'] - SYMBOLS['T15']) for z in range(23, n - 1))
            equal(derivatives[n, variant, 'T', 15], expected_v15, ('v15 witness', n, variant))
            assert order_rows[15]['sign'] == order_rows[3]['sign'] == 'STRICT_NEGATIVE'
        for k in range(n):
            for field in ('T', 'w'):
                equal(derivatives[n, 'pure_BD', field, k], derivatives[n, 'archived_pairs', field, k], ('variant gradients', n, field, k))

    assert row_counts == v['old_variation_row_counts']
    assert sum(row_counts.values()) == 92 and new_row_instances == 20
    assert o['counts']['old_polynomial_derivatives_in_two_variants'] == 184
    for name in ('full_clock_chain_rule_checks_in_two_variants', 'full_gamma_density_checks_in_two_variants', 'full_weight_bridge_checks_in_two_variants'):
        assert v['normalization_bridge'][name] == 148

    evaluated = action_values = null_new_weight_values = 0
    for case_key, case in d['cases'].items():
        n, variant = case['n'], case['kernel_variant']
        assert case['control_field_stationarity'] == 'NOT_ASSUMED_OR_CLAIMED'
        subs = {SYMBOLS['a']: exact_rational(case['a'])}
        for field in ('T', 'w'):
            subs.update({SYMBOLS[f'{field}{k}']: exact_rational(value) for k, value in enumerate(case[field])})
        for kind, expected_key in ((f'N{n}', 'full_extension_action'), ('N23', 'full_old_action')):
            expr = polynomial(v['full_actions'][variant][kind]['action'])
            assert expr.xreplace(subs) == exact_rational(case[expected_key]), (case_key, expected_key)
            action_values += 1
        delta = polynomial(v['extensions'][variant][f'N{n}']['delta_action'])
        assert delta.xreplace(subs) == exact_rational(case['delta_action']), case_key
        action_values += 1
        seen = set()
        for row in case['derivatives']:
            field, k = row['field'], row['site']
            assert (field, k) not in seen
            seen.add((field, k))
            assert derivatives[n, variant, field, k].xreplace(subs) == exact_rational(row['value']), (case_key, field, k)
            if k < 23:
                expected_role = 'old_free' if k in (FREE_T if field == 'T' else FREE_W) else 'old_held'
                if field == 'w' and k in NULL_W:
                    expected_role = 'old_fixed_null_atom_ambient_derivative_only'
            else:
                expected_role = 'new_free' if k < n - 1 else 'new_held_terminal'
            assert row['role'] == expected_role, (case_key, field, k, row['role'])
            evaluated += 1
        assert seen == {(field, k) for field in ('T', 'w') for k in range(n)}
        zero_subs = dict(subs)
        zero_subs.update({SYMBOLS[f'w{z}']: sp.Integer(0) for z in range(23, n)})
        assert delta.xreplace(zero_subs) == 0
        zero = case['formal_zero_new_weights']
        assert zero['physical_vacuum_solution'] == 'NOT_CLAIMED'
        for node, value in zero['new_ambient_weight_derivatives'].items():
            assert derivatives[n, variant, 'w', int(node)].xreplace(zero_subs) == exact_rational(value)
            null_new_weight_values += 1
        assert all(exact_rational(value) < 0 for value in case['critical_clock_values'].values())
    assert evaluated == d['counts']['central_derivative_checks'] == 612
    assert action_values == 36 and null_new_weight_values == 30
    assert len(derivatives) == 204 and len(d['cases']) == 12
    assert archive_terminal_cases == 32

    return {
        'schema_version': 'native_multi_birth_v0_1',
        'execution_status': 'PASS',
        'source_identity_status': SOURCE_FAIL,
        'source_identity_scope': '18 exact deviations on 6 inherited old pairs; original negative finding retained.',
        'source_commit': PIN,
        'plan_sha256': PLAN,
        'plan_addendum_sha256': ADDENDUM,
        'source_manifest_sha256': digest('Quellen.json'),
        'post_freeze_provenance_manifest_sha256': digest('herkunft/Quellen.json'),
        'source_byte_and_git_blob_checks': source_counts,
        'post_freeze_provenance_scope': 'Five original files read for declared DEVICE and link modifications; not executed or added to audit inputs.',
        'audit_register_sha256': {key: digest(path) for key, path in REGISTERS.items()},
        'runner_sha256': digest('alles_pruefen.py'),
        'report_readme_sha256': digest('README.md'),
        'report_html_sha256': digest('CST_DUST_Native_Mehrgeburtskonsistenz.html'),
        'next_contract_sha256': digest('Anschlussvertrag.md'),
        'archive_terminal_data_scope': {
            'verified_cases': archive_terminal_cases,
            'clock': 'T_terminal=T7=2*sqrt(2/(19*a))',
            'weight': '2**(-m), m=20,...,27; both geometries and both archived preparations',
            'variation': 'Equality of held data; no new identification of free variations or common boundary pullback.',
            'next_contract_family': 'Symbolic conditional parametrization; archive comparisons use only the original subfamily.',
        },
        'original_failure_sha256': digest('audit_ordnung/Quellenidentitaet_Fehlbefund.json'),
        'verdicts': {f'N23_to_N{n}': {variant: VERDICT for variant in ('pure_BD', 'archived_pairs')} for n in (25, 26)},
        'old_stationarity_assumption': 'Separately for each complete kernel; never transferred between variants.',
        'old_correction_equal_in_three_orders': True,
        'extension_actions_equal_between_variants': True,
        'v15_old_kernel_difference': '-a*w16*(T16-T15)/(2*10^11)',
        'v15_extension_loads': {'N25': '-4*a*w23*(T23-T15)', 'N26': '-4*a*(w23*(T23-T15)+w24*(T24-T15))'},
        'old_clock_action_support': boundary_support,
        'loaded_held_old_clocks': {'N25': [3], 'N26': [3]},
        'counts': {
            'source_ordered_pair_comparisons': o['counts']['all_ordered_pair_comparisons'],
            'kernel_mismatch_entries': 18, 'distinct_modified_old_pairs': 6,
            'full_actions_in_two_variants': 6, 'extension_geometries': 2,
            'old_distinct_derivative_rows': 92, **row_counts,
            'old_row_checks_in_two_variants': 184,
            'new_distinct_derivative_rows': 10, 'new_row_checks_in_two_variants': 20,
            'full_checks_per_normalization_bridge_type': 148,
            'exact_synthetic_control_fields': 6, 'control_cases_in_two_variants': 12,
            'symbolic_vs_exact_central_derivatives': evaluated,
            'symbolic_vs_exact_full_and_delta_action_values': action_values,
            'symbolic_vs_exact_new_null_ambient_weight_derivatives': null_new_weight_values,
        },
        'independent_implementations': {
            'order': 'Standard-library sparse polynomials and complete interval reconstruction.',
            'variation': 'Independent full symbolic Gamma and pair actions; no original module execution.',
            'boundary': 'Original Gamma/action functions loaded through restricted local AST extraction; no sibling imports.',
            'rational': 'Standard-library Fraction full Gamma actions and exact central differences; no sibling imports.',
            'cross_runner': 'Reads result data; rational polynomial AST parser, symbolic equality and all 612 pointwise links.',
        },
        'scope': 'Exact conditional finite-model exclusion. Synthetic controls are not stationary solutions; no global initial-value or physical collapse claim.',
        'physical_material_transfer': 'NOT_DERIVED',
        'physical_boundary_impulse': 'NOT_DERIVED',
        'shared_exact_initial_preparation': 'NOT_PROVED',
        'next_contract': 'NEXT_CONTRACT_NOT_RUN',
        'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN',
        'sympy_version': sp.__version__,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-summary', action='store_true')
    args = parser.parse_args()
    if sys.flags.optimize:
        raise SystemExit('Do not disable assertions with -O or PYTHONOPTIMIZE.')
    if sys.version_info < (3, 10):
        raise SystemExit('Python >=3.10 required')
    if sp.__version__ != '1.14.0':
        raise SystemExit('Use the pinned SymPy 1.14.0 environment.')
    before = check_manifest(allow_missing=args.write_summary)
    run_steps()
    report = cross_report()
    encoded = (json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + '\n').encode('utf-8')
    target = ROOT / 'Validierung.json'
    if args.write_summary:
        target.write_bytes(encoded)
    else:
        assert target.read_bytes() == encoded, 'Integrated result differs from Validierung.json'
        assert check_manifest() == before
    print(json.dumps({'execution_status': report['execution_status'],
                      'source_identity_status': report['source_identity_status'],
                      'native_consistency': VERDICT,
                      'cross_checked_derivatives': report['counts']['symbolic_vs_exact_central_derivatives'],
                      'P3': report['P3'], 'manifest_entries_verified': before}, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
