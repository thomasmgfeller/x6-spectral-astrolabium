"""Reproduce and cross-check the complete bounded native boundary study.

Default execution is read-only. It requires the complete SHA256SUMS inventory,
active assertions and the pinned inputs. --write-summary is initial assembly
only; a PASS never changes the declared physical HOLD/NOT_RUN statuses.
"""
from __future__ import annotations

import argparse
import ast
from fractions import Fraction
from hashlib import sha1, sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys

import sympy as sp

ROOT = Path(__file__).resolve().parent
PIN = '30413d3801a31a9be891152e0d0930e408fb8317'
PLAN = '9995d297333acadf3a4beca4bde510826cd13a2f93fb63bd191b26ceae2c2850'
K = (3, 4, 5, 6, 15, 16, 17, 19, 20, 21, 22)
P = (0, 1, 2, 3, 4, 5, 6, 15, 16, 17, 19, 20, 21, 22)
REGISTERS = {
    'theory': 'audit_theorie/Theoriepruefung.json',
    'independent': 'audit_unabhaengig/Unabhaengiges_Register.json',
    'archive': 'audit_archiv/Archivregister.json',
    'archive_summary': 'audit_archiv/SUMMARY.json',
}
STEPS = [
    ('Vollständige Theorie und Zwei-Komponenten-Zertifikat', 'audit_theorie/derive_boundary.py'),
    ('Unabhängige volle Wirkungen und exakte Gegenrechnung', 'audit_unabhaengig/unabhaengig_pruefen.py'),
    ('Alle 32 ganzen Archiv-Uhrboxen und Randkovektoren', 'audit_archiv/archiv_pruefen.py'),
    ('Vollständiger eigenständiger HTML-Bericht', 'bericht_bauen.py'),
]
NAMES = ['a', 'B', 'C', 'D', 't', 'tau', 'r', 's', 'W', 'u25', 'u26',
         'w25', 'w26', 'tau25', 'tau26', 'W25', 'W26']
SYMBOLS = {name: sp.Symbol(name) for name in
           NAMES + [f'{field}{i}' for field in ('T', 'w', 'y') for i in range(26)]}


def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))


def digest(name):
    return sha256((ROOT / name).read_bytes()).hexdigest()


def polynomial(expression):
    """Parse only a bounded rational-polynomial grammar; never evaluate code."""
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
        raise ValueError('Unsupported polynomial syntax: ' + ast.dump(node))
    return sp.expand(visit(ast.parse(expression, mode='eval')))


def package_files():
    files = {}
    for path in ROOT.rglob('*'):
        relative = path.relative_to(ROOT)
        assert not path.is_symlink(), 'Symlink is not permitted: ' + str(relative)
        if '__pycache__' in relative.parts or path.suffix == '.pyc':
            continue
        if path.is_file() and relative.as_posix() != 'SHA256SUMS':
            files[relative.as_posix()] = path
    return files


def check_manifest(allow_missing=False):
    manifest = ROOT / 'SHA256SUMS'
    if not manifest.exists():
        assert allow_missing, 'SHA256SUMS is required for ordinary reproduction.'
        return None
    entries = {}
    for line in manifest.read_text().splitlines():
        match = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        assert match, 'Malformed SHA256SUMS entry'
        expected, name = match.groups()
        assert name not in entries and not Path(name).is_absolute() and '..' not in Path(name).parts
        entries[name] = expected
    files = package_files()
    assert set(files) == set(entries), {
        'missing': sorted(set(entries) - set(files)),
        'unlisted': sorted(set(files) - set(entries)),
    }
    for name, path in files.items():
        assert sha256(path.read_bytes()).hexdigest() == entries[name], name
    return len(files)


def source_checks():
    counts = {}
    for manifest_name, expected_count in (('Quellen.json', 6), ('Bericht_Herkunft.json', 1)):
        manifest = read(manifest_name)
        assert manifest['repository'] == 'thomasmgfeller/x6-spectral-astrolabium'
        assert manifest['commit'] == PIN and len(manifest['files']) == expected_count
        seen = set()
        for entry in manifest['files']:
            local = Path(entry['local'])
            assert not local.is_absolute() and '..' not in local.parts and str(local) not in seen
            seen.add(str(local))
            path = ROOT / local
            assert not path.is_symlink()
            data = path.read_bytes()
            assert len(data) == entry['bytes'] and sha256(data).hexdigest() == entry['sha256']
            assert sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest() == entry['git_blob_sha1']
        counts[manifest_name] = len(seen)
    assert digest('Pruefplan.md') == PLAN
    assert (ROOT / 'PLAN.sha256').read_text() == PLAN + '  Pruefplan.md\n'
    previous = read('quellen/Validierung_vorher.json')
    assert previous['source_identity_status'] == 'FAIL_GEOMETRIC_KERNEL_IDENTIFICATION'
    assert previous['P3'] == 'HOLD'
    assert previous['next_contract'] == 'NEXT_CONTRACT_NOT_RUN'
    return counts


def run_steps():
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONHASHSEED='0')
    for title, script in STEPS:
        print('Pruefe: ' + title, flush=True)
        result = subprocess.run([sys.executable, '-B', str(ROOT / script), '--check'],
                                cwd=ROOT, env=env, capture_output=True, text=True, timeout=300)
        if result.returncode:
            print(result.stdout, end='')
            print(result.stderr, end='', file=sys.stderr)
            raise AssertionError(script + ' failed')
        print('PASS Reproduktion: ' + title, flush=True)


def normalize_coefficients(values):
    return {int(k): Fraction(str(v)) for k, v in values.items() if Fraction(str(v)) != 0}


def cross_checks():
    theory = read(REGISTERS['theory'])
    independent = read(REGISTERS['independent'])
    archive = read(REGISTERS['archive'])
    archive_summary = read(REGISTERS['archive_summary'])
    assert theory['status'] == independent['execution_status'] == archive['status'] == archive_summary['status'] == 'PASS'
    source = digest('quellen/Stationaritaetsdaten.json.gz')
    assert theory['source_sha256'] == independent['source_sha256'] == archive['input_sha256'] == source
    assert theory['new_source_coefficient_comparisons'] == 73
    assert theory['old_strict_order_pairs'] == 161
    assert independent['verified_derivative_identities'] == 128
    assert independent['generic_certificates']['synthetic_reduced_domain_control_count'] == 3
    assert theory['full_F_differential_rank_N25'] == 2
    assert theory['full_F_differential_rank_N26'] == 4
    assert independent['branch_classification']['interior_singular_critical_points'] == 0
    covectors = 0
    coefficient_rows = 0
    for n, multiplicity in ((25, 1), (26, 2)):
        t = theory['cases'][str(n)]
        u = independent['geometries'][f'N{n}']
        r = archive['geometries'][f'N{n}']
        c = normalize_coefficients(t['intermediate_old_coefficients'])
        d = normalize_coefficients(t['terminal_old_coefficients'])
        assert c == normalize_coefficients(u['intermediate_coefficients']) == normalize_coefficients(r['intermediate_coefficients'])
        assert d == normalize_coefficients(u['terminal_old_coefficients']) == normalize_coefficients(r['terminal_old_coefficients'])
        assert tuple(sorted(c)) == K and sum(c.values()) == 18
        assert t['intermediate_coefficient_sum'] == u['intermediate_coefficient_sum'] == 18
        assert u['intermediate_multiplicity'] == multiplicity
        assert tuple(t['all_old_predecessors']) == tuple(u['old_kinematic_predecessors']) == tuple(r['old_predecessors_of_each_intermediate']) == P
        assert t['maximal_old_predecessors'] == u['maximal_old_predecessors'] == r['maximal_old_predecessors'] == [4, 5, 6, 21]
        assert t['new_new_pairs'] == [pair[:2] for pair in u['new_new_pairs']]
        assert all(len(pair) == 3 and Fraction(pair[2]) == 1 for pair in u['new_new_pairs'])
        assert t['new_relations'] == r['new_order_relation_count'] == (29 if n == 25 else 44)
        assert r['coefficient_zero_old_predecessors_outside_K'] == [0, 1, 2]
        assert u['delta_equal_between_complete_kernel_families'] is True
        assert u['full_differential_inner_minor_is_hessian'] is True
        assert u['full_differential_shape'] == [2*multiplicity, 11+2*multiplicity]
        for k in K:
            left = polynomial(t['full_old_covector'][str(k)])
            right = polynomial(u['old_covector_before_substitution'][str(k)])
            assert sp.expand(left - right) == 0, (n, k)
            covectors += 1
        coefficient_rows += len(P)*2
    assert archive['geometries']['N26']['intermediates_incomparable'] is True

    tc = theory['post_derivation_common_old_state_corollary']
    uc = independent['different_terminal_common_old_history_corollary']
    assert tc['old_isolated_stationarity_assumed'] is False and uc['old_stationarity_assumed'] is False
    assert tc['free_clock_obstruction_pair'] == [15, 16]
    assert tc['status'] == 'EXCLUDED_IDENTICAL_COMPLETE_OLD_STATE_FOR_BOTH_BLOCKS_FOR_ALL_ADMISSIBLE_TERMINAL_DATA'
    assert uc['verdict'] == 'NO_COMMON_COMPLETE_OLD_STATE_FOR_BOTH_GLUINGS_EVEN_WITH_DISTINCT_POSITIVE_TERMINAL_DATA'
    certificate = tc['two_component_certificate']
    dp15 = polynomial(certificate['delta_p15'])
    dp16 = polynomial(certificate['delta_p16'])
    rhs = polynomial(certificate['division_free_rhs'])
    t, t15, t16 = (SYMBOLS[name] for name in ('t', 'T15', 'T16'))
    assert sp.expand((t-t15)*dp16+2*(t-t16)*dp15-rhs) == 0
    independent_rhs = polynomial(uc['Xi_N25'].split('>')[0]).subs(SYMBOLS['r'], t)
    assert sp.expand(rhs-independent_rhs) == 0 and uc['Xi_N26'] == '0'

    expected_cases = {f'N{n}_{mass}_{m}' for n in (25, 26) for mass in ('light', 'heavy') for m in range(20, 28)}
    assert set(archive['cases']) == expected_cases
    assert archive['counts'] == archive_summary['counts'] == {
        'archived_cases': 32, 'uniform_unique_conditional_branches': 32,
        'new_clock_and_weight_pairs_checked': 48, 'covector_components_enclosed': 352,
        'full_archive_order_relation_checks': 6320, 'old_order_box_relation_checks': 5152,
    }
    for name, case in archive['cases'].items():
        assert case['unique_admissible_conditional_branch_over_entire_old_clock_box'] is True
        assert Fraction(case['D'][0]) > 0 and Fraction(case['unique_new_weight'][0]) > 0
        assert Fraction(case['terminal_minus_new_clock'][0]) > 0
        assert all(Fraction(value) > 0 for value in case['new_clock_minus_each_old_predecessor_lower'].values())
        assert tuple(sorted(map(int, case['scaled_covector_pi_19s_pT']))) == K
        assert case['terminal_clock'] == ['2', '2']
        assert list(map(Fraction, case['terminal_weight'])) == [Fraction(1,2**case['m'])]*2
        assert all(check['clock_enclosure_overlaps_archive'] and check['weight_enclosure_overlaps_archive']
                   for check in case['archived_new_coordinate_compatibility_checks'].values())

    # Algebraic bridge with s>0 and a=2/(19s^2), without choosing a physical scale.
    s, by, cy, a = sp.symbols('s By Cy a', nonzero=True)
    native_d = (s*by)**2 - 18*(s**2*cy+2/a)
    assert sp.simplify(native_d.subs(a, sp.Rational(2,19)/s**2)-s**2*(by**2-18*(cy+19))) == 0
    assert sp.simplify((19*s*(-a*s/2)).subs(a, sp.Rational(2,19)/s**2)) == -1
    return {
        'three_way_coefficient_rows': coefficient_rows,
        'symbolically_cross_compared_covectors': covectors,
        'division_free_two_component_certificate': 'PASS',
        'native_raw_discriminant_and_covector_normalization': 'PASS',
        'archive_cases_and_scope': 'PASS',
    }


def summary(source_counts, cross):
    return {
        'schema_version': 'native_boundary_relation_v0_1',
        'execution_status': 'PASS', 'source_commit': PIN,
        'underlying_previous_source_commit': 'e02a0df9b43ae70808d640923b0e4f65336d8b6c',
        'source_byte_and_git_blob_checks': source_counts,
        'plan_sha256': PLAN, 'plan_timing': 'After the declared initial analytic observations; no blind or external preregistration claim.',
        'audit_register_sha256': {name: digest(path) for name, path in REGISTERS.items()},
        'cross_checks': cross,
        'conditional_relation': 'EXACT_UNIQUE_BRANCH_ON_EXPLICIT_ADMISSIBLE_DOMAIN_EMPTY_OTHERWISE',
        'critical_differential_ranks': {'N25': 2, 'N26': 4},
        'admissible_interior_singular_points': 0,
        'boundary_relation': 'SMOOTH_EMBEDDED_EXACT_LAGRANGIAN_GRAPH_DIMENSION_11',
        'common_complete_old_state': 'EXCLUDED_FOR_BOTH_GLUINGS_WITH_SAME_OLD_KERNEL_AND_SCALE_EVEN_FOR_DISTINCT_ADMISSIBLE_POSITIVE_TERMINAL_DATA',
        'common_complete_old_state_certificate': '(r-T15)*(p25_16-p26_16)+2*(r-T16)*(p25_15-p26_15)=4*a*W25*(r-T15)*(tau25-T16)>0',
        'common_complete_old_state_scope': 'Identical complete old T,w and same old kernel/a; free clocks 15 and 16. No assertion about smaller common initial ideals or altered action/variation contracts.',
        'corollary_timing': 'Recognized during the new derivation; no new terminal data selection or fit.',
        'archive_counts': read(REGISTERS['archive'])['counts'],
        'archive_scope': 'Uniform conditional new-block existence/uniqueness over each entire old-clock box. Separate coordinate overlaps do not prove full stationary gluing.',
        'independent_derivative_identities': 128,
        'source_new_relation_coefficient_comparisons': 73,
        'source_kernel_identification': 'FAIL_GEOMETRIC_KERNEL_IDENTIFICATION_PRESERVED',
        'global_stationary_gluing': 'NOT_PROVED_BY_THIS_RUN',
        'physical_material_transfer': 'NOT_DERIVED', 'physical_boundary_impulse': 'NOT_DERIVED',
        'common_physical_initial_preparation': 'NOT_PROVED',
        'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN',
        'next_contract': 'NEXT_CONTRACT_NOT_RUN',
        'next_contract_sha256': digest('Anschlussvertrag.md'),
        'report_readme_sha256': digest('README.md'),
        'report_html_sha256': digest('CST_DUST_Native_Randrelation.html'),
        'runner_sha256': digest('alles_pruefen.py'),
        'sympy_version': sp.__version__,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-summary', action='store_true')
    args = parser.parse_args()
    assert __debug__ and not sys.flags.optimize, 'Assertions must remain active.'
    assert sp.__version__ == '1.14.0', 'Use the pinned SymPy version.'
    before = check_manifest(allow_missing=args.write_summary)
    sources = source_checks()
    run_steps()
    cross = cross_checks()
    result = summary(sources, cross)
    encoded = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True)+'\n'
    if args.write_summary:
        (ROOT / 'Validierung.json').write_text(encoded, encoding='utf-8')
    else:
        assert (ROOT / 'Validierung.json').read_text(encoding='utf-8') == encoded, 'Integrated validation differs.'
        assert check_manifest() == before
    print(json.dumps({
        'execution_status': 'PASS', 'conditional_branch': 'UNIQUE_OR_EMPTY',
        'archive_cases': 32, 'cross_compared_covectors': cross['symbolically_cross_compared_covectors'],
        'two_component_certificate': 'PASS', 'P3': 'HOLD',
        'manifest_entries_verified': before,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == '__main__':
    main()
