"""Reproduce the bounded reduced native gluing study and its complete inventory.

Ordinary execution is read-only and requires SHA256SUMS. --write-summary is
reserved for initial assembly before that manifest exists. PASS certifies only
the stated mathematical scopes; the physical HOLD/NOT_RUN gates stay unchanged.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha1, sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PIN = '5edbfaad828886c1a181a6f34ce89f82b4d56d83'
PLAN = '107f366c92b349386db1b9de871e071709bbaacfcfe2f7a986c9d2476d508bd8'
SNAPSHOT = 'd81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f'
HTML_NAME = 'CST_DUST_Reduzierte_Native_Verklebung.html'
REGISTERS = {
    'theory': 'audit_theorie/Theorieregister.json',
    'intervals': 'audit_intervalle/Intervallregister.json',
    'interval_summary': 'audit_intervalle/SUMMARY.json',
    'provenance': 'audit_herkunft/Zertifikatsregister.json',
    'boundary_parameters': 'audit_herkunft/Randparameterregister.json',
    'provenance_summary': 'audit_herkunft/SUMMARY.json',
    'integration': 'Integrationsregister.json',
}
STEPS = (
    ('Vollstaendige Reduktion und tatsaechliches Schur-Komplement', 'audit_theorie/theorie_pruefen.py', 300),
    ('Alle 64 Residuen- und Jacobi-Intervallfaelle', 'audit_intervalle/intervall_pruefen.py', 300),
    ('Herkunft und alle 32 uniformen Vollzertifikate', 'audit_herkunft/herkunft_pruefen.py', 600),
    ('Unabhaengige Integration und neun volle Bildeinschliessungen', 'integration_pruefen.py', 60),
    ('Vollstaendiger eigenstaendiger HTML-Bericht', 'bericht_bauen.py', 60),
)
ARTIFACTS = (
    'Pruefplan.md', 'PLAN.sha256', 'README.md', HTML_NAME, 'Anschlussvertrag.md',
    'alles_pruefen.py', 'paket_bauen.py', 'Laufumgebung.json', 'requirements.txt',
    'bericht_bauen.py', 'bericht_basis.py', 'integration_pruefen.py',
    'audit_theorie/theorie_pruefen.py', 'audit_intervalle/intervall_pruefen.py',
    'audit_herkunft/herkunft_pruefen.py', 'Quellen.json',
    'audit_herkunft/Quellen.json', 'Bericht_Herkunft.json',
)
WHOLE_STATUS = 'UNIFORM_REDUCED_EXISTENCE_UNIQUENESS_AND_REGULARITY_ON_CURRENT_OLD_BOX'
COMPATIBLE_STATUS = 'UNIFORM_REDUCED_EXISTENCE_WITH_COMPATIBLE_LIFT_UNIQUENESS_AND_REGULARITY'
EXCLUDED_STATUS = 'EXCLUDED_IN_CURRENT_OLD_ARCHIVE_BOX'


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))


def digest(name):
    return sha256((ROOT / name).read_bytes()).hexdigest()


def no_symlink_components(path):
    for part in (path, *path.parents):
        require(not part.is_symlink(), 'Symlink is not permitted: ' + str(part))


def safe_relative(name):
    require(isinstance(name, str) and name and not any(c in name for c in '\n\r\\'), 'Invalid inventory path')
    path = Path(name)
    require(not path.is_absolute() and '..' not in path.parts and path.as_posix() == name, 'Unsafe inventory path: ' + name)
    return path


def package_files():
    """Snapshot every regular file except the manifest and Python bytecode."""
    result = {}
    def fail(error):
        raise error
    no_symlink_components(Path(__file__).absolute())
    for folder, directories, files in os.walk(ROOT, followlinks=False, onerror=fail):
        base = Path(folder)
        for name in (*directories, *files):
            require(not (base / name).is_symlink(), 'Symlink is not permitted: ' + str(base / name))
        for name in files:
            path = base / name
            require(path.is_file(), 'Non-regular study file: ' + str(path))
            relative = path.relative_to(ROOT)
            if relative == Path('SHA256SUMS') or '__pycache__' in relative.parts or path.suffix == '.pyc':
                continue
            key = relative.as_posix()
            safe_relative(key)
            result[key] = path.read_bytes()
    return dict(sorted(result.items()))


def check_manifest(allow_missing=False):
    manifest = ROOT / 'SHA256SUMS'
    require(not manifest.is_symlink(), 'Manifest must not be a symlink')
    contents = package_files()
    if not manifest.exists():
        require(allow_missing, 'SHA256SUMS is required for ordinary reproduction')
        return None, contents
    require(manifest.is_file(), 'Manifest must be a regular file')
    raw = manifest.read_bytes()
    entries = {}
    for line in raw.decode('utf-8').splitlines():
        match = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        require(match is not None, 'Malformed SHA256SUMS entry')
        expected, name = match.groups()
        safe_relative(name)
        require(name not in entries, 'Duplicate manifest entry: ' + name)
        entries[name] = expected
    require(set(contents) == set(entries), 'Manifest membership differs: ' + repr({
        'missing': sorted(set(entries) - set(contents)),
        'unlisted': sorted(set(contents) - set(entries)),
    }))
    for name, data in contents.items():
        require(sha256(data).hexdigest() == entries[name], 'Manifest bytes differ: ' + name)
    return raw, contents


def source_checks():
    counts = {}
    for manifest_name, base, expected_count in (
        ('Quellen.json', ROOT, 7),
        ('audit_herkunft/Quellen.json', ROOT / 'audit_herkunft/source', 28),
        ('Bericht_Herkunft.json', ROOT, 1),
    ):
        manifest = read(manifest_name)
        require(manifest['repository'] == 'thomasmgfeller/x6-spectral-astrolabium', 'Source repository differs')
        require(manifest['commit'] == PIN and len(manifest['files']) == expected_count, 'Source pin/count differs: ' + manifest_name)
        seen = set()
        for entry in manifest['files']:
            local = safe_relative(entry['local'])
            require(local.as_posix() not in seen, 'Duplicate source path')
            seen.add(local.as_posix())
            path = base / local
            no_symlink_components(path)
            require(path.is_file(), 'Source is not a regular file: ' + str(path))
            data = path.read_bytes()
            require(len(data) == entry['bytes'], 'Source byte count differs: ' + str(path))
            require(sha256(data).hexdigest() == entry['sha256'], 'Source SHA-256 differs: ' + str(path))
            blob = sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest()
            require(blob == entry['git_blob_sha1'], 'Source Git blob differs: ' + str(path))
        counts[manifest_name] = len(seen)
    require(digest('Pruefplan.md') == PLAN, 'Plan bytes changed')
    require((ROOT / 'PLAN.sha256').read_bytes() == (PLAN + '  Pruefplan.md\n').encode(), 'Plan hash record changed')
    require(digest('quellen/Stationaritaetsdaten.json.gz') == SNAPSHOT, 'Source snapshot changed')
    previous = read('quellen/Validierung_vorher.json')
    require(previous['P3'] == 'HOLD' and previous['next_contract'] == 'NEXT_CONTRACT_NOT_RUN', 'Previous publication scope changed')
    require(previous['source_kernel_identification'] == 'FAIL_GEOMETRIC_KERNEL_IDENTIFICATION_PRESERVED', 'Previous kernel distinction changed')
    require(digest('quellen/Anschlussvertrag_vorher.md') == previous['next_contract_sha256'], 'Published previous contract differs')
    return counts


def environment_checks():
    import sympy
    import mpmath
    require(sympy.__version__ == '1.14.0', 'Use pinned SymPy 1.14.0')
    require(mpmath.__version__ == '1.3.0', 'Use pinned mpmath 1.3.0')
    environment = read('Laufumgebung.json')
    require(environment['python_version'] == '3.12.16', 'Recorded assembly Python changed')
    require(environment['sympy_version'] == sympy.__version__ and environment['mpmath_version'] == mpmath.__version__, 'Recorded dependency versions differ')
    require(environment['square_root_outward_binary_bits'] == 100 and environment['stored_interval_outward_binary_bits'] == 96, 'Recorded interval precision differs')
    require(environment['html_quality_assurance'] == 'OFFLINE_STRUCTURAL_CHECKS_ONLY', 'HTML QA scope changed')
    require(environment['actual_browser_rendering'] == 'NOT_RUN_UNAVAILABLE', 'Browser rendering must not be claimed')
    return {'sympy': sympy.__version__, 'mpmath': mpmath.__version__}


def run_steps():
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONHASHSEED='0')
    for title, script, timeout in STEPS:
        print('Pruefe: ' + title, flush=True)
        result = subprocess.run([sys.executable, '-B', str(ROOT / script), '--check'],
                                cwd=ROOT, env=env, capture_output=True, text=True, timeout=timeout)
        if result.returncode:
            print(result.stdout, end='')
            print(result.stderr, end='', file=sys.stderr)
            raise AssertionError(script + ' failed')
        print('PASS Reproduktion: ' + title, flush=True)


def cross_checks():
    data = {key: read(path) for key, path in REGISTERS.items()}
    theory, intervals, provenance = (data[k] for k in ('theory', 'intervals', 'provenance'))
    integration = data['integration']; s = integration['summary']
    require(theory['status'] == 'PASS_EXACT_REDUCED_EQUATIONS_AND_SCHUR_IDENTITIES', 'Theory status differs')
    require(intervals['execution_status'] == integration['execution_status'] == 'PASS', 'Audit did not pass')
    require(theory['source_sha256'] == intervals['source_sha256'] == provenance['snapshot_sha256'] == integration['source_snapshot_sha256'] == SNAPSHOT, 'Audit source pins differ')
    require(provenance['source_commit'] == integration['source_publication_commit'] == PIN, 'Audit publication pins differ')
    require(provenance['source_manifest_sha256'] == digest('audit_herkunft/Quellen.json'), 'Provenance source manifest changed')
    for key in ('theory', 'intervals', 'interval_summary', 'provenance', 'provenance_summary', 'integration'):
        register = data[key]
        require(register['P3'] == 'HOLD' and register['pilot_radii'] == '8 NOT_RUN' and register['P3_checkpoints'] == '60 NOT_RUN', 'Research gates changed: ' + key)
    require(s['archive_cases'] == 32 and s['kernel_cases'] == 64, 'Case counts differ')
    require(s['pure_BD_excluded'] == s['archived_pairs_uniform_reduced_existence'] == s['archived_pairs_compatible_lift_uniqueness_and_regularity'] == 32, 'Mathematical case scopes differ')
    require(s['whole_current_old_projection_unique_and_regular'] == 9 and s['whole_current_old_projection_inclusion_not_certified'] == 23, 'Whole-projection scope differs')
    names = {f'N{n}_{side}_{m}' for n in (25,26) for side in ('heavy','light') for m in range(20,28)}
    whole = {f'N{n}_{side}_{m}' for n in (25,26) for side in ('heavy','light') for m in (26,27)} | {'N26_heavy_25'}
    require(set(s['passing_whole_projection_cases']) == whole, 'Nine stronger case labels differ')
    cases = integration['all_64_cases']
    require(set(cases) == {name + '/' + kernel for name in names for kernel in ('pure_BD','archived_pairs')}, 'Final 64-case inventory differs')
    require(Counter(row['final_status'] for row in cases.values()) == Counter({EXCLUDED_STATUS:32, WHOLE_STATUS:9, COMPATIBLE_STATUS:23}), 'Final status multiplicities differ')
    for name in names:
        pure = cases[name + '/pure_BD']; archived = cases[name + '/archived_pairs']
        require(pure['final_status'] == EXCLUDED_STATUS and not pure['prior_certificate_applicable'], 'Pure kernel scope upgraded')
        require(pure['residual_status'] == 'EXCLUDED_BY_ZERO_FREE_COMPONENT', 'Pure residual status changed')
        require(archived['final_status'] == (WHOLE_STATUS if name in whole else COMPATIBLE_STATUS), 'Archived uniqueness scope changed')
        require(archived['prior_certificate_applicable'] and archived['residual_status'] == 'NOT_EXCLUDED', 'Archived evidence distinction changed')
    require(intervals['counts']['gradient_components'] == integration['counts']['gradient_components'] == 1664, 'Gradient count differs')
    require(intervals['counts']['jacobian_components'] == integration['counts']['interval_jacobian_entries'] == 43264, 'Jacobian count differs')
    require(theory['check_counts']['reduced_jacobian_chain_rule_entries'] == theory['check_counts']['schur_complement_entries'] == 2704, 'Complete symbolic Jacobian checks missing')
    require(len(provenance['replayed_archived_certificates']) == data['provenance_summary']['full_certificates_replayed'] == 32, 'Full certificate replay count differs')
    require(integration['counts']['new_component_inclusion_comparisons'] == 96 and integration['counts']['old_free_coordinate_subset_comparisons'] == 832 and integration['counts']['held_parameter_identity_comparisons'] == 640, 'Integration comparison counts differ')
    require(s['common_old_collar_case_counts'] == {'heavy':16,'light':16} and s['nondegenerate_held_parameters'] == {'heavy':9,'light':7}, 'Held parameter scopes differ')
    require(s['held_clock_collar_is_initial_ideal'] is False, 'Held collar initial-value claim changed')
    require(Fraction(s['common_pure_w21_strict_separation']) == Fraction('0.66489095'), 'Common exact exclusion bound differs')
    require('D_rho' in integration['proof_contract']['full_proof_norm'], 'Full contraction norm must retain its radius weights')
    require(s['new_root_search'] == s['new_interval_subdivision'] == 'NOT_RUN' and s['new_parameter_choice'] == 'NONE', 'Bounded computation scope changed')
    for field in ('physical_boundary_impulse','physical_material_transfer','physical_common_initial_preparation'):
        require(integration[field] == 'NOT_DERIVED', 'Physical scope upgraded: ' + field)
    require(len(integration['input_files']) == 7, 'Integration input inventory changed')
    for entry in integration['input_files']:
        path = ROOT / safe_relative(entry['path']); raw = path.read_bytes()
        require(len(raw) == entry['bytes'] and sha256(raw).hexdigest() == entry['sha256'], 'Pinned integration input changed: ' + entry['path'])
    return {'integration_counts': integration['counts'], 'theory_counts': theory['check_counts'],
            'source_case_identity': 'PASS_ALL_32', 'all_64_final_statuses': 'PASS',
            'complete_reduced_jacobian': 'PASS_ALL_43264_INTERVAL_ENTRIES',
            'scope_transfer': 'PASS_WITH_NINE_WHOLE_PROJECTION_AND_23_COMPATIBLE_LIFT_CASES'}


def summary(source_counts, cross, versions):
    integration = read(REGISTERS['integration']); s = integration['summary']
    return {
        'schema_version': 'native_reduced_gluing_validation_v0_1',
        'execution_status': 'PASS', 'source_commit': PIN, 'source_snapshot_sha256': SNAPSHOT,
        'source_byte_and_git_blob_checks': source_counts,
        'plan_sha256': PLAN,
        'plan_timing': 'Internal bounded plan after reading the published contract and initial source observations; no blind or external preregistration claim.',
        'audit_register_sha256': {key: digest(path) for key,path in REGISTERS.items()},
        'artifact_sha256': {path: digest(path) for path in ARTIFACTS},
        'cross_checks': cross, 'archive_cases': 32, 'kernel_variant_cases': 64,
        'pure_BD': {'excluded_in_current_old_archive_boxes':32,
            'free_weight21_outer_bound':s['common_pure_w21_outer_bound'],
            'free_weight21_decimal_outer_bound':s['common_pure_w21_decimal_outer_bound'],
            'scope':'No reduced root in the specified current old archive boxes; no exclusion outside them.'},
        'archived_pairs': {'uniform_reduced_existence':32,
            'compatible_lift_uniqueness_and_regularity':32,
            'whole_current_old_projection_existence_uniqueness_and_regularity':9,
            'whole_projection_inclusion_not_certified_by_this_enclosure':23,
            'whole_projection_cases':s['passing_whole_projection_cases'],
            'scope':'For every held parameter tuple p. All32 have a reduced root retained in the current old box. Full uniqueness and regularity transfer on lifts inside original full X; nine cases prove every current old point is such a lift. Failure of the other outer inclusion tests is not nonuniqueness.'},
        'full_certificate_norm':'||D_rho^(-1)*(I-R_prec*J_source_full)*D_rho||_infinity<1; positive original radii.',
        'maximum_full_contraction_upper':s['maximum_full_contraction_upper'],
        'maximum_full_image_upper':s['maximum_full_image_upper'],
        'common_old_collar_cases_per_preparation':s['common_old_collar_case_counts'],
        'nondegenerate_held_parameters':s['nondegenerate_held_parameters'],
        'held_clock_collar_is_initial_ideal':False,
        'source_kernel_identification':'FAIL_GEOMETRIC_KERNEL_IDENTIFICATION_PRESERVED',
        'physical_material_transfer':'NOT_DERIVED', 'physical_boundary_impulse':'NOT_DERIVED',
        'common_physical_initial_preparation':'NOT_DERIVED',
        'P3':'HOLD', 'pilot_radii':'8 NOT_RUN', 'P3_checkpoints':'60 NOT_RUN',
        'new_root_search':'NOT_RUN', 'new_interval_subdivision':'NOT_RUN',
        'new_physical_parameter_choice':'NONE',
        'next_contract':'NEXT_CONTRACT_NOT_RUN', 'next_contract_sha256':digest('Anschlussvertrag.md'),
        'report_readme_sha256':digest('README.md'), 'report_html_sha256':digest(HTML_NAME),
        'runner_sha256':digest('alles_pruefen.py'),
        'sympy_version':versions['sympy'], 'mpmath_version':versions['mpmath'],
        'html_quality_assurance':'OFFLINE_STRUCTURAL_CHECKS_ONLY',
        'actual_browser_rendering':'NOT_RUN_UNAVAILABLE',
    }


def main():
    require(__debug__ and not sys.flags.optimize, 'Assertions must remain active; do not use Python -O/-OO')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-summary', action='store_true', help='Initial assembly only, before SHA256SUMS exists')
    args = parser.parse_args()
    if args.write_summary:
        require(not (ROOT / 'SHA256SUMS').exists() and not (ROOT / 'SHA256SUMS').is_symlink(), '--write-summary requires a missing SHA256SUMS; sealed packages are read-only')
    before_manifest, before_files = check_manifest(allow_missing=args.write_summary)
    versions = environment_checks()
    source_counts = source_checks()
    run_steps()
    cross = cross_checks()
    result = summary(source_counts, cross, versions)
    encoded = (json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2)+'\n').encode('utf-8')
    after_manifest, after_files = check_manifest(allow_missing=args.write_summary)
    require(before_manifest == after_manifest and before_files == after_files, 'Reproduction altered the complete study inventory or bytes')
    if args.write_summary:
        (ROOT / 'Validierung.json').write_bytes(encoded)
    else:
        require((ROOT / 'Validierung.json').read_bytes() == encoded, 'Integrated validation does not reproduce byte-for-byte')
    print(json.dumps({'execution_status':'PASS', 'kernel_cases':64, 'pure_BD_excluded':32,
        'uniform_archived_reduced_existence':32, 'whole_old_projection_unique_and_regular':9,
        'remaining_compatible_lift_scope':23, 'P3':'HOLD',
        'manifest_entries_verified':len(before_files) if before_manifest is not None else None,
        'validation_sha256':sha256(encoded).hexdigest()}, ensure_ascii=False, sort_keys=True))


if __name__ == '__main__':
    main()
